# Every number on the site lives here, with its source. Replace or add rows; the pages rebuild from this file.
CHECKED = "2026-12-02"
SRC = {
 "angi": ("Angi, sewer line replacement or repair costs", "https://www.angi.com/articles/sewer-line-repair-replacement-cost.htm", "Not shown on page"),
 "ha": ("HomeAdvisor, sewer line replacement cost", "https://www.homeadvisor.com/cost/plumbing/repair-a-sewer-main/", "Not shown; title says 2025"),
 "hg": ("HomeGuide, sewer line repair cost", "https://homeguide.com/costs/sewer-line-repair-cost", "Not shown on page"),
 "angimeth": ("Angi, How we get our cost data", "https://www.angi.com/articles/about-our-cost-data-page.htm", "Not shown on page"),
 "mplspdf": ("City of Minneapolis, Private sewer lateral repairs and replacement", "https://www.minneapolismn.gov/media/-www-content-assets/documents/Private-sewer-lateral-repairs-and-replacement.pdf", "January 2026"),
 "mplsprog": ("City of Minneapolis, Private sewer lateral assessment program", "https://www2.minneapolismn.gov/government/departments/public-works/surface-water-sewers/home-sewer-maintenance/private-sewer-lateral-assessment-program/", "Not shown on page"),
 "mplsperm": ("City of Minneapolis, Utility connections permits", "https://www2.minneapolismn.gov/business-services/licenses-permits-inspections/streets-sidewalks-utility/water-utility-permits", "Not shown on page"),
 "stl": ("City of St. Louis, Sewer Lateral Repair Program", "https://www.stlouis-mo.gov/government/departments/street/street-division/sewer-lateral-repair-program.cfm", "Updated 2026-02-26"),
 "stlfee": ("City of St. Louis, Plumbing permit fees", "https://www.stlouis-mo.gov/government/departments/public-safety/building/permits/plumbing-permit-fees.cfm", "Not shown on page"),
 "ffx": ("City of Fairfax, Wastewater Lateral Repair Program", "https://www.fairfaxva.gov/Services/Water/Wastewater/Wastewater-Lateral-Repair-Program", "Not shown on page"),
 "ffxpilot": ("City of Fairfax, Lateral Repair and Replacement Program overview", "https://fairfaxva.gov/home/showpublisheddocument/15471/637279910672570000", "Describes a 2019 to 2020 pilot"),
 "stp": ("City of St. Petersburg, Private Lateral Rehabilitation Rebate Program", "https://www.stpete.org/LateralLines", "Not shown on page"),
 "ebmud": ("EBMUD, Private sewer laterals", "https://www.ebmud.com/wastewater/private-sewer-laterals", "Not shown on page"),
 "ebmudfee": ("EBMUD, Private Sewer Lateral Program fee schedule", "https://ebmud.com/download_file/view/8623", "Effective July 1, 2020"),
}
GUIDE = "Published cost-guide estimate"; MUNI = "Municipal average"; FEE = "Official fee schedule"
# Calculator rates. kind: per_foot, per_sqft, each. Swap in transaction-based rows by changing low/high/evidence/sources.
RATES = {
 "open":   {"label": "Open trench (dig and replace)", "low": 50, "high": 250, "unit": "per foot", "evidence": GUIDE, "sources": ["angi", "ha"], "note": "Two guides from one parent company."},
 "burst":  {"label": "Pipe bursting", "low": 60, "high": 200, "unit": "per foot", "evidence": GUIDE, "sources": ["angi", "ha", "hg"], "note": "The same range appears in all three guides."},
 "lining": {"label": "Pipe lining (cured in place)", "low": 80, "high": 250, "unit": "per foot", "evidence": GUIDE, "sources": ["angi", "ha", "hg"], "note": "Guides give $80 to $250 or $90 to $250."},
 "slab":   {"label": "Added cost under a slab", "low": 150, "high": 350, "unit": "per foot", "evidence": GUIDE, "sources": ["angi", "ha"], "note": "Angi says $150 to $200; HomeAdvisor says $300 to $350. The range spans both."},
 "lawn":   {"label": "Lawn restoration", "low": 1, "high": 12, "unit": "per square foot", "evidence": GUIDE, "sources": ["hg"], "note": "Sod at the low end, landscaping at the high end."},
 "hard":   {"label": "Driveway or other hard surface", "low": 3, "high": 25, "unit": "per square foot", "evidence": GUIDE, "sources": ["hg", "ha"], "note": "Concrete removal at the low end; HomeAdvisor's repair figure at the high end."},
 "inspect":{"label": "Camera inspection", "low": 100, "high": 500, "unit": "each", "evidence": GUIDE, "sources": ["ha", "hg", "angi"], "note": "St. Petersburg's rebate also caps inspection at $500."},
 "permit": {"label": "Permit (no city selected)", "low": 30, "high": 500, "unit": "each", "evidence": GUIDE, "sources": ["hg"], "note": "Replaced by the city's own fee where one is published."},
 "cleanout":{"label": "New cleanout", "low": 500, "high": 2000, "unit": "each", "evidence": GUIDE, "sources": ["hg"], "note": "Single source."},
}
CITIES = [
 {"slug": "minneapolis-mn", "name": "Minneapolis", "state": "Minnesota", "model": "Financing on the property tax bill",
  "owner": "You own and maintain the sewer line all the way to the city main, including the Y-shaped joint under the street.", "owner_src": "mplspdf",
  "help": ["The city's assessment program pays the contractor and adds the cost to your property taxes. It is financing that you repay, not a grant.",
           "Repayment terms: 5 or 10 years up to $10,000; 5, 10 or 15 years from $10,001 to $15,000; up to 20 years above that.",
           "Interest for 2026: 3.80% over 5 years, 4.10% over 10, 4.40% over 15, 4.70% over 20. A $50 administrative fee is added.",
           "Owners aged 65 or older, or permanently and totally disabled, may defer payments; interest still accrues."], "help_src": "mplsprog",
  "elig": ["The property is in Minneapolis.", "Three bids from contractors on the city's Target Market Program vendor list.", "A completed, notarized Sewer Service Line Repair Agreement."], "elig_src": "mplsprog",
  "inspect": "No inspection is required. The city advises a camera check of the line when you buy a home.", "inspect_src": "mplspdf",
  "permit": "Sewer, water and repair permits in the public right of way cost $160 for up to 75 feet, then $1.40 for each additional foot.", "permit_src": "mplsperm",
  "permit_calc": {"base": 160, "included_ft": 75, "per_ft": 1.40},
  "cost": "The city reports an average replacement cost of $13,000, with a range of $2,150 to $62,000, based on recent projects. It does not say how many projects.", "cost_src": "mplspdf"},
 {"slug": "st-louis-mo", "name": "St. Louis", "state": "Missouri", "model": "City repair under the street, funded by a yearly fee",
  "owner": "The entire sewer lateral from your home to the sewer district main is private property.", "owner_src": "stl",
  "help": ["The city's Sewer Lateral Repair Program repairs breaks under the public right of way at no charge to the owner.",
           "It is funded by a $28 fee on the property tax bills of residential properties with six or fewer units.",
           "It does not cover breaks under private property, or clearing clogs and tree roots anywhere on the line."], "help_src": "stl",
  "elig": ["Residential property with six or fewer units.", "Real estate taxes fully paid.", "The break is under the right of way, shown by a licensed plumber's statement and video."], "elig_src": "stl",
  "inspect": "To use the program, a plumber licensed in the city must inspect the line and provide a report and video.", "inspect_src": "stl",
  "permit": "Plumbing permits are issued only to contractors licensed by the city. The application fee is $30; other permit charges are listed on the city's fee page.", "permit_src": "stlfee",
  "cost": None},
 {"slug": "fairfax-va", "name": "Fairfax", "state": "Virginia", "model": "Percentage reimbursement",
  "owner": "You are responsible for the wastewater lateral all the way to the main in the public right of way.", "owner_src": "ffx",
  "help": ["Replacing the entire lateral on private property only: 25% reimbursed, up to $3,250. Trenchless methods are encouraged.",
           "A repair in the right of way only: 25% reimbursed, up to $3,250.",
           "Replacing the entire lateral from the home to the main: 75% reimbursed, up to $6,500.",
           "The program is funded by a wastewater lateral charge of $18 a year for residential customers."], "help_src": "ffx",
  "elig": ["You are a City of Fairfax wastewater customer.", "The application is submitted before work begins, with at least two quotes and one camera video.", "Emergency repairs can be approved within four hours."], "elig_src": "ffx",
  "inspect": "One camera video of the lateral is required with every application.", "inspect_src": "ffx",
  "permit": "Your contractor needs a plumbing permit, and a right-of-way permit if the work reaches the street. The program page does not state the fees.", "permit_src": "ffx",
  "cost": "The city says a 2019 to 2020 pilot found pipe lining more than 50% cheaper than open-trench replacement. It published no dollar amounts.", "cost_src": "ffxpilot"},
 {"slug": "st-petersburg-fl", "name": "St. Petersburg", "state": "Florida", "model": "Capped rebate",
  "owner": "You maintain the lateral from your home to your property line. The city ordinance extends that duty to the right of way or easement.", "owner_src": "stp",
  "help": ["The Private Lateral Rehabilitation Rebate Program rebates eligible inspection and rehabilitation costs up to $5,000 in its current phase (Phase 2).",
           "Within that: up to $500 for the inspection and up to $150 per linear foot for rehabilitation.",
           "Phase 1, for homes in designated high-leakage areas, offered a full rebate.",
           "Rebates are one per property, first come, first served, while funding lasts."], "help_src": "stp",
  "elig": ["A single-family home in the city's wastewater service area, connected directly to the city sewer.", "No earlier rebate, and no outstanding liens or fees.",
           "An official approval letter from the city before any inspection or work is scheduled.", "A licensed plumbing contractor registered on the city's Building Department list."], "elig_src": "stp",
  "inspect": "A camera inspection by a registered plumber is required, and only after the city's approval letter.", "inspect_src": "stp",
  "permit": "The city Building Department must permit or inspect all repairs, replacements and lining. The program page does not state the fee.", "permit_src": "stp",
  "cost": None},
 {"slug": "oakland-ca", "name": "Oakland", "state": "California", "model": "Mandatory inspection, no subsidy",
  "owner": "Oakland is in the East Bay regional program run with EBMUD. The owner is responsible for the private sewer lateral serving the property.", "owner_src": "ebmud",
  "help": ["The regional program pages list no grant or rebate.", "A Time Extension Certificate allows the work to be finished after a sale closes: 180 days, with a fee and a $4,500 refundable deposit."], "help_src": "ebmud",
  "elig": ["The requirement applies when you buy or sell a property, build or remodel for more than $100,000, or change the water meter size."], "elig_src": "ebmud",
  "inspect": "A Compliance Certificate showing the lateral is leak-free is required to close escrow, to get final sign-off on a remodel over $100,000, or when the meter size changes. EBMUD inspects to verify.", "inspect_src": "ebmud",
  "permit": "The Compliance Certificate fee is $270 under EBMUD's schedule effective July 1, 2020; confirm the current fee with EBMUD. City permits may also be required.", "permit_src": "ebmudfee",
  "cost": None},
]
# Individual project records. Evidence classes: Completed invoice, Accepted bid, Municipal average, Published cost-guide estimate.
PROJECT_FIELDS = ["project_id","municipality","state","completion_date","work_type","method","linear_feet","total_cost","itemized_costs","municipal_reimbursement","net_homeowner_cost","source_document","source_url","evidence_class","missing_fields","date_added"]
PROJECTS = [
 {"project_id":"MN-MPLS-AVG-2026","municipality":"Minneapolis","state":"MN","completion_date":"","work_type":"Replacement","method":"Not stated","linear_feet":"","total_cost":"13000","itemized_costs":"","municipal_reimbursement":"0","net_homeowner_cost":"13000","source_document":"Private sewer lateral repairs and replacement (city fact sheet, January 2026)","source_url":SRC["mplspdf"][1],"evidence_class":MUNI,"missing_fields":"completion_date; method; linear_feet; itemized_costs; number of projects","date_added":CHECKED},
]

# Site settings
INDEXNOW_KEY = "b14a076fca2b0c6d6921ce61001c3449"  # served at /<key>.txt for IndexNow (Bing and others)
UMAMI_ID = ""  # paste the Umami Cloud website ID here to turn on cookieless analytics
