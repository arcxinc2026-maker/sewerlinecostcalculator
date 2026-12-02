const estimate=require('./calc.js');
const RATES=require('./dist/site/data/rates.json');
const CITIES={'minneapolis-mn':{name:'Minneapolis',permit_calc:{base:160,included_ft:75,per_ft:1.4}}};
const T=[[{length:40,method:'open',lawn:120,inspect:true},2250,12440],[{length:40,method:'burst',inspect:true},2530,9000],[{length:40,method:'lining',inspect:true},3330,11000],[{length:60,method:'open',slab:15,hard:100,cleanout:true,inspect:true},6180,25750],[{length:75,method:'open',inspect:true,city:'minneapolis-mn'},4010,19410],[{length:10,method:'lining',inspect:true},930,3500]];
let ok=true;T.forEach((t,i)=>{const e=estimate(t[0],RATES,CITIES);const p=e.low===t[1]&&e.high===t[2];ok=ok&&p;console.log('T'+(i+1),e.low,e.high,p?'pass':'FAIL');});process.exit(ok?0:1);
