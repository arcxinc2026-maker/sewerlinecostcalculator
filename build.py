import json, os, html, csv, subprocess
from data import *
MONTHS="December 2, 2026"
def a(key): n,u,_=SRC[key]; return f'<a href="{u}" rel="noopener">{html.escape(n)}</a>'
def srcs(keys): return ", ".join(a(k) for k in keys)
def money(n): return "$"+format(int(round(n)),",")
CHIP={GUIDE:"guide",MUNI:"muni",FEE:"fee","Completed invoice":"inv","Accepted bid":"bid"}
def chip(e): return f'<span class="chip chip-{CHIP.get(e,"guide")}">{e}</span>'
SITE="https://sewerlinecostcalculator.com"
ISO="2026-12-02"
ORG={"@type":"Organization","name":"ARCX Inc."}
JS_RATES={k:{x:v[x] for x in("label","low","high","evidence")} for k,v in RATES.items()}
def common_table():
    js='''const e=require("./calc.js");const R=JSON.parse(process.argv[1]);const o={};
for(const m of ["open","burst","lining"]){o[m]={};for(const L of [20,40,60,80,100]){const r=e({length:L,method:m},R,{});o[m][L]=[r.low,r.high];}}
console.log(JSON.stringify(o));'''
    return json.loads(subprocess.check_output(["node","-e",js,json.dumps(JS_RATES)]))
COMMON=common_table()
VIEWS=[("calculator","Calculator"),("cost-data","Cost data"),("methodology","Methodology"),("trenchless-vs-dig","Trenchless or dig"),("repair-vs-replace","Repair or replace"),("cities","Cities"),("research","Research"),("disclosure","Disclosure")]

