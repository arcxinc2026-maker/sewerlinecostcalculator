(function(){var ID="G-WTLKLXJ3K6";if(!ID)return;var K="rpc-analytics-consent",L=false,Q=[];
function g(){try{return localStorage.getItem(K)}catch(e){return null}}
function s(v){try{localStorage.setItem(K,v)}catch(e){}}
function wipe(){document.cookie.split(";").forEach(function(c){var n=c.split("=")[0].trim();if(n.indexOf("_ga")===0){var h=location.hostname;[h,"."+h,"."+h.split(".").slice(-2).join(".")].forEach(function(d){document.cookie=n+"=; path=/; domain="+d+"; expires=Thu, 01 Jan 1970 00:00:00 GMT"})}})}
function load(){if(L)return;L=true;window.dataLayer=window.dataLayer||[];function t(){dataLayer.push(arguments)}window.gtag=t;
t("consent","default",{ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied",analytics_storage:"denied"});
t("consent","update",{analytics_storage:"granted"});
var e=document.createElement("script");e.async=true;e.src="https://www.googletagmanager.com/gtag/js?id="+ID;document.head.appendChild(e);
t("js",new Date());t("config",ID,{anonymize_ip:true,allow_google_signals:false,allow_ad_personalization_signals:false});
Q.splice(0).forEach(function(a){t("event",a[0],a[1])})}
window.rpcTrack=function(n,d){d=d||{};if(L&&window.gtag){window.gtag("event",n,d)}else if(g()!=="denied"){Q.push([n,d])}};
var box=null;
function close(){if(box){box.remove();box=null}}
function ask(){close();box=document.createElement("div");box.setAttribute("role","dialog");box.setAttribute("aria-label","Analytics cookies");
box.style.cssText="position:fixed;left:0;right:0;bottom:0;z-index:9999;background:#fff;border-top:2px solid #1f2937;padding:16px;font:400 15px/1.5 system-ui,sans-serif;color:#111;box-shadow:0 -4px 16px rgba(0,0,0,.12)";
var w=document.createElement("div");w.style.cssText="max-width:820px;margin:0 auto;display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between";
var p=document.createElement("p");p.style.cssText="margin:0;flex:1 1 320px";
p.innerHTML='We use Google Analytics cookies to count visits and see which pages are read. They are off until you choose. Nothing is used for advertising. <a href="/methodology/#privacy" style="color:#1c4ed8">How we use data</a>.';
var b=document.createElement("div");b.style.cssText="display:flex;gap:10px";
function mk(label,fn){var x=document.createElement("button");x.type="button";x.textContent=label;
x.style.cssText="font:inherit;font-weight:600;padding:10px 20px;min-width:120px;border:2px solid #1f2937;border-radius:6px;background:#fff;color:#111;cursor:pointer";
x.onclick=fn;return x}
b.appendChild(mk("Accept",function(){s("granted");close();load()}));
b.appendChild(mk("Decline",function(){s("denied");wipe();close()}));
w.appendChild(p);w.appendChild(b);box.appendChild(w);document.body.appendChild(box)}
window.rpcConsent=function(ev){if(ev&&ev.preventDefault)ev.preventDefault();ask()};
if(g()==="granted"){load()}else if(g()!=="denied"){if(document.body){ask()}else{document.addEventListener("DOMContentLoaded",ask)}}})();(function(){function h(e){var a=e.target&&e.target.closest?e.target.closest('a'):null;if(!a)return;var u=a.getAttribute('href')||'';
if(/\.(csv|xlsx|json)(\?|$)/i.test(u)){if(window.rpcTrack)rpcTrack('research_download',{file:u.split('/').pop()});return}
if(/^mailto:/i.test(u)){if(window.rpcTrack)rpcTrack('email_inquiry_click',{from:location.pathname});return}
if(/^https?:/i.test(u)&&a.hostname&&a.hostname!==location.hostname){if(window.rpcTrack)rpcTrack('referral_click',{host:a.hostname})}}
document.addEventListener('click',h,true)})();
