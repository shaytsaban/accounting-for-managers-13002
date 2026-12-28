/* ===== interactive calculators: type inputs, read results live ===== */
(function(){
const money=x=>{const r=Math.round(Math.abs(x)*100)/100,s=r.toLocaleString('en-US',{minimumFractionDigits:0,maximumFractionDigits:2});return (x<0&&r?'−':'')+s;};
const sgn=x=>(x>0?'+':'')+money(x);
const fr=(a,b)=>`<span class="frac"><span>${a}</span><span>${b}</span></span>`;
const eq=s=>`<div class="eq" dir="ltr">${s}</div>`;
const heb=s=>`<span class="mh" dir="rtl">${s}</span>`;
const res=(l,v,cls,main)=>`<div class="res${cls===1?' sec':cls?' '+cls:''}"><span>${l}</span><b${main?' data-res':''}>${v}</b></div>`;
const ln=s=>`<p class="ln">${s}</p>`;
const n=s=>`<span class="n">${s}</span>`;
const err=s=>`<div class="err">${s}</div>`;
function num(s){s=String(s).replace(/[,\s]/g,'').replace('−','-');return s===''?NaN:Number(s);}

const need=(v,keys)=>keys.every(k=>Number.isFinite(v[k]));
const BAD='הקלידו מספרים תקינים בכל השדות.';
const it=(lab,x)=>`<span class="it">${lab}<span class="n">${sgn(x)}</span></span>`;
/* a transaction: what happens to each line, by side of the equation */
const EV={
 service:{cash:1,f:(a,c)=>({A:[['מזומן',c],['לקוחות',a-c]],L:[],E:[['הכנסות משירותים',a]]})},
 issue:{f:a=>({A:[['מזומן',a]],L:[],E:[['הון מניות',a]]})},
 loan:{f:a=>({A:[['מזומן',a]],L:[['הלוואה',a]],E:[]})},
 elec:{f:a=>({A:[],L:[['זכאים',a]],E:[['הוצאות חשמל',-a]]})},
 paysup:{f:a=>({A:[['מזומן',-a]],L:[['ספקים',-a]],E:[]})},
 collect:{f:a=>({A:[['מזומן',a],['לקוחות',-a]],L:[],E:[]})},
 div:{cash:1,f:(a,c)=>({A:[['מזומן',-c]],L:[['דיבידנד לשלם',a-c]],E:[['עודפים',-a]]})},
 machine:{cash:1,f:(a,c)=>({A:[['מכונה',a],['מזומן',-c]],L:[['ספקים',a-c]],E:[]})},
 adv:{f:a=>({A:[['מזומן',a]],L:[['הכנסה נדחית',a]],E:[]})},
 prep:{f:a=>({A:[['הוצאות מראש',a],['מזומן',-a]],L:[],E:[]})}
};
const C={
eq(v){if(!need(v,['a','l']))return err(BAD);const e=v.a-v.l;
 return eq(`${heb('הון עצמי')} = ${heb('נכסים')} − ${heb('התחייבויות')}`)+eq(`${money(e)} = ${money(v.a)} − ${money(v.l)}`)+res('הון עצמי',money(e),'',1)+eq(`${money(v.a)} = ${money(v.l)} + ${money(e)}`)+ln(e<0?'ההתחייבויות גדולות מן הנכסים: ההון העצמי שלילי.':'השוויון נשמר תמיד, כי ההון העצמי הוא היתרה.');},
class(v){if(!need(v,['m']))return err(BAD);if(v.m<0)return err('מספר החודשים חייב להיות חיובי.');const cur=v.m<=12,isA=v.k==='a',label=isA?(cur?'נכס שוטף':'נכס לא שוטף'):(cur?'התחייבות שוטפת':'התחייבות לא שוטפת');
 return res('סיווג',label,'',1)+ln(`${n(v.m)} חודשים ממועד הדיווח ${cur?'אינם עולים על שנה':'עולים על שנה'}.`)+ln('הקו הוא פרק הזמן הצפוי ממועד הדיווח. השאלה אם כבר נעשה שימוש בנכס איננה משנה.');},
re(v){if(!need(v,['o','n','d']))return err(BAD);const c=v.o+v.n-v.d;
 return eq(`${heb('עודפים לסוף שנה')} = ${heb('לתחילת השנה')} + ${heb('רווח נקי')} − ${heb('דיבידנדים')}`)+eq(`${money(c)} = ${money(v.o)} ${v.n<0?'−':'+'} ${money(Math.abs(v.n))} − ${money(v.d)}`)+res('עודפים לסוף שנה',money(c),'',1)+ln(v.n<0?'הפסד מקטין את העודפים.':'רווח מגדיל את העודפים, ודיבידנד מקטין אותם.');},
bs(v){const k=['cash','ar','inv','ppe','ap','acc','st','lt','cap','re'];if(!need(v,k))return err(BAD);const ca=v.cash+v.ar+v.inv,ta=ca+v.ppe,cl=v.ap+v.acc+v.st,tl=cl+v.lt,e=v.cap+v.re,tle=tl+e,d=ta-tle;
 return res('סך נכסים שוטפים',money(ca),'mini')+res('סך נכסים',money(ta),'mini end',1)+res('סך התחייבויות שוטפות',money(cl),'mini')+res('סך התחייבויות',money(tl),'mini')+res('סך הון עצמי',money(e),'mini')+res('סך התחייבויות והון עצמי',money(tle),'mini')+(d?`<div class="warn">המאזן אינו מאוזן: הפרש של ${n(money(Math.abs(d)))}. עסקה מתועדת תמיד בשני מקומות לפחות.</div>`:'<div class="ok">המאזן מאוזן: סך הנכסים שווה לסך ההתחייבויות וההון העצמי.</div>');},
pl(v){if(!need(v,['s','c','m','g','f','t']))return err(BAD);const gp=v.s-v.c,op=gp-v.m-v.g,bt=op-v.f,ni=bt-v.t;
 return res('רווח גולמי',money(gp),'mini')+res('רווח תפעולי',money(op),'mini')+res('רווח לפני מסים על ההכנסה',money(bt),'mini')+res(ni<0?'הפסד נקי':'רווח נקי',money(ni),'mini end',1)+eq(`${money(gp)} = ${money(v.s)} − ${money(v.c)}`)+eq(`${money(op)} = ${money(gp)} − ${money(v.m)} − ${money(v.g)}`)+ln(ni<0?'הפסד מקטין את העודפים שבהון העצמי.':'הרווח הנקי ״זורם״ למאזן ומגדיל את העודפים.');},
svc(v){if(!need(v,['t','n','d']))return err(BAD);if(v.n<=0||v.d<0||v.d>v.n)return err('מספר החודשים שבוצעו חייב להיות בין 0 למשך החוזה.');const now=v.t*v.d/v.n,left=v.t-now,prov=v.side==='prov';
 return eq(`${money(now)} = ${fr(money(v.t),v.n)} × ${v.d}`)+res(prov?'הכנסה בדוח רווח והפסד':'הוצאה בדוח רווח והפסד',money(now),'',1)+res(prov?'הכנסה נדחית: התחייבות':'הוצאות מראש: נכס',money(left),1)+res('מזומן ששולם מראש',money(v.t),1)+ln(prov?'היתרה היא שירות שהחברה עוד חייבת לספק.':'היתרה היא שירות שהחברה עוד זכאית לקבל.');},
txn(v){if(!need(v,['a','c']))return err(BAD);const e=EV[v.ev];if(!e)return err(BAD);if(v.a<0)return err('סכום העסקה חייב להיות חיובי.');if(e.cash&&(v.c<0||v.c>v.a))return err('החלק שבמזומן חייב להיות בין 0 לסכום העסקה.');
 const r=e.f(v.a,e.cash?v.c:0),clean=x=>x.filter(p=>p[1]!==0),sum=x=>x.reduce((s,p)=>s+p[1],0),A=clean(r.A),L=clean(r.L),Q=clean(r.E),da=sum(A),dl=sum(L),dq=sum(Q);
 const col=(t,x)=>`<div class="fxc"><b>${t}</b>${x.length?x.map(p=>it(p[0],p[1])).join(''):'<span class="it">אין שינוי</span>'}</div>`;
 return `<div class="fx">${col('נכסים',A)}${col('התחייבויות',L)}${col('הון עצמי',Q)}</div>`+eq(`${money(da)} = ${money(dl)} + ${dq<0?'('+money(dq)+')':money(dq)}`)+res('שינוי בסך המאזן',sgn(da),'',1)+ln(!e.cash?'השדה ״מתוכו במזומן״ אינו משפיע על אירוע זה.':(da===0?'סך המאזן לא השתנה.':'לכל סעיף שהשתנה יש סעיף מקביל.'));},
int(v){if(!need(v,['p','r','m']))return err(BAD);const x=v.p*(v.r/100)*v.m/12;
 return eq(`${money(x)} = ${money(v.p)} × ${v.r}% × ${fr(v.m,12)}`)+res('הוצאת ריבית בתקופה',money(x),'',1)+res('ריבית לשלם, אם טרם שולמה',money(x),1)+ln('ההוצאה נרשמת לפי חלוף הזמן, ולא לפי מועד התשלום. הקרן עצמה מסווגת לפי מועד פירעונה.');}
/* lesson 5: where an event goes in the statement of cash flows, and with which sign */
,cfcls(v){if(!need(v,['a']))return err(BAD);if(v.a<0)return err('הקלידו סכום חיובי, כפי שהוא מופיע בשאלה.');
 const T={buyppe:['השקעה',-1,'רכישת רכוש קבוע: כסף שיצא, ולכן במינוס.'],sellppe:['השקעה',1,'כל התמורה שהתקבלה. רווח הון או הפסד הון מנוטרל בנפרד, בהתאמות לרווח.'],
 buyre:['השקעה',-1,'רכישת נדל״ן להשקעה: כסף שיצא, ולכן במינוס.'],sellre:['השקעה',1,'מכירת נדל״ן להשקעה: כל התמורה שהתקבלה במזומן.'],buytr:['השקעה',-1,'רכישת השקעות למסחר: פעילות השקעה בקורס.'],selltr:['השקעה',1,'התמורה ממכירתן.'],
 issue:['מימון',1,'כסף מבעלי המניות: כל התמורה, נטו מעלויות ההנפקה. לא הערך הנקוב.'],bond:['מימון',1,'כסף מן המשקיעים: התמורה, לא הערך הנקוב.'],loan:['מימון',1,'כסף מן הבנק.'],
 repay:['מימון',-1,'כסף שחזר לבנק.'],divpaid:['מימון',-1,'כסף לבעלי המניות, רק מה ששולם.'],divdecl:['לא בתזרים',0,'לא עבר מזומן. ההכרזה מקטינה את העודפים ומוסיפה דיבידנד לשלם.'],
 dep:['שוטפת',1,'הפחת הקטין את הרווח, ולא יצא כסף. לכן מוסיפים אותו לרווח. לא נכנס כסף.'],fvgain:['שוטפת',-1,'עליית הערך הגדילה את הרווח, ולא נכנס כסף. לכן מפחיתים אותה מן הרווח.'],
 fvloss:['שוטפת',1,'ירידת הערך הקטינה את הרווח, ולא יצא כסף. לכן מוסיפים אותה לרווח.'],arup:['שוטפת',-1,'שינוי ביתרת הלקוחות: מכרנו ולא גבינו.'],apup:['שוטפת',1,'שינוי ביתרת הספקים: צרכנו ועוד לא שילמנו.']}[v.ev];
 if(!T)return err(BAD);const x=T[1]*v.a,shown=T[1]===0?'0':(x<0?'('+money(-x)+')':'+'+money(x));
 return res('הפעילות',T[0],1)+res(T[0]==='שוטפת'?'התאמה לרווח':T[1]?'תזרים':'בתזרים',shown,'',1)+ln(T[2]);},
cfwc(v){if(!need(v,['a']))return err(BAD);if(v.a<0)return err('הקלידו את גודל השינוי, בלי סימן. הכיוון נבחר למעלה.');
 const asset={ar:1,db:1,inv:1}[v.it]===1,up=v.dir==='up',sg=(asset?-1:1)*(up?1:-1),x=sg*v.a;
 const S={ar:['מכרנו ולא גבינו: ההכנסה ברווח, הכסף לא בקופה.','גבינו חובות ישנים: כסף נכנס.'],db:['החייב עוד לא החזיר.','החייב החזיר: כסף נכנס.'],
 inv:['קנינו מלאי ששילמנו עליו, ועוד לא נמכר.','מלאי ישן נמכר ונרשם כהוצאה, והשנה לא יצא בגינו כסף.'],ap:['צרכנו ועוד לא שילמנו: הכסף עוד אצלנו.','שילמנו לספקים חובות ישנים.'],
 cr:['הוצאה של השנה, שטרם שולמה.','שילמנו השנה הוצאות של השנה הקודמת.']}[v.it];if(!S)return err(BAD);
 return res('התאמה לרווח',x<0?'('+money(-x)+')':'+'+money(x),'',1)+ln((asset?'נכס: הפוך לכיוון. ':'התחייבות: באותו כיוון. ')+S[up?0:1]);}
/* lesson 6: the same amount added to (or taken from) the numerator and the denominator of a ratio */
,rtsame(v){if(!need(v,['n','d','a']))return err(BAD);if(v.n<0||v.d<=0||v.a<0)return err('המונה והסכום אינם שליליים, והמכנה גדול מאפס.');
 const s=v.op==='sub'?-1:1,n2=v.n+s*v.a,d2=v.d+s*v.a;if(d2<=0||n2<0)return err('הסכום גדול מדי: המונה או המכנה יורדים מתחת לאפס.');
 const r1=v.n/v.d,r2=n2/d2,dir=Math.abs(r2-r1)<1e-9?'ללא שינוי':r2>r1?'עולה':'יורד',pos=Math.abs(r1-1)<1e-9?'שווה ל-1':r1>1?'גדול מ-1':'קטן מ-1';
 return eq(`${fr(money(v.n),money(v.d))} = ${r1.toFixed(2)}`)+eq(`${fr(money(n2),money(d2))} = ${r2.toFixed(2)}`)+res('היחס לפני',r1.toFixed(2),1)+res('היחס אחרי',r2.toFixed(2),'',1)+res('הכיוון',dir,1)
  +ln(`היחס לפני ${pos}. ${s>0?'הוספה':'הפחתה'} של אותו סכום למונה ולמכנה ${Math.abs(r1-1)<1e-9?'משאירה אותו 1.':s>0?'מקרבת אותו ל-1.':'מרחיקה אותו מ-1.'}`);},
/* lesson 6: one event, four ratios before and after */
rtall(v){if(!need(v,['ca','inv','cl','tl','eq','a']))return err(BAD);
 if(v.ca<=0||v.cl<=0||v.eq<=0||v.inv<0||v.a<0)return err('הקלידו סכומים חיוביים. הנכסים השוטפים, ההתחייבויות השוטפות וההון העצמי גדולים מאפס.');
 if(v.inv>v.ca)return err('המלאי הוא חלק מן הנכסים השוטפים, ולכן אינו גדול מהם.');if(v.tl<v.cl)return err('סך ההתחייבויות כולל את ההתחייבויות השוטפות, ולכן אינו קטן מהן.');
 const E={ltloan:[1,0,0,1,0,'הלוואה לזמן ארוך במזומן: הנכסים השוטפים עלו, וההתחייבויות שאינן שוטפות עלו.'],stloan:[1,0,1,1,0,'הלוואה לזמן קצר במזומן: נכס שוטף והתחייבות שוטפת עלו באותו סכום.'],
 issue:[1,0,0,0,1,'הנפקת מניות במזומן: הנכסים השוטפים וההון העצמי עלו.'],paysup:[-1,0,-1,-1,0,'תשלום לספקים: המזומן והספקים ירדו באותו סכום.'],
 repay:[-1,0,0,-1,0,'פירעון הלוואה לזמן ארוך במזומן: הנכסים השוטפים ירדו, וההתחייבויות שאינן שוטפות ירדו.'],invcr:[1,1,1,1,0,'קניית מלאי באשראי: מלאי וספקים עלו באותו סכום.'],
 invcash:[0,1,0,0,0,'קניית מלאי במזומן: מזומן ירד ומלאי עלה. סך הנכסים השוטפים לא השתנה.'],buyppe:[-1,0,0,0,0,'קניית רכוש קבוע במזומן: נכס שוטף הפך לנכס שאינו שוטף. סך הנכסים לא השתנה.'],
 sellppe:[1,0,0,0,0,'מכירה לפי הערך בספרים, במזומן: נכס שאינו שוטף הפך למזומן.'],collect:[0,0,0,0,0,'גבייה מלקוחות: מזומן עלה ולקוחות ירדו. אף רכיב של היחסים לא השתנה.'],
 div:[-1,0,0,0,-1,'דיבידנד שהוכרז ושולם: המזומן והעודפים ירדו.']}[v.ev];
 if(!E)return err(BAD);const a=v.a,ca2=v.ca+E[0]*a,inv2=v.inv+E[1]*a,cl2=v.cl+E[2]*a,tl2=v.tl+E[3]*a,eq2=v.eq+E[4]*a;
 if(ca2<0||cl2<=0||eq2<=0||tl2<0||inv2>ca2)return err('הסכום גדול מדי ביחס לנתונים: אחד הרכיבים יורד מתחת לאפס.');
 const R=(c,i,l,t,q)=>[c/l,(c-i)/l,t/q,q/(t+q)],b=R(v.ca,v.inv,v.cl,v.tl,v.eq),f=R(ca2,inv2,cl2,tl2,eq2),nm=['יחס שוטף','יחס מהיר','מנוף פיננסי','הון עצמי לנכסים'];
 const w=(x,y)=>Math.abs(y-x)<1e-9?'ללא שינוי':y>x?'עולה':'יורד';
 const rows=nm.map((t,i)=>`<tr><td>${t}</td><td>${n(b[i].toFixed(2))}</td><td>${n(f[i].toFixed(2))}</td><td><b>${w(b[i],f[i])}</b></td></tr>`).join('');
 return `<table class="dt rtt"><tr><th>היחס</th><th>לפני</th><th>אחרי</th><th>הכיוון</th></tr>${rows}</table>`+res('יחס שוטף אחרי',f[0].toFixed(2),'',1)+ln(E[5]);},
/* lesson 6: one change in the income statement, three profit margins */
mgev(v){if(!need(v,['s','c','o','f','t','a']))return err(BAD);if(v.s<=0||v.c<0||v.o<0||v.f<0||v.t<0||v.a<0)return err('הקלידו סכומים חיוביים. המכירות גדולות מאפס.');
 const E={gaup:[0,0,1,0,0,'הוצאות הנהלה וכלליות: מתחת לרווח הגולמי.'],sellup:[0,0,1,0,0,'הוצאות מכירה ושיווק: מתחת לרווח הגולמי.'],cogsdown:[0,-1,0,0,0,'עלות המכירות: השורה שמתחת למכירות. משפיעה על כל השיעורים.'],
 priceup:[1,0,0,0,0,'מחיר גבוה יותר לאותה כמות: המכירות עלו, והעלויות לא. המחשבון משאיר את המס באותו סכום.'],intdown:[0,0,0,-1,0,'הוצאות מימון: מתחת לרווח התפעולי. משפיעות רק על השיעור הנקי.'],
 taxdown:[0,0,0,0,-1,'מסים על ההכנסה: השורה האחרונה. משפיעים רק על השיעור הנקי.']}[v.ev];if(!E)return err(BAD);
 const s2=v.s+E[0]*v.a,c2=v.c+E[1]*v.a,o2=v.o+E[2]*v.a,f2=v.f+E[3]*v.a,t2=v.t+E[4]*v.a;if(c2<0||t2<0||f2<0)return err('הסכום גדול מן השורה שהוא מקטין.');
 const M=(s,c,o,f,t)=>[(s-c)/s,(s-c-o)/s,(s-c-o-f-t)/s],b=M(v.s,v.c,v.o,v.f,v.t),q=M(s2,c2,o2,f2,t2),pc=x=>(Math.round(x*10000)/100)+'%';
 const w=(x,y)=>Math.abs(y-x)<1e-12?'ללא שינוי':y>x?'עולה':'יורד',nm=['שיעור רווח גולמי','שיעור רווח תפעולי','שיעור רווח נקי'];
 const rows=nm.map((t,i)=>`<tr><td>${t}</td><td>${n(pc(b[i]))}</td><td>${n(pc(q[i]))}</td><td><b>${w(b[i],q[i])}</b></td></tr>`).join('');
 return `<table class="dt rtt"><tr><th>השיעור</th><th>לפני</th><th>אחרי</th><th>הכיוון</th></tr>${rows}</table>`+res('שיעור רווח נקי אחרי',pc(q[2]),'',1)+ln(E[5]);}
};
window.__calc=C;
$$('.calc').forEach(box=>{const id=box.dataset.calc,out=$('#out-'+id),ins=$$('[data-k]',box);
 const run=()=>{const v={};ins.forEach(i=>{v[i.dataset.k]=i.tagName==='SELECT'?i.value:num(i.value);});try{out.innerHTML=C[id](v);}catch(e){out.innerHTML=err(BAD);}};
 ins.forEach(i=>{i.addEventListener('input',run);i.addEventListener('change',run);});run();});
})();