def build(mode):
    def L(slug):
        if mode=="single": return "#"+slug
        return "/" if slug=="calculator" else ("/cities/"+slug+"/" if any(c["slug"]==slug for c in CITIES) else "/"+slug+"/")
    def est(inp):
        Lf=inp["length"]; lines=[]; m=RATES[inp["method"]]
        lines.append((m["label"],f'{Lf} ft',Lf*m["low"],Lf*m["high"],m["evidence"]))
        for k,u in (("slab","ft"),("lawn","sq ft"),("hard","sq ft")):
            q=inp.get(k,0)
            if q: lines.append((RATES[k]["label"],f'{q} {u}',q*RATES[k]["low"],q*RATES[k]["high"],RATES[k]["evidence"]))
        if inp.get("inspect"): lines.append((RATES["inspect"]["label"],"1",RATES["inspect"]["low"],RATES["inspect"]["high"],GUIDE))
        lines.append((RATES["permit"]["label"],"1",RATES["permit"]["low"],RATES["permit"]["high"],GUIDE))
        return sum(l[2] for l in lines),sum(l[3] for l in lines),lines
    lo,hi,lines=est({"length":40,"method":"open","lawn":120,"inspect":True})
    ledger="".join(f'<tr><td>{l[0]}</td><td class="num">{l[1]}</td><td class="num">{money(l[2])}</td><td class="num">{money(l[3])}</td><td>{chip(l[4])}</td></tr>' for l in lines)
    city_opts="".join(f'<option value="{c["slug"]}">{c["name"]}, {c["state"]}</option>' for c in CITIES)
    n_inv=sum(1 for p in PROJECTS if p["evidence_class"] in("Completed invoice","Accepted bid"))
    common_rows="".join(f'<tr><td>{n} feet</td>'+"".join(f'<td class="num">{money(COMMON[m][str(n)][0])} to {money(COMMON[m][str(n)][1])}</td>' for m in ("open","burst","lining"))+'</tr>' for n in (20,40,60,80,100))
    home=f'''
<h1>What does sewer line replacement actually cost?</h1>
<p class="lead">We combine published pricing estimates, municipal records and local homeowner assistance programs to help homeowners understand the potential cost of sewer line repair and replacement.</p>
<p class="notice"><strong>Preliminary estimate.</strong> The ranges below come from published cost guides, several of which repeat one another. We hold {n_inv} completed-project records so far and are preparing public records requests to city lateral programs. <a href="{L("methodology")}">How we classify evidence</a>.</p>
<noscript><p class="notice">The calculator needs JavaScript to update. <a href="#common">Estimates at common lengths</a> are listed below.</p></noscript>
<div class="calc-wrap">
<form id="calc" class="calc" novalidate>
<h2>Your sewer line</h2>
<label for="f-length">Length of pipe to repair or replace, in feet</label>
<input id="f-length" name="length" type="number" inputmode="numeric" min="1" max="500" value="40">
<fieldset><legend>Method</legend>
<label class="opt"><input type="radio" name="method" id="f-open" value="open" checked> Open trench (dig and replace)</label>
<label class="opt"><input type="radio" name="method" id="f-burst" value="burst"> Pipe bursting</label>
<label class="opt"><input type="radio" name="method" id="f-lining" value="lining"> Pipe lining</label>
</fieldset>
<label for="f-slab">Feet of pipe under a concrete slab</label>
<input id="f-slab" name="slab" type="number" inputmode="numeric" min="0" max="500" value="0">
<label for="f-lawn">Lawn to restore, in square feet</label>
<input id="f-lawn" name="lawn" type="number" inputmode="numeric" min="0" max="5000" value="120">
<label for="f-hard">Driveway or other hard surface to restore, in square feet</label>
<input id="f-hard" name="hard" type="number" inputmode="numeric" min="0" max="5000" value="0">
<label class="opt"><input type="checkbox" id="f-inspect" name="inspect" checked> Include a camera inspection</label>
<label class="opt"><input type="checkbox" id="f-cleanout" name="cleanout"> Include a new cleanout</label>
<label for="f-city">City, if it is one we have researched</label>
<select id="f-city" name="city"><option value="">No city selected</option>{city_opts}</select>
<button type="submit">Update estimate</button>
</form>
<div class="result" aria-live="polite">
<p class="result-label">Estimated range</p>
<p class="result-range" id="r-range">{money(lo)} to {money(hi)}</p>
<p class="result-sub" id="r-sub">40 feet by open trench, before anything the range leaves out.</p>
<div class="scroll"><table class="ledger"><thead><tr><th>Item</th><th class="num">Quantity</th><th class="num">Low</th><th class="num">High</th><th>Evidence</th></tr></thead><tbody id="r-lines">{ledger}</tbody></table></div>
<p class="small" id="r-city"></p>
<h3>What the range leaves out</h3>
<ul class="tight">
<li><strong>Depth.</strong> No source we found prices depth, so none is applied.</li>
<li><strong>Where you live.</strong> No regional adjustment is applied, because none is documented.</li>
<li><strong>Short jobs.</strong> Small repairs may cost more per foot than the range suggests.</li>
<li><strong>Unusual jobs.</strong> Minneapolis reports replacements as high as $62,000.</li>
</ul>
</div>
</div>
<section id="common">
<h2>Estimates at common lengths</h2>
<p>Pipe work and a generic permit only, with no restoration, camera inspection or cleanout. These use the same formula as the calculator above.</p>
<div class="scroll"><table><thead><tr><th>Length</th><th class="num">Open trench</th><th class="num">Pipe bursting</th><th class="num">Pipe lining</th></tr></thead><tbody>{common_rows}</tbody></table></div>
<p class="small">All three columns are {chip(GUIDE)} from {srcs(["angi","ha","hg"])}.</p>
</section>
<section class="band">
<h2>One city's real numbers</h2>
<p>Minneapolis reports an average replacement cost of <strong>$13,000</strong>. HomeAdvisor's national average for sewer line work is <strong>$3,319</strong>. The two figures do not measure the same thing. <a href="{L("research")}">Read what explains the gap, and what does not</a>.</p>
</section>
<section>
<h2>What published cost guides can and cannot tell you</h2>
<ul>
<li><strong>Every rate in the calculator comes from a national cost guide.</strong> We use Angi, HomeAdvisor and HomeGuide. Angi and HomeAdvisor belong to one company, so we count them as one source.</li>
<li><strong>The guides' averages cover small repairs and full replacements together.</strong> One number describes both.</li>
<li><strong>No guide says what its per-foot price includes.</strong> Digging, restoration and permits may or may not be inside it.</li>
<li><strong>We cannot say the guides are wrong.</strong> We hold no project-level records to test them against yet.</li>
</ul>
<p><a href="{L("methodology")}">How we classify evidence</a>. <a href="{L("cost-data")}">Every figure and its source</a>.</p>
</section>
<section>
<h2>Rules and help in five cities</h2>
<p>Who owns the pipe under the street, and whether the city helps pay, changes from one city to the next.</p>
<ul class="cards">{"".join(f'<li><a href="{L(c["slug"])}"><strong>{c["name"]}, {c["state"]}</strong><span>{c["model"]}</span></a></li>' for c in CITIES)}</ul>
</section>'''
    rate_rows="".join(f'<tr><td>{r["label"]}</td><td class="num">{money(r["low"])}</td><td class="num">{money(r["high"])}</td><td>{r["unit"]}</td><td>{chip(r["evidence"])}</td><td>{srcs(r["sources"])}</td><td>{r["note"]}</td></tr>' for r in RATES.values())
    proj_rows="".join("<tr>"+"".join(f"<td>{html.escape(str(p[f])) or '&mdash;'}</td>" for f in ["project_id","municipality","state","work_type","method","linear_feet","total_cost","evidence_class","missing_fields"])+"</tr>" for p in PROJECTS)
    downloads='' if mode=="single" else '<h2>Download the data</h2><ul class="tight"><li><a href="/data/rates.json">Calculator rates (JSON)</a></li><li><a href="/data/municipal-sewer-rules.csv">Rules in five cities (CSV)</a></li><li><a href="/data/projects.csv">Project records (CSV)</a></li></ul>'
    cost=f'''
<h1>Cost data</h1>
<p class="lead">Every figure this site uses, with its source and the kind of evidence it is. All sources were checked on {MONTHS}.</p>
<h2>Rates the calculator uses</h2>
<div class="scroll"><table><thead><tr><th>Item</th><th class="num">Low</th><th class="num">High</th><th>Unit</th><th>Evidence</th><th>Sources</th><th>Note</th></tr></thead><tbody>{rate_rows}</tbody></table></div>
<h2>Whole-project figures</h2>
<div class="scroll"><table><thead><tr><th>Figure</th><th class="num">Amount</th><th>What it covers</th><th>Evidence</th><th>Source</th></tr></thead><tbody>
<tr><td>Minneapolis, average replacement</td><td class="num">$13,000</td><td>Replacements only; the owner's whole line to the city main. Range $2,150 to $62,000. Number of projects not stated.</td><td>{chip(MUNI)}</td><td>{a("mplspdf")}, January 2026</td></tr>
<tr><td>HomeAdvisor, national average</td><td class="num">$3,319</td><td>Sewer line repair and replacement together, as totals reported by customers. Typical range $1,388 to $5,323.</td><td>{chip(GUIDE)}</td><td>{a("ha")}</td></tr>
</tbody></table></div>
<h2>Fees published by cities and utilities</h2>
<div class="scroll"><table><thead><tr><th>Place</th><th>Fee</th><th>Source</th></tr></thead><tbody>
<tr><td>Minneapolis</td><td>Right-of-way sewer permit: $160 up to 75 feet, then $1.40 per foot</td><td>{a("mplsperm")}</td></tr>
<tr><td>Minneapolis</td><td>Assessment program administrative fee: $50</td><td>{a("mplsprog")}</td></tr>
<tr><td>St. Louis</td><td>Yearly sewer lateral program fee on the tax bill: $28. Plumbing permit application fee: $30</td><td>{a("stl")}, {a("stlfee")}</td></tr>
<tr><td>Fairfax</td><td>Yearly wastewater lateral charge: $18 residential</td><td>{a("ffx")}</td></tr>
<tr><td>Oakland and the East Bay</td><td>Compliance Certificate: $270 (schedule effective July 1, 2020)</td><td>{a("ebmudfee")}</td></tr>
</tbody></table></div>
{downloads}<h2>Project records</h2>
<p>Our aim is 100 completed-project records from city programs. We hold {n_inv} so far. The one row below is a city-published average, kept to show the format, and is not counted as a project.</p>
<div class="scroll"><table><thead><tr><th>ID</th><th>City</th><th>State</th><th>Work</th><th>Method</th><th class="num">Feet</th><th class="num">Total cost</th><th>Evidence</th><th>Missing fields</th></tr></thead><tbody>{proj_rows}</tbody></table></div>'''
    meth=f'''
<h1>Methodology</h1>
<p class="lead">How we classify evidence, and how the calculator turns it into a range.</p>
<h2>Five kinds of evidence</h2>
<div class="scroll"><table><thead><tr><th>Class</th><th>What it is</th><th>How much we hold</th></tr></thead><tbody>
<tr><td>{chip("Completed invoice")}</td><td>What a finished project actually cost, from a city record or invoice.</td><td>None yet</td></tr>
<tr><td>{chip("Accepted bid")}</td><td>A contractor's price that an owner or city accepted.</td><td>None yet</td></tr>
<tr><td>{chip(MUNI)}</td><td>A city's own summary of its projects.</td><td>One: Minneapolis</td></tr>
<tr><td>{chip(FEE)}</td><td>A permit or certificate fee published by a city or utility.</td><td>Five entries</td></tr>
<tr><td>{chip(GUIDE)}</td><td>A range published by a national cost guide.</td><td>All calculator rates</td></tr>
</tbody></table></div>
<p>Higher classes replace lower ones as we collect them. The calculator reads its rates from one table, so a new record changes the estimate without changing the site.</p>
<h2>What the cost guides can and cannot tell you</h2>
<ul>
<li>Angi and HomeAdvisor belong to one company. We count them as one source.</li>
<li>HomeGuide's ranges for pipe lining and pipe bursting match HomeAdvisor's exactly, which suggests a shared origin.</li>
<li>Angi says its figures come from totals that customers submit after a project, with outliers removed ({a("angimeth")}). That is real information, but it mixes small repairs with full replacements.</li>
<li>No guide states whether its per-foot price includes digging, restoration or permits.</li>
</ul>
<h2>How the estimate is calculated</h2>
<p>The low estimate multiplies your pipe length by the low rate for your method, then adds the low value of each extra you chose: pipe under a slab, lawn or hard surface to restore, a camera inspection, a permit and a cleanout. The high estimate does the same with the high values. The result is rounded to the nearest $10.</p>
<h2>How we will publish project records</h2>
<ul>
<li>Each record is published on its own as soon as we have checked it.</li>
<li>At 10 records we will publish a dataset and label it preliminary.</li>
<li>At 25 records we will publish our first research report.</li>
<li>At 100 records we will review whether the records can improve the calculator's inputs.</li>
<li>Every record says whether it is an invoice or a bid, a repair or a replacement, and a total cost or a reimbursement amount.</li>
<li>If a record does not state the footage, the method or the cost, that field stays blank. We do not estimate it.</li>
<li>Records from a city's assistance program describe the people who used that program. They do not represent homeowners nationally.</li>
</ul>
<h2>Rules we hold to</h2>
<ul>
<li>No price appears without a linked source and the date we checked it.</li>
<li>No adjustment for depth or region, because we found no source for one.</li>
<li>Trenching per foot is not added to the open-trench rate, to avoid counting digging twice.</li>
<li>Restoration is added only for the area you enter.</li>
<li>Where a city publishes its permit fee, that fee replaces the generic permit range.</li>
<li>Where two sources disagree, the range spans both and the note says so.</li>
</ul>
<p>This site is not a quote and not an inspection. A camera inspection of your own line is the only way to know its condition.</p>'''
    R=RATES
    tvd=f'''
<h1>Trenchless or dig</h1>
<p class="lead">Three ways to renew a sewer line, and what the published ranges say about each.</p>
<div class="scroll"><table><thead><tr><th>Method</th><th>How it works</th><th class="num">Published range per foot</th><th>Surface repair afterward</th></tr></thead><tbody>
<tr><td>Open trench</td><td>The old pipe is dug up along its length and replaced.</td><td class="num">{money(R["open"]["low"])} to {money(R["open"]["high"])}</td><td>Lawn, driveway or walkway over the trench has to be restored.</td></tr>
<tr><td>Pipe bursting</td><td>A new pipe is pulled through the old one, breaking it apart, from a pit at each end.</td><td class="num">{money(R["burst"]["low"])} to {money(R["burst"]["high"])}</td><td>Limited to the access pits.</td></tr>
<tr><td>Pipe lining</td><td>A resin liner is cured inside the existing pipe.</td><td class="num">{money(R["lining"]["low"])} to {money(R["lining"]["high"])}</td><td>Little or none.</td></tr>
</tbody></table></div>
<p class="small">Ranges are {chip(GUIDE)} from {srcs(["angi","ha","hg"])}.</p>
<h2>What the evidence shows</h2>
<ul>
<li><strong>The per-foot ranges overlap almost completely.</strong> On published figures alone, no method is clearly cheaper per foot.</li>
<li><strong>Restoration is where open trench can cost more.</strong> Guides put lawn restoration at {money(R["lawn"]["low"])} to {money(R["lawn"]["high"])} per square foot and hard surfaces at {money(R["hard"]["low"])} to {money(R["hard"]["high"])}.</li>
<li><strong>One city tested it.</strong> Fairfax, Virginia says a 2019 to 2020 pilot found pipe lining more than 50% cheaper than open-trench replacement, though it published no dollar amounts ({a("ffxpilot")}). Its program now encourages trenchless work.</li>
<li><strong>Trenchless is not always possible.</strong> HomeAdvisor notes that trenchless methods depend on the old pipe not having collapsed ({a("ha")}).</li>
</ul>
<p><a href="{L("calculator")}">Compare the three methods for your own length</a>.</p>'''
    rvr=f'''
<h1>Repair or replace</h1>
<p class="lead">A sewer problem can cost a few hundred dollars or many thousands. The camera inspection tells you which.</p>
<h2>Start with a camera inspection</h2>
<p>Guides put a camera inspection at {money(R["inspect"]["low"])} to {money(R["inspect"]["high"])} ({srcs(["ha","hg","angi"])}). Ask for a copy of the video. Fairfax and St. Petersburg both require one before they will help pay, and St. Petersburg rebates up to $500 of its cost.</p>
<h2>What smaller fixes are reported to cost</h2>
<div class="scroll"><table><thead><tr><th>Work</th><th class="num">Published range</th><th>Source</th></tr></thead><tbody>
<tr><td>Tree root removal</td><td class="num">$100 to $600</td><td>{a("angi")}</td></tr>
<tr><td>Hydro jetting a clogged line</td><td class="num">$250 to $800</td><td>{a("hg")}</td></tr>
<tr><td>Replacing part of the line</td><td class="num">$50 per foot</td><td>{a("ha")}</td></tr>
<tr><td>New cleanout</td><td class="num">$500 to $2,000</td><td>{a("hg")}</td></tr>
</tbody></table></div>
<h2>What full replacement is reported to cost</h2>
<p>HomeAdvisor's national average for sewer line repair and replacement together is $3,319. Minneapolis, which reports replacements only, gives an average of $13,000. <a href="{L("research")}">Why those differ</a>.</p>
<h2>Questions to ask before you agree to replace</h2>
<ul>
<li>Where exactly is the damage, and how many feet are affected?</li>
<li>Can the damaged section be repaired or lined on its own?</li>
<li>Which part of the line is mine, and which is the city's? <a href="{L("cities")}">It varies by city</a>.</li>
<li>Does the price include the permit, the inspection and restoring the surface?</li>
<li>Does my city offer a rebate, reimbursement or financing?</li>
</ul>'''
    cmp_rows="".join(f'<tr><td><a href="{L(c["slug"])}">{c["name"]}, {c["state"]}</a></td><td>{c["owner"]}</td><td>{c["model"]}</td><td>{c["inspect"]}</td></tr>' for c in CITIES)
    cities=f'''
<h1>Sewer lateral rules in five cities</h1>
<p class="lead">Each city answers two questions differently: how far your responsibility runs, and whether anyone helps pay.</p>
<div class="scroll"><table><thead><tr><th>City</th><th>Who owns the line</th><th>Help available</th><th>Inspection rule</th></tr></thead><tbody>{cmp_rows}</tbody></table></div>
<p class="small">All five profiles were checked against official city and utility pages on {MONTHS}.</p>'''
    def city_view(c):
        def ul(items): return "<ul>"+"".join(f"<li>{i}</li>" for i in items)+"</ul>"
        used=[]
        for k in ("owner_src","help_src","elig_src","inspect_src","permit_src","cost_src"):
            if c.get(k) and c[k] not in used: used.append(c[k])
        cost_html=f'<h2>Local cost data</h2><p>{c["cost"]} <span class="small">Source: {a(c["cost_src"])}.</span></p>' if c.get("cost") else '<h2>Local cost data</h2><p>The city has not published what completed projects cost.</p>'
        return f'''
<p class="crumb"><a href="{L("cities")}">Cities</a></p>
<h1>Sewer line rules in {c["name"]}, {c["state"]}</h1>
<p class="lead">{c["model"]}. This page describes rules published by the city and its utility, checked on {MONTHS}.</p>
<h2>Who owns the line</h2><p>{c["owner"]} <span class="small">Source: {a(c["owner_src"])}.</span></p>
<h2>Help with the cost</h2>{ul(c["help"])}<p class="small">Source: {a(c["help_src"])}.</p>
<h2>Who qualifies</h2>{ul(c["elig"])}<p class="small">Source: {a(c["elig_src"])}.</p>
<h2>Inspection</h2><p>{c["inspect"]} <span class="small">Source: {a(c["inspect_src"])}.</span></p>
<h2>Permit</h2><p>{c["permit"]} <span class="small">Source: {a(c["permit_src"])}.</span></p>
{cost_html}
<h2>Sources</h2><ul class="tight">{"".join(f"<li>{a(k)} <span class='small'>({SRC[k][2]}; checked {MONTHS})</span></li>" for k in used)}</ul>
<p><a href="{L("calculator")}">Estimate a job in {c["name"]}</a></p>'''
    research=f'''
<h1>Why is Minneapolis's average four times a national guide's?</h1>
<p class="lead">Two published figures for sewer line work are far apart. Neither is wrong on its own terms. They measure different things.</p>
<div class="scroll"><table><thead><tr><th></th><th>City of Minneapolis</th><th>HomeAdvisor</th></tr></thead><tbody>
<tr><th>Figure</th><td class="num">$13,000 average</td><td class="num">$3,319 average</td></tr>
<tr><th>Range given</th><td>$2,150 to $62,000</td><td>$1,388 to $5,323 typical</td></tr>
<tr><th>What is counted</th><td>Replacements</td><td>Repairs and replacements together</td></tr>
<tr><th>How far the pipe runs</th><td>The owner's whole line to the city main, including under the street</td><td>Not stated</td></tr>
<tr><th>Where</th><td>One city</td><td>National</td></tr>
<tr><th>How it is gathered</th><td>"Based on recent projects"; no method or count given</td><td>Totals that customers submit after a project, with outliers removed</td></tr>
<tr><th>Published</th><td>January 2026</td><td>Undated; page title says 2025</td></tr>
<tr><th>Source</th><td>{a("mplspdf")}</td><td>{a("ha")}; method per {a("angimeth")}</td></tr>
</tbody></table></div>
<h2>What could explain the gap</h2>
<ul>
<li><strong>Repairs are in one figure and not the other.</strong> A national average that includes $400 spot repairs will sit far below an average of full replacements.</li>
<li><strong>Minneapolis owners own the pipe under the street.</strong> A replacement there can include excavating and restoring a public road.</li>
<li><strong>Outliers are removed from one figure.</strong> Trimming very expensive jobs lowers an average. Minneapolis's range runs to $62,000.</li>
<li><strong>The Minneapolis projects may not be typical.</strong> If the city's figure comes from projects that went through its financing program, those may be the larger jobs.</li>
</ul>
<h2>What we cannot say</h2>
<ul>
<li>We cannot say national cost guides are inaccurate. We have no comparable project-level data to test them.</li>
<li>We cannot say Minneapolis is typical of other cities.</li>
<li>We do not know how many projects stand behind either figure. Angi's version of the HomeAdvisor page cites about 1,000 customer reports; Minneapolis gives no count.</li>
</ul>
<h2>What would settle it</h2>
<p>Project-level records: date, method, feet of pipe and total cost for each completed job. We are preparing public records requests to Minneapolis, St. Petersburg, Clayton (Missouri) and Fairfax, and will publish what we receive on the <a href="{L("cost-data")}">cost data page</a>.</p>'''
    disc=f'''
<h1>Disclosure</h1>
<p class="lead">How this site is paid for, and what it is not.</p>
<h2>Today</h2>
<p>This site does not refer visitors to contractors and receives no compensation from anyone. No phone number appears on any page.</p>
<h2>What we plan</h2>
<p>We intend to show a referral phone number in areas where a lead network has contractors available. If you call it, the network may pay us. When that starts, this page will say so first, and a notice will sit beside the number wherever it appears.</p>
<h2>What this site is not</h2>
<ul>
<li>We are not a contractor, and we do not employ or endorse contractors.</li>
<li>An estimate here is not a quote. Only a contractor who has inspected your line can price it.</li>
<li>We publish no reviews, testimonials or contractor listings.</li>
</ul>
<p>Published by ARCX Inc.</p>'''
    views=[("calculator",home),("cost-data",cost),("methodology",meth),("trenchless-vs-dig",tvd),("repair-vs-replace",rvr),("cities",cities),("research",research),("disclosure",disc)]+[(c["slug"],city_view(c)) for c in CITIES]
    return views, L

CSS=open("style.css").read()
CALC=open("calc.js").read()
def page_script(single):
    cities={c["slug"]:{"name":c["name"],"permit_calc":c.get("permit_calc"),"model":c["model"]} for c in CITIES}
    rates=JS_RATES
    router='''
var views=[].slice.call(document.querySelectorAll('[data-view]'));
function show(){var h=(location.hash||'#calculator').slice(1);if(!views.some(function(v){return v.dataset.view===h;}))h='calculator';
views.forEach(function(v){v.hidden=v.dataset.view!==h;});
[].forEach.call(document.querySelectorAll('nav a'),function(l){var t=l.getAttribute('href').slice(1);var on=t===h||(t==='cities'&&/-[a-z]{2}$/.test(h));if(on)l.setAttribute('aria-current','page');else l.removeAttribute('aria-current');});
window.scrollTo(0,0);}
window.addEventListener('hashchange',show);show();''' if single else ''
    return "<script>\n"+CALC.split("if (typeof module")[0]+f"var RATES={json.dumps(rates)};var CITIES={json.dumps(cities)};"+'''
(function(){var f=document.getElementById('calc');if(!f)return;
var fmt=new Intl.NumberFormat('en-US',{style:'currency',currency:'USD',maximumFractionDigits:0});
var chip={'Published cost-guide estimate':'guide','Municipal average':'muni','Official fee schedule':'fee'};
function read(){return{length:f.length.value,method:f.method.value,slab:f.slab.value,lawn:f.lawn.value,hard:f.hard.value,inspect:f.inspect.checked,cleanout:f.cleanout.checked,city:f.city.value};}
function render(){var i=read(),L=+i.length;var range=document.getElementById('r-range'),sub=document.getElementById('r-sub'),body=document.getElementById('r-lines'),city=document.getElementById('r-city');
if(!(L>=1&&L<=500)){range.textContent='Enter a length from 1 to 500 feet';sub.textContent='';body.innerHTML='';return;}
var e=estimate(i,RATES,CITIES);range.textContent=fmt.format(e.low)+' to '+fmt.format(e.high);
sub.textContent=L+' feet by '+RATES[i.method].label.toLowerCase()+', before anything the range leaves out.';
body.innerHTML='';e.lines.forEach(function(l){var tr=document.createElement('tr');
[[l.label,''],[l.qty+(l.unit?' '+l.unit:''),'num'],[fmt.format(l.low),'num'],[fmt.format(l.high),'num']].forEach(function(c){var td=document.createElement('td');td.textContent=c[0];if(c[1])td.className=c[1];tr.appendChild(td);});
var td=document.createElement('td'),s=document.createElement('span');s.className='chip chip-'+(chip[l.evidence]||'guide');s.textContent=l.evidence;td.appendChild(s);tr.appendChild(td);body.appendChild(tr);});
var c=CITIES[i.city];city.textContent=c?(c.name+': '+c.model.toLowerCase()+'. See the city page for who qualifies.'):'';}
var started=false,done=false,timer=null;
function track(n,d){if(window.umami&&typeof umami.track==='function')umami.track(n,d);}
function start(){if(!started){started=true;track('calculator_start');}}
function complete(){var L=+f.length.value;if(done||!(L>=1&&L<=500))return;done=true;track('calculator_complete',{method:f.method.value});}
function used(){render();start();clearTimeout(timer);timer=setTimeout(complete,4000);}
f.addEventListener('submit',function(ev){ev.preventDefault();render();start();complete();});f.addEventListener('input',used);f.addEventListener('change',used);render();})();
'''+router+"</script>"
ICON="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%231c7a4a'/%3E%3Cpath d='M8 11h10a6 6 0 0 1 6 6v6' fill='none' stroke='%23fff' stroke-width='4' stroke-linecap='round'/%3E%3C/svg%3E"
def shell(title,nav,main,script,meta=None):
    pub_foot=f'<p>Data checked {MONTHS}. An estimate here is not a quote or an inspection. Published by ARCX Inc.</p><p><a href="/methodology/">Methodology</a> · <a href="/cost-data/">Cost data</a> · <a href="/research/">Research</a> · <a href="/cities/">Cities</a> · <a href="{nav[2]}">Disclosure</a></p>'
    if meta and meta.get("noindex"):
        head='<meta name="robots" content="noindex">'; foot=pub_foot
    elif meta:
        d=html.escape(meta["desc"],quote=True); t=html.escape(title,quote=True)
        head=f'<meta name="description" content="{d}"><link rel="canonical" href="{meta["url"]}">'
        head+=f'<meta property="og:type" content="{meta.get("og","website")}"><meta property="og:site_name" content="Sewer Line Cost Calculator"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:url" content="{meta["url"]}"><meta name="twitter:card" content="summary">'
        head+="".join('<script type="application/ld+json">'+json.dumps(j).replace("</","<\\/")+'</script>' for j in meta["ld"])
        if UMAMI_ID: head+=f'<script defer src="https://cloud.umami.is/script.js" data-website-id="{UMAMI_ID}"></script>'
        foot=pub_foot
    else:
        head='<meta name="robots" content="noindex">'
        foot=f'<p>Preview build. Data checked {MONTHS}. An estimate here is not a quote or an inspection. <a href="{nav[2]}">Disclosure</a></p>'
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
{head}<link rel="icon" href="{ICON}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;600;700&family=Source+Serif+4:opsz,wght@8..60,600&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="site"><a class="brand" href="{nav[0][0] if isinstance(nav[0],tuple) else nav[0]}"><span class="mark" aria-hidden="true"></span>Sewer Line Cost Calculator</a><nav aria-label="Sections">{"".join(f'<a href="{h}"{c}>{t}</a>' for h,t,c in nav[1])}</nav></header>
<main id="main">{main}</main>
<footer>{foot}</footer>
{script}</body></html>'''
# single-file preview
views,L=build("single")
main="".join(f'<article data-view="{s}"{"" if s=="calculator" else " hidden"}>{h}</article>' for s,h in views)
os.makedirs("dist/preview",exist_ok=True)
open("dist/preview/index.html","w").write(shell("Sewer Line Cost Calculator",(L("calculator"),[(L(s),t,"") for s,t in VIEWS],L("disclosure")),main,page_script(True)))
# multi-page public build
import shutil
shutil.rmtree("dist/site",ignore_errors=True)
views,L=build("multi")
titles={"calculator":"What does sewer line replacement actually cost?","cost-data":"Sewer line cost data","methodology":"Methodology","trenchless-vs-dig":"Trenchless or dig: sewer line methods compared","repair-vs-replace":"Sewer line repair or replace","cities":"Sewer lateral rules in five cities","research":"Why is Minneapolis's average four times a national guide's?","disclosure":"Disclosure"}
descs={"calculator":"Estimate sewer line repair or replacement cost by length and method. Every rate is linked to its source and labeled by the kind of evidence behind it.",
"cost-data":"Every rate, fee and whole-project figure the calculator uses, with its source, evidence class and the date it was checked. Download as CSV or JSON.",
"methodology":"How the sewer line cost calculator classifies evidence, calculates its range, and will publish completed-project records.",
"trenchless-vs-dig":"Open trench, pipe bursting and pipe lining compared on published per-foot ranges, surface restoration and one city's pilot result.",
"repair-vs-replace":"What smaller sewer line fixes and full replacement are reported to cost, and the questions to ask before you agree to replace.",
"cities":"Who owns the sewer lateral and what help is available in Minneapolis, St. Louis, Fairfax, St. Petersburg and Oakland, from official sources.",
"research":"Minneapolis reports a $13,000 average sewer line replacement. HomeAdvisor reports a $3,319 national average. What each figure measures, and what could explain the gap.",
"disclosure":"How this site is funded, and what it is not."}
def crumbs(items): return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":u} for i,(n,u) in enumerate(items)]}
urls=[]
for s,h in views:
    path=L(s); d="dist/site"+path; os.makedirs(d,exist_ok=True); url=SITE+path
    c=next((c for c in CITIES if c["slug"]==s),None)
    t=titles.get(s) or f'Sewer line rules in {c["name"]}, {c["state"]}'
    desc=descs.get(s) or f'Who owns the sewer line in {c["name"]}, {c["state"]}, what help the city offers, who qualifies, and the inspection and permit rules, from official sources.'
    page={"@context":"https://schema.org","@type":"WebPage","name":t,"url":url,"description":desc,"dateModified":ISO,"inLanguage":"en-US","publisher":ORG,"isPartOf":{"@type":"WebSite","name":"Sewer Line Cost Calculator","url":SITE+"/"}}
    ld=[page]; og="website"
    if s=="calculator":
        ld=[{"@context":"https://schema.org","@type":"WebSite","name":"Sewer Line Cost Calculator","url":SITE+"/","description":desc,"publisher":ORG,"inLanguage":"en-US"},
            {"@context":"https://schema.org","@type":"WebApplication","name":"Sewer Line Cost Calculator","url":SITE+"/","description":desc,"applicationCategory":"UtilitiesApplication","operatingSystem":"Any","isAccessibleForFree":True,"offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"publisher":ORG,"dateModified":ISO}]
    elif s=="research":
        og="article"
        ld=[{"@context":"https://schema.org","@type":"Article","headline":t,"description":desc,"url":url,"mainEntityOfPage":url,"datePublished":ISO,"dateModified":ISO,"author":ORG,"publisher":ORG,"inLanguage":"en-US"},crumbs([("Calculator",SITE+"/"),("Research",url)])]
    elif s=="cost-data":
        ld=[{"@context":"https://schema.org","@type":"Dataset","name":"Sewer line cost data: published rates, municipal figures and fee schedules","description":"Per-foot and per-item rates for sewer line repair and replacement from published national cost guides, one municipal average, official fee schedules and sewer lateral rules in five U.S. cities. Each row carries its source and evidence class. No completed-project records are included yet.","url":url,"creator":ORG,"publisher":ORG,"dateModified":ISO,"isAccessibleForFree":True,"keywords":["sewer line replacement cost","sewer lateral","pipe lining","pipe bursting","municipal sewer lateral programs"],"spatialCoverage":"United States",
             "distribution":[{"@type":"DataDownload","encodingFormat":"application/json","contentUrl":SITE+"/data/rates.json"},{"@type":"DataDownload","encodingFormat":"text/csv","contentUrl":SITE+"/data/municipal-sewer-rules.csv"},{"@type":"DataDownload","encodingFormat":"text/csv","contentUrl":SITE+"/data/projects.csv"}]},crumbs([("Calculator",SITE+"/"),("Cost data",url)])]
    elif c:
        ld=[page,crumbs([("Calculator",SITE+"/"),("Cities",SITE+"/cities/"),(f'{c["name"]}, {c["state"]}',url)])]
    else:
        ld=[page,crumbs([("Calculator",SITE+"/"),(dict(VIEWS)[s],url)])]
    cur=lambda x: ' aria-current="page"' if (x==s or (x=="cities" and c)) else ''
    full=t if s=="calculator" else t+" | Sewer Line Cost Calculator"
    open(d+"index.html","w").write(shell(full,(L("calculator"),[(L(x),y,cur(x)) for x,y in VIEWS],L("disclosure")),f"<article>{h}</article>",page_script(False),{"desc":desc,"url":url,"ld":ld,"og":og}))
    urls.append(url)
open("dist/site/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"  <url><loc>{u}</loc><lastmod>{ISO}</lastmod></url>\n" for u in urls)+"</urlset>\n")
open("dist/site/robots.txt","w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
open(f"dist/site/{INDEXNOW_KEY}.txt","w").write(INDEXNOW_KEY)
open("dist/site/404.html","w").write(shell("Page not found | Sewer Line Cost Calculator",("/",[(L(x),y,"") for x,y in VIEWS],"/disclosure/"),'<article><h1>Page not found</h1><p class="lead">That page does not exist. <a href="/">Go to the calculator</a>.</p></article>',"",{"noindex":True}))
os.makedirs("dist/site/data",exist_ok=True)
with open("dist/site/data/projects.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=PROJECT_FIELDS); w.writeheader(); w.writerows(PROJECTS)
with open("dist/site/data/municipal-sewer-rules.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["municipality","state","model","who_owns","inspection","permit","local_cost_data","sources","checked"])
    for c in CITIES: w.writerow([c["name"],c["state"],c["model"],c["owner"],c["inspect"],c["permit"],c.get("cost") or "",
        "; ".join(sorted({SRC[c[k]][1] for k in("owner_src","help_src","elig_src","inspect_src","permit_src","cost_src") if c.get(k)})),CHECKED])
json.dump(RATES,open("dist/site/data/rates.json","w"),indent=1)
print("built",len(views),"views;",len(urls),"urls; preview bytes",os.path.getsize("dist/preview/index.html"))
