// Mein Vorrat – Planer-Prüfung: node check.js [pfad/zu/index.html]
// Spielt Datums- und Takt-Szenarien durch und prüft die Regeln. Endet mit "CHECK OK" oder Exit-Code 1.
const {chromium}=require('playwright');const path=require('path');
const FILE='file://'+path.resolve(process.argv[2]||path.join(__dirname,'index.html'));
const go=async(p,v)=>{await p.evaluate(v=>{location.hash=v},v);await p.waitForTimeout(60)};
const DAY=864e5,pd=s=>new Date(s+'T00:00:00');
(async()=>{const b=await chromium.launch();let bad=0;const fail=m=>{bad++;console.log('  ✗ '+m)};
 const base=new Date();base.setHours(10,0,0,0);
 const cases=[];for(const off of [0,1,3,6,10])for(const takt of [0,1,2,3])cases.push({off,takt});
 for(const c of cases){
  const ctx=await b.newContext({viewport:{width:390,height:800}});const p=await ctx.newPage();const errs=[];
  p.on('pageerror',e=>errs.push(e.message));
  const now=new Date(base.getTime()+c.off*DAY);await p.clock.setFixedTime(now);
  await p.addInitScript(t=>localStorage.setItem('vorrat-takt',String(t)),c.takt);
  await p.goto(FILE);
  const plan=await p.evaluate(()=>window.__PLAN);const db=await p.evaluate(()=>JSON.parse(document.getElementById('db').textContent));
  const width=await p.evaluate(()=>document.documentElement.scrollWidth);
  const dupes=await p.evaluate(()=>{const n=[...document.querySelectorAll('.shop label .w>span')].map(s=>s.textContent);return n.filter((x,i)=>n.indexOf(x)!==i)});
  const label=`+${c.off} Tage, Takt ${c.takt||'Portionen'}`;
  const today=new Date(now.getFullYear(),now.getMonth(),now.getDate());
  if(errs.length)fail(`${label}: Skriptfehler ${errs.join(' | ')}`);
  const waste=await p.evaluate(()=>window.__WASTE||[]);if(waste.length)console.log(`  ~ ${label}: verdirbt ohne Plan: ${waste.join(', ')}`);
  if(width>392)fail(`${label}: Seite zu breit (${width}px)`);
  if(dupes.length)fail(`${label}: doppelt auf der Einkaufsliste: ${dupes.join(', ')}`);
  if(!plan||plan.length<Math.min(5,db.meta.horizon))fail(`${label}: nur ${plan&&plan.length} Gerichte geplant`);
  const ids=new Set();let prev=null;
  const fishDays=db.done.filter(d=>(d.h||[]).some(h=>h==='fisch'||h==='omega3')).map(d=>pd(d.date));
  plan.forEach((g,i)=>{const dd=pd(g.date);
   if(dd<today)fail(`${label}: ${g.id} liegt in der Vergangenheit`);
   if(ids.has(g.id))fail(`${label}: ${g.id} doppelt`);ids.add(g.id);
   if(prev){const gap=Math.round((dd-pd(prev.date))/DAY),want=c.takt||prev.days;if(gap!==want)fail(`${label}: Abstand ${gap} statt ${want} vor ${g.id}`);
    if(prev.protein===g.protein){if(g.rescue||prev.rescue)console.log(`  ~ ${label}: gleiche Eiweißquelle hintereinander (${g.protein}) – erlaubt, weil sonst etwas verdirbt`);else fail(`${label}: gleiche Eiweißquelle hintereinander (${g.protein})`)}
    if(prev.carb===g.carb)console.log(`  ~ ${label}: gleiche Beilage hintereinander (${g.carb}) – nur erlaubt, um etwas vor dem Verderben zu retten`);
    if(prev.base===g.base)console.log(`  ~ ${label}: gleiche Soße hintereinander (${g.base}) ${prev.id}/${g.id}`)}
   const done=db.done.find(d=>d.id===g.id&&(dd-pd(d.date))/DAY<14);if(done)fail(`${label}: ${g.id} wurde vor <14 Tagen gekocht`);
   if(g.fish){for(const f of fishDays)if(Math.abs(dd-f)/DAY<db.meta.fishEveryDays)fail(`${label}: Fisch ${g.id} zu nah an Fisch vom ${f.toISOString().slice(0,10)}`);fishDays.push(dd)}
   const we=dd.getDay()===0||dd.getDay()===6;if(g.type==='weekend'&&!we)fail(`${label}: Wochenend-Rezept ${g.id} auf Werktag`);
   const heavyWin=plan.slice(Math.max(0,i-3),i+1).filter(x=>x.heavy).length;if(g.heavy&&heavyWin>1)console.log(`  ~ ${label}: zwei deftige Gerichte in vier (${g.id})`);
   if(g.fam&&plan.slice(Math.max(0,i-3),i).some(x=>x.fam===g.fam))console.log(`  ~ ${label}: Familie „${g.fam}“ zweimal in vier Gerichten (${g.id})`);
   prev=g});
  if(c.takt===0&&c.off<=1){console.log(`\n${label}:`);plan.forEach((g,i)=>console.log(`  ${i+1}. ${g.date} ${g.id.padEnd(22)} ${g.days}T ${g.type==='weekend'?'WE':'  '} ${String(Math.round(g.score)).padStart(4)}  fehlt: ${g.need.join(', ')||'–'}`))}
  await ctx.close()}
 // Knöpfe mit simuliertem Speicher
 {const ctx=await b.newContext();const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.addInitScript(()=>{const store={},subs=[];const snap=()=>({docs:Object.entries(store).map(([id,d])=>({id,data:()=>d})),metadata:{fromCache:false}});
   const fire=()=>setTimeout(()=>subs.forEach(f=>f(snap())),5);
   const db={collection:()=>({doc:id=>({set:async d=>{store[id]=d;fire()}}),onSnapshot:f=>{subs.push(f);fire();return()=>{}}}),doc:path=>({delete:async()=>{delete store[path.split('/')[1]];fire()}})};
   window.claude={use:async n=>n==='db'?db:null}});
  await p.goto(FILE);await p.waitForTimeout(150);
  const first=await p.evaluate(()=>window.__PLAN[0].id);const btn=p.locator(`button[data-k="cooked:${first}:0"]`).first();
  await btn.click();await btn.click();await p.waitForTimeout(150);
  const after=await p.evaluate(()=>window.__PLAN.map(g=>g.id));
  if(after.includes(first))fail(`Knopf: ${first} nach „gekocht“ noch im Plan`);
  await go(p,'mehr');const undo=p.locator('.undo').first();await undo.click();await p.waitForTimeout(400);
  {const back=await p.evaluate(()=>window.__PLAN.map(g=>g.id));if(!back.includes(first))fail('Knopf: Rückgängig hat nicht gewirkt')}
  // Anderes Gericht (skip) und Als Nächstes (pin)
  await go(p,'plan');const p0=await p.evaluate(()=>window.__PLAN[0].id);const sb=p.locator(`button[data-k="skip:${p0}:0"]`).first();await sb.click();await sb.click();await p.waitForTimeout(150);
  const afterSkip=await p.evaluate(()=>window.__PLAN.map(g=>g.id));if(afterSkip.includes(p0))fail(`Skip: ${p0} noch im Plan`);
  const want=await p.evaluate(()=>{const ids=window.__PLAN.map(g=>g.id);return [...document.querySelectorAll('#lib button[data-k^="pin:"]')].map(b=>b.dataset.k.split(':')[1]).find(id=>!ids.includes(id))});
  await go(p,'rezepte');if(want){await p.locator('#lib details').filter({has:p.locator(`button[data-k="pin:${want}:0"]`)}).locator('summary').click();
   const pb=p.locator(`#lib button[data-k="pin:${want}:0"]`);await pb.click();await pb.click();await p.waitForTimeout(150);
   const first2=await p.evaluate(()=>window.__PLAN[0].id);if(first2!==want)fail(`Pin: ${want} nicht als Nächstes (sondern ${first2})`)}else fail('Pin: kein Knopf gefunden');
  await p.fill('#libq','linsen');const lc=await p.locator('#lib details').count();if(!lc)fail('Suche „linsen“ findet nichts');
  if(errs.length)fail('Knopf-Test Skriptfehler: '+errs.join(' | '));await ctx.close()}
 // Ohne Claude (kein Abo): alles muss auf dem Gerät funktionieren und gespeichert bleiben
 {const ctx=await b.newContext();const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.goto(FILE);await p.waitForTimeout(100);
  if(!(await p.locator('.ck').count()))fail('Ohne Claude: keine Knöpfe');
  const first=await p.evaluate(()=>window.__PLAN[0].id);const bt=p.locator(`button[data-k="cooked:${first}:0"]`).first();await bt.click();await bt.click();
  await p.reload();await p.waitForTimeout(100);
  if((await p.evaluate(()=>window.__PLAN.map(g=>g.id))).includes(first))fail('Ohne Claude: „gekocht“ nach Neuladen verloren');
  // Formular
  await go(p,'einkauf');await p.fill('#f_n','Paprika');await p.dispatchEvent('#f_n','change');
  const o=await p.inputValue('#f_o'),d=await p.inputValue('#f_d');if(o!=='Obst & Gemüse'||d!=='7')fail(`Formular-Vorschlag falsch: ${o} / ${d}`);
  await p.click('#addform button[type=submit]');await p.waitForTimeout(80);
  if(!(await p.evaluate(()=>window.__STOCK.some(s=>s.startsWith('add-')))))fail('Formular: Artikel nicht im Bestand');
  // Schnelleingabe
  await p.fill('#bulk','Kokosmilch\nPassierte Tomaten 2\nFantasiezeug');await p.click('#bulkbtn');await p.waitForTimeout(80);
  const st=await p.evaluate(()=>window.__STOCK);if(!st.some(s=>/^add-add-passata.*:2$/.test(s)))fail('Schnelleingabe: 2× passierte Tomaten fehlen: '+st.filter(s=>s.startsWith('add-')).join(' '));
  // Einkaufsliste abhaken -> Bestand
  await p.click('[data-shopd="0"]');await p.waitForTimeout(80);   // ganzer Plan, damit sicher etwas auf der Liste steht
  const cb=p.locator('#shopreq input[type=checkbox]').first();const nm=await p.locator('#shopreq label .w>span').first().textContent();await cb.check();await p.click('#bought');await p.waitForTimeout(80);
  if((await p.$$eval('#shopreq label .w>span',a=>a.map(x=>x.textContent))).includes(nm))fail(`Abhaken: „${nm}“ steht noch auf der Liste`);
  // Sicherung & Wiederherstellen auf frischem Gerät
  await go(p,'mehr');await p.click('#bk_copy');await p.waitForTimeout(80);let backup=await p.inputValue('#bk_in');
  if(!backup)backup=await p.evaluate(()=>JSON.stringify({vorrat:1,events:JSON.parse(localStorage.getItem('vorrat-events'))}));
  const n0=JSON.parse(backup).events.length;
  const ctx2=await b.newContext();const p2=await ctx2.newPage();await p2.goto(FILE+'#mehr');await p2.waitForTimeout(60);await p2.fill('#bk_in',backup);await p2.click('#bk_load');await p2.waitForTimeout(80);
  const n1=await p2.evaluate(()=>JSON.parse(localStorage.getItem('vorrat-events')||'[]').length);if(n1!==n0)fail(`Wiederherstellen: ${n1} statt ${n0} Einträge`);
  if(errs.length)fail('Ohne-Claude-Test Skriptfehler: '+errs.join(' | '));await ctx.close();await ctx2.close()}
 // Offline eingetragen, später gemeinsamer Speicher verfügbar -> wird nachgereicht
 {const ctx=await b.newContext();const p=await ctx.newPage();
  await p.addInitScript(()=>{localStorage.setItem('vorrat-events',JSON.stringify([{id:'gone-bananen-1',type:'gone',ref:'bananen',date:'2026-12-07',at:1}]));
   const store={},subs=[];window.__store=store;const snap=()=>({docs:Object.entries(store).map(([id,d])=>({id,data:()=>d})),metadata:{fromCache:false}});
   const fire=()=>setTimeout(()=>subs.forEach(f=>f(snap())),5);
   window.claude={use:async n=>n==='db'?{collection:()=>({doc:id=>({set:async d=>{store[id]=d;fire()}}),onSnapshot:f=>{subs.push(f);fire();return()=>{}}}),doc:()=>({delete:async()=>{}})}:null}});
  await p.goto(FILE);await p.waitForTimeout(200);
  if(!(await p.evaluate(()=>'gone-bananen-1' in window.__store)))fail('Offline-Eintrag wurde nicht nachgereicht');await ctx.close()}
 // Seiten, Zuklappen, eigene Einkaufsliste
{const ctx=await b.newContext({viewport:{width:390,height:844}});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.goto(FILE);await p.waitForTimeout(100);
  for(const v of ['einkauf','bestand','rezepte','mehr','plan']){await p.locator(`.tab[data-v="${v}"]`).click();await p.waitForTimeout(60);
   const vis=await p.evaluate(v=>!document.getElementById('v-'+v).hidden&&['plan','einkauf','bestand','rezepte','mehr'].filter(x=>!document.getElementById('v-'+x).hidden).length===1,v);if(!vis)fail(`Navigation: Seite ${v} nicht allein sichtbar`)}
  const d0=p.locator('.dish:not(.isdone) details.more').first();if(await d0.evaluate(d=>d.open))fail('Gericht sollte anfangs zugeklappt sein');
  await d0.locator('summary').click();const bt=p.locator('.dish:not(.isdone) button.ck').nth(2);await bt.click();await p.waitForTimeout(80);   // Neuzeichnen auslösen (Sicherheitsabfrage)
  if(!(await p.locator('.dish:not(.isdone) details.more').first().evaluate(d=>d.open)))fail('Aufgeklapptes Gericht klappt beim Neuzeichnen wieder zu');
  await go(p,'rezepte');const rc=p.locator('#lib details').filter({has:p.locator('button[data-shop^="r:"]')}).first();await rc.locator('summary').click();
  const nm=await rc.locator('.rt').textContent();await rc.locator('button[data-shop^="r:"]').click();await p.waitForTimeout(80);
  await go(p,'einkauf');const man=await p.$$eval('#shopman label .w>span',a=>a.map(x=>x.textContent));if(!man.length)fail(`„Fehlendes auf die Liste“ (${nm}) hat nichts hinzugefügt`);
  const badge=await p.textContent('#tb-einkauf');if(!badge)fail('Zähler an „Einkauf“ fehlt');
  await p.locator('#shopman input[type=checkbox]').first().check();await p.click('#bought');await p.waitForTimeout(80);
  const man2=await p.$$eval('#shopman label .w>span',a=>a.map(x=>x.textContent));if(man2.length!==man.length-1)fail('Abgehakter eigener Eintrag nicht übernommen');
  await p.locator('#shopman .mdel').first().click().catch(()=>{});await p.waitForTimeout(80);
  const man3=await p.$$eval('#shopman label .w>span',a=>a.length);if(man2.length&&man3!==man2.length-1)fail('× entfernt keinen Eintrag');
  await go(p,'bestand');const ub=p.locator('.use1').first();
  if(!(await ub.count()))fail('−1-Taste fehlt bei Vorräten mit Stückzahl');else{const id=await ub.getAttribute('data-use');const c0=await p.evaluate(id=>(window.__STOCK.find(s=>s.startsWith(id+':'))||'').split(':')[1],id);
   await ub.click();await p.waitForTimeout(80);const c1=await p.evaluate(id=>(window.__STOCK.find(s=>s.startsWith(id+':'))||id+':0').split(':')[1],id);if(+c1!==+c0-1)fail(`−1: ${id} ${c0} -> ${c1}`)}
  {const n0=await p.evaluate(()=>window.__STOCK.length);await p.fill('#qn','Paprika 2');await p.press('#qn','Enter');await p.waitForTimeout(120);
   const n1=await p.evaluate(()=>window.__STOCK.length);if(n1!==n0+1||!(await p.evaluate(()=>window.__STOCK.some(s=>/^add-.*paprika.*:2$/.test(s)))))fail(`Schnell hinzufügen: „Paprika 2“ soll 1 Eintrag mit 2 Stück sein (${n0} -> ${n1})`);
   const lb=p.locator('#stock button.ck[data-k^="gone:add-"]').first();await lb.click();await lb.click();await p.waitForTimeout(120);
   const n2=await p.evaluate(()=>window.__STOCK.length);if(n2!==n1-1)fail(`leer im Bestand: ${n1} -> ${n2}`)}
  await p.fill('#stockq','passier');await p.waitForTimeout(50);const vis=await p.$$eval('#stock li',a=>a.filter(l=>!l.hidden).map(l=>l.firstElementChild.textContent));
  if(!vis.length||vis.some(t=>!/passier/i.test(t)))fail('Bestandssuche filtert falsch: '+vis.join(', '));await p.fill('#stockq','');
  const bon=await p.evaluate(()=>window.__parseReceipt('EDEKA Musterstr. 5\n12345 Stadt\nG&G SCHWAR. BOHNEN 0,99 A\nEROKKOLI 1,49 A\nPASS. TOMATEN 0,65 A\nHERZ VEG.LYON 0,95 € x 2 1,90 A\nXQZT RTW 1,00 A\nSUMME 5,00\nGURKE 1,00'));
  const bs=bon.map(o=>(o.k||'?')+':'+o.c).join(',');if(bs!=='schwarze_bohnen:1,brokkoli:1,passata:1,lyoner:2,?:1')fail('Kassenzettel-Parser: '+bs);
  const w=await p.evaluate(()=>document.documentElement.scrollWidth);if(w>392)fail('Navigation macht Seite zu breit');
  if(errs.length)fail('Seiten-Test Skriptfehler: '+errs.join(' | '));await ctx.close()}
 // Bewertung, Laden-Reihenfolge, eigene Liste, Teilen, Kalender
 {const ctx=await b.newContext({viewport:{width:390,height:844},acceptDownloads:true,permissions:['clipboard-read','clipboard-write']});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.goto(FILE);await p.waitForTimeout(100);
  const pl0=await p.evaluate(()=>window.__PLAN.map(x=>x.id));const first=pl0[0];
  await p.locator('.dish:not(.isdone) details.more summary').first().click();await p.locator(`[data-rate="${first}:-1"]`).first().click();await p.waitForTimeout(120);
  const pl1=await p.evaluate(()=>window.__PLAN.map(x=>x.id));if(pl1.includes(first))fail('👎: Gericht bleibt im Plan: '+first);
  await go(p,'rezepte');await p.check('#libfav');await p.waitForTimeout(80);if(await p.locator('#lib details').count())fail('Filter Lieblinge zeigt Rezepte ohne ♥');await p.uncheck('#libfav');
  const fav=pl1[3];await p.locator('#lib details').filter({has:p.locator(`[data-rate="${fav}:1"]`)}).locator('summary').click();await p.locator(`#lib [data-rate="${fav}:1"]`).click();await p.waitForTimeout(100);
  await p.check('#libfav');await p.waitForTimeout(80);const nf=await p.locator('#lib details').count();if(nf!==1)fail('Filter Lieblinge: '+nf+' statt 1');await p.uncheck('#libfav');
  const pl2=await p.evaluate(()=>window.__PLAN.map(x=>x.id));if(pl2.indexOf(fav)>pl1.indexOf(fav))fail('♥ rückt Gericht nicht nach vorn/bleibt nicht');
  await go(p,'plan');if(!(await p.locator('.badge.fav').count()))fail('♥-Abzeichen im Plan fehlt');
  await go(p,'einkauf');const h0=await p.$$eval('#shopreq h4',a=>a.map(x=>x.textContent));
  await p.locator('#orderbox summary').click();const last=await p.$$eval('#arealist li span:first-child',a=>a.map(x=>x.textContent));
  const tgt=h0[h0.length-1];for(let i=last.indexOf(tgt);i>0;i--){await p.locator(`.amv[data-i="${i}"][data-d="-1"]`).click();await p.waitForTimeout(30)}
  const h1=await p.$$eval('#shopreq h4',a=>a.map(x=>x.textContent));if(h1[0]!==tgt)fail(`Laden-Reihenfolge: ${tgt} nicht oben (${h1.join(',')})`);
  await p.fill('#shn','Milch');await p.press('#shn','Enter');await p.waitForTimeout(80);await p.fill('#shn','Milch');await p.press('#shn','Enter');await p.waitForTimeout(80);
  const mm=await p.$$eval('#shopman label .w>span',a=>a.map(x=>x.textContent));if(mm.filter(x=>/milch|drink/i.test(x)).length!==1)fail('Eigene Liste/Duplikat: '+mm.join(','));
  if(!/schon/.test(await p.textContent('#shmsg')))fail('Duplikat-Hinweis fehlt');
  await p.click('#copy');await p.waitForTimeout(80);const clip=await p.evaluate(()=>navigator.clipboard.readText());if(!/☐/.test(clip)||!clip.includes(mm[0]))fail('Liste teilen/kopieren: '+clip.slice(0,80));
  await go(p,'plan');const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#icsbtn')]);const ics=require('fs').readFileSync(await dl.path(),'utf8');
  const nev=(ics.match(/BEGIN:VEVENT/g)||[]).length;if(nev!==pl2.length)fail(`Kalender: ${nev} Termine statt ${pl2.length}`);
  if(!/^BEGIN:VCALENDAR\r\n/.test(ics)||!/END:VCALENDAR\r\n$/.test(ics)||/\uFFFD/.test(ics)||ics.split('\r\n').some(l=>Array.from(l).length>61))fail('Kalender-Datei fehlerhaft');
  if(errs.length)fail('Bewertung/Liste/Kalender Skriptfehler: '+errs.join(' | '));await ctx.close()}
 // Kassenzettel-Scan, kompletter Ablauf mit nachgebildeter Texterkennung (ohne Internet)
 {const ctx=await b.newContext();const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.addInitScript(()=>{window.Tesseract={createWorker:async()=>({recognize:async c=>{if(!(c instanceof HTMLCanvasElement)||!c.width)throw new Error('kein Bild');return{data:{text:'EDEKA\nG&G SCHWAR. BOHNEN 0,99 A\nBROKKOLI 1,49 A\nXQZT RTW 1,00 A\nSUMME 3,48'}}},terminate:async()=>{}})}});
  await p.goto(FILE+'#einkauf');
  const png=Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAEAAAABACAIAAAAlC+aJAAAAQklEQVR42u3OMQEAAAQAMPo31xAs2bDLbFQ9wBQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBATubOq9QAHtUbQtAAAAAElFTkSuQmCC','base64');
  await p.setInputFiles('#scanfile',{name:'bon.png',mimeType:'image/png',buffer:png});
  await p.waitForFunction(()=>/✓|Leider|fehlgeschlagen/.test(document.getElementById('scanmsg').textContent),null,{timeout:10000}).catch(()=>{});
  const msg=await p.textContent('#scanmsg'),val=await p.inputValue('#bulk');
  if(!/✓ 3 Artikel/.test(msg)||!/Schwarze Bohnen/.test(val)||!/\(\?\)/.test(val))fail('Scan-Ablauf: '+msg+' | '+val.replace(/\n/g,' / '));
  await p.setInputFiles('#scanfile',{name:'bon.png',mimeType:'image/png',buffer:png});await p.waitForTimeout(800);
  if(!/schon gescannt/.test(await p.textContent('#scanmsg')))fail('Doppelter Bon wird nicht erkannt');
  if(errs.length)fail('Scan Skriptfehler: '+errs.join(' | '));await ctx.close()}
 // Alte Häkchen von Artikeln, die nicht mehr auf der Liste stehen, dürfen nichts eintragen
 {const ctx=await b.newContext();const p=await ctx.newPage();await p.addInitScript(()=>localStorage.setItem('vorrat-ticks',JSON.stringify({'r:Geisterartikel':true})));
  await p.goto(FILE+'#einkauf');await p.click('#bought');await p.waitForTimeout(80);
  if(await p.evaluate(()=>window.__STOCK.some(s=>/geister/i.test(s))))fail('Veraltetes Häkchen wurde als gekauft eingetragen');await ctx.close()}
 // Handy: Bestandszeilen dürfen sich nicht überlappen
 {const ctx=await b.newContext({viewport:{width:375,height:800}});const p=await ctx.newPage();await p.goto(FILE+'#bestand');await p.waitForTimeout(80);
  const ov=await p.evaluate(()=>{const out=[];document.querySelectorAll('#stock li').forEach(li=>{const[a,c]=li.children;if(!c)return;const rc=c.getBoundingClientRect();
   a.querySelectorAll('em').forEach(e=>{const r=e.getBoundingClientRect();if(r.right>rc.left+1&&r.top<rc.bottom&&r.bottom>rc.top)out.push(a.textContent)});if(a.scrollWidth>a.clientWidth+1)out.push('zu breit: '+a.textContent)});return out});
  if(ov.length)fail('Bestand überlappt: '+ov.join(' | '));await ctx.close()}
 // Langzeit: 8 Wochen kochen + Fehlendes einkaufen -> Wiederholung frühestens nach 3 Wochen (zum Retten ausnahmsweise 2), Fisch ca. alle 3 Wochen, nicht seltener als alle 5, keine Fehler
 {const ctx=await b.newContext();const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.clock.install({time:new Date('2026-12-08T09:00:00')});await p.goto(FILE);const cooked=[];
  const td=()=>p.evaluate(()=>{const t=new Date();return t.getFullYear()+'-'+String(t.getMonth()+1).padStart(2,'0')+'-'+String(t.getDate()).padStart(2,'0')});
  for(let d=0;d<56;d++){const nx=await p.evaluate(()=>window.__PLAN[0]);const t=await td();
   if(nx&&nx.date<=t){if(nx.need.length)await p.evaluate(n=>{document.getElementById('bulk').value=n.join('\n');document.getElementById('bulkbtn').click()},nx.need);
    await p.evaluate(([id,t])=>{const ev=JSON.parse(localStorage.getItem('vorrat-events')||'[]');ev.push({id:'cooked-'+id+'-'+Date.now(),type:'cooked',ref:id,date:t,at:Date.now()});localStorage.setItem('vorrat-events',JSON.stringify(ev))},[nx.id,t]);
    await p.reload();cooked.push({id:nx.id,date:t,fish:nx.fish})}
   await p.clock.runFor(864e5);await p.evaluate(()=>window.dispatchEvent(new Event('focus')))}
  const dd=(a,b)=>Math.round((new Date(b)-new Date(a))/864e5);
  {let early=0;cooked.forEach((c,i)=>{const prev=cooked.slice(0,i).filter(x=>x.id===c.id).pop();if(!prev)return;const g=dd(prev.date,c.date);if(g<14)fail(`Langzeit: ${c.id} nach ${g} Tagen wieder`);else if(g<21)early++});   // 14–20 Tage nur als Rettung (sonst verdirbt etwas), höchstens einmal
   if(early>1)fail('Langzeit: '+early+'× Wiederholung unter 3 Wochen')}
  const f=cooked.filter(c=>c.fish).map(c=>c.date);for(let i=1;i<f.length;i++)if(dd(f[i-1],f[i])>35)fail(`Langzeit: ${dd(f[i-1],f[i])} Tage ohne Fisch`);
  if(cooked.length<20)fail('Langzeit: nur '+cooked.length+' Gerichte in 8 Wochen');
  if(errs.length)fail('Langzeit Skriptfehler: '+errs.join(' | '));await ctx.close()}
 // Wochenleiste: Reste nur, solange das Gericht reicht (alle 3 Tage kochen, Gericht reicht 2 Tage -> 3. Tag frei)
 {const ctx=await b.newContext();const p=await ctx.newPage();await p.clock.install({time:new Date('2026-12-08T10:00:00')});
  await p.addInitScript(()=>{localStorage.setItem('vorrat-takt','3');localStorage.setItem('vorrat-events',JSON.stringify([{id:'c1',type:'cooked',ref:'tofu_ofenreis',date:'2026-12-08',at:1}]))});
  await p.goto(FILE);const w=await p.$$eval('.wd small',a=>a.map(x=>x.textContent).join('|'));
  if(!w.startsWith('✓|Reste|frei|🍳'))fail('Wochenleiste Reste/frei: '+w);
  await p.clock.runFor(2*864e5);await p.evaluate(()=>window.dispatchEvent(new Event('focus')));if(!/Heute ist frei/.test(await p.textContent('#today')))fail('Hinweis „Heute ist frei“ fehlt');await ctx.close()}
 // Einkauf für 3 Tage / 1 Woche / 2 Wochen / alles: nur Gerichte im Zeitraum, passt sich dem Kochrhythmus an
 for(const takt of ['0','1','3']){const ctx=await b.newContext();const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.clock.install({time:new Date('2026-12-09T10:00:00')});await p.addInitScript(t=>localStorage.setItem('vorrat-takt',t),takt);await p.goto(FILE+'#einkauf');
  for(const d of ['3','7','14','0']){if(await p.locator(`[data-shopd="${d}"]`).count())await p.click(`[data-shopd="${d}"]`);else{await p.fill('#shopdays',d);await p.dispatchEvent('#shopdays','change')}await p.waitForTimeout(50);
   const plan=await p.evaluate(()=>window.__PLAN.map(x=>x.date));const lim=new Date('2026-12-09T00:00:00');lim.setDate(lim.getDate()+(+d||999));const L=lim.toISOString().slice(0,10);
   const sh=await p.evaluate(()=>window.__SHOP);const out=[...sh.now,...sh.later].filter(q=>q.date>=L);if(+d&&out.length)fail(`Einkauf ${d} Tage (Takt ${takt}): ${out.map(q=>q.n+' '+q.date).join(', ')} liegt außerhalb`);
   const nd=plan.filter(x=>x<L).length;const txt=await p.textContent('#shopsub');const named=/[Ff]ür den ganzen Plan \(/.test(txt)?plan.length:((txt.match(/[Ff]ür Nr\. ([\d, und]+) \(/)||['',''])[1].match(/\d+/g)||[]).length;if(+d&&nd&&named!==nd)fail(`Einkauf ${d} Tage (Takt ${takt}): Text nennt nicht ${nd} Gerichte: ${txt}`);
   {const exp=await p.evaluate(L=>[...new Set(window.__PLAN.filter(g=>!L||g.date<L).flatMap(g=>g.need))].sort().join('|'),+d?L:'');const act=[...new Set([...sh.now,...sh.later].map(q=>q.n))].sort().join('|');
    if(exp!==act)fail(`Einkauf ${d} Tage (Takt ${takt}): Liste ≠ „Fehlt“ der Gerichte – Liste: ${act} / Gerichte: ${exp}`)}
   const badge=+(await p.textContent('#tb-einkauf')||0),rows=await p.$$eval('#shopreq label, #shopman label',a=>a.length);if(badge!==rows)fail(`Einkauf-Zähler ${badge} ≠ ${rows} Zeilen (${d} Tage, Takt ${takt})`)}
  if(errs.length)fail('Einkaufsfilter Skriptfehler: '+errs.join(' | '));await ctx.close()}
 // Flexibel: früher/später verschiebt den Tag, das Gericht bleibt; nach dem Kochen wieder normal; Dringend-Hinweis mit Frist
 {const ctx=await b.newContext();const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.clock.install({time:new Date('2026-12-08T10:00:00')});
  await p.addInitScript(()=>{if(!sessionStorage.getItem('i')){sessionStorage.setItem('i','1');localStorage.setItem('vorrat-events',JSON.stringify([{id:'c1',type:'cooked',ref:'tofu_ofenreis',date:'2026-12-08',at:1}]))}});
  await p.goto(FILE);const p0=await p.evaluate(()=>window.__PLAN[0]);if(!(await p.locator('.urgl').count()))fail('Hinweis „Muss weg“ fehlt');
  await p.click('.shiftb:has-text("früher")');await p.waitForTimeout(60);let q=await p.evaluate(()=>window.__PLAN[0]);
  if(q.id!==p0.id||q.date>=p0.date)fail(`Früher: ${p0.id} ${p0.date} -> ${q.id} ${q.date}`);
  await p.click('.shiftb[data-to=""]');await p.click('.shiftb:has-text("später")');await p.waitForTimeout(60);q=await p.evaluate(()=>window.__PLAN[0]);
  if(q.id!==p0.id||q.date<=p0.date)fail(`Später: ${p0.id} ${p0.date} -> ${q.id} ${q.date}`);

  if(errs.length)fail('Verschieben Skriptfehler: '+errs.join(' | '));await ctx.close()}
 // Automatik: Obst & Gemüse verschwindet am Tag nach Ablauf (Gurke: bis 09.12. -> weg am 10.12.), Käse erst 3 Tage danach, Basics bleiben
 {const ctx=await b.newContext();const p=await ctx.newPage();await p.clock.install({time:new Date('2026-12-09T10:00:00')});await p.goto(FILE);
  const has=()=>p.evaluate(()=>[window.__STOCK.some(s=>s.split(':')[0]==='gurke'),window.__STOCK.some(s=>s.split(':')[0]==='zwiebeln'),window.__STOCK.some(s=>s.split(':')[0]==='hirtenkaese')]);
  let [g,z,h]=await has();if(!g)fail('Austragen: Gurke schon am letzten Tag weg');
  await p.clock.runFor(864e5);await p.evaluate(()=>window.dispatchEvent(new Event('focus')));[g,z,h]=await has();
  if(g)fail('Austragen: Gurke am Tag nach Ablauf noch im Bestand');if(!h)fail('Austragen: Hirtenkäse (Kühlschrank) schon am Tag nach Ablauf weg – soll 3 Tage bleiben');if(!z)fail('Austragen: Basis (Zwiebeln) wurde entfernt');
  if(!/Gurke/.test(await p.textContent('#gone')))fail('Austragen: Gurke fehlt unter „Automatisch ausgetragen“');await ctx.close()}
 // Automatik: Frisches erst ca. 3 Tage vor dem Kochtag auf die Liste, alles andere sofort (an mehreren Tagen geprüft)
 for(const day of ['2026-12-09','2026-12-12','2026-12-16']){const ctx=await b.newContext();const p=await ctx.newPage();await p.clock.install({time:new Date(day+'T10:00:00')});await p.goto(FILE);
  const sh=await p.evaluate(()=>window.__SHOP);const lim=new Date(day+'T00:00:00');lim.setDate(lim.getDate()+3);const L=lim.toISOString().slice(0,10);
  const early=sh.now.filter(q=>q.fresh&&q.date>L&&!sh.now.some(o=>o.n===q.n&&o.date<=L));const late=sh.later.filter(q=>!q.fresh||q.date<=L);
  if(early.length)fail(`Frisch-Regel ${day}: zu früh auf der Liste: ${early.map(q=>q.n+' '+q.date).join(', ')}`);
  if(late.length)fail(`Frisch-Regel ${day}: gehört schon auf die Liste: ${late.map(q=>q.n+' '+q.date).join(', ')}`);
  if(!sh.now.length&&!sh.later.length)console.log('  ~ Frisch-Regel '+day+': Liste leer');await ctx.close()}
 // Automatik: Läuft etwas ab, das in keinem Gericht vorkommt -> Beilagen-Tipp beim Gericht davor, „mitverbraucht“ trägt aus
 {const ctx=await b.newContext();const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.clock.install({time:new Date('2026-12-09T10:00:00')});await p.goto(FILE);
  const w=await p.evaluate(()=>window.__WASTE);const sides=await p.$$eval('.side',a=>a.map(x=>x.textContent));
  const td=await p.textContent('#today')+' '+await p.textContent('#waste');for(const n of w)if(!sides.some(s=>s.includes(n))&&!td.includes(n))fail('Beilagen-/Einfrier-Tipp fehlt für '+n);
  const bt=p.locator('#next .sideok').first();if(await bt.count()){const id=await bt.getAttribute('data-gone');await bt.click();await p.waitForTimeout(60);
   if(await p.evaluate(id=>window.__STOCK.some(s=>s.split(':')[0]===id),id))fail('„mitverbraucht“ hat nicht ausgetragen')}
  if(errs.length)fail('Beilagen-Tipp Skriptfehler: '+errs.join(' | '));await ctx.close()}
 // App und build.py --apply rechnen gleich (alle Ereignisarten)
 {const fs=require('fs'),os=require('os'),cp=require('child_process');const dir=fs.mkdtempSync(path.join(os.tmpdir(),'vorrat-'));
  for(const f of ['build.py','data.json','template.html','recipes.py'])if(fs.existsSync(path.join(__dirname,f)))fs.copyFileSync(path.join(__dirname,f),path.join(dir,f));
  const ev=[{id:'a1',type:'cooked',ref:'tofu_ofenreis',date:'2026-12-09',at:1},{id:'a2',type:'rate',ref:'gyros_pita',val:1,date:'2026-12-09',at:2},{id:'a3',type:'rate',ref:'moussaka',val:-1,date:'2026-12-09',at:3},
   {id:'a4',type:'use',ref:'eier',date:'2026-12-09',at:4},{id:'a5',type:'add',ref:'paprika',date:'2026-12-09',at:5,item:{n:'Paprika',k:'paprika',o:'Obst & Gemüse',q:'1',d:7}},
   {id:'a6',type:'gone',ref:'bananen',date:'2026-12-09',at:6},{id:'a7',type:'pin',ref:'moussaka',date:'2026-12-09',at:7},{id:'a8',type:'skip',ref:'kuerbissuppe',date:'2026-12-09',at:8},{id:'a9',type:'edit',ref:'orangen',until:'2026-12-20',mhd:false,q:'2 Stück',o:'Obst & Gemüse',date:'2026-12-09',at:9},{id:'a10',type:'freeze',ref:'veggiehack',date:'2026-12-09',at:10},
   {id:'a11',type:'cooked',ref:'schupfnudel_auflauf',date:'2026-12-09',at:11},{id:'a12',type:'adj',ref:'a11',k:'apfel',use:2,date:'2026-12-09',at:12},{id:'a13',type:'adj',ref:'a11',k:'sauerkraut',left:1,date:'2026-12-09',at:13},
   {id:'a14',type:'adj',ref:'a11',k:'wiener',left:0.5,date:'2026-12-09',at:14},{id:'a15',type:'edit',ref:'haferdrink_1212',split:true,until:'2026-12-14',mhd:false,q:'½ Packung (offen)',o:'Kühlschrank',open:true,part:0.5,date:'2026-12-09',at:15}];
  fs.writeFileSync(path.join(dir,'ev.json'),JSON.stringify(ev));
  try{cp.execFileSync('python3',['build.py','--apply','ev.json'],{cwd:dir,stdio:'pipe'});
   const ctx=await b.newContext();const p=await ctx.newPage();await p.clock.install({time:new Date('2026-12-09T12:00:00')});
   await p.addInitScript(e=>{if(location.href.includes('vorrat-'))return;localStorage.setItem('vorrat-events',JSON.stringify(e))},ev);
   await p.goto(FILE);const js=await p.evaluate(()=>[window.__STOCK.slice().sort(),window.__PLAN.map(x=>x.id)]);
   await p.evaluate(()=>localStorage.clear());await p.goto('file://'+path.join(dir,'index.html').replace(/\\/g,'/'));const py=await p.evaluate(()=>[window.__STOCK.slice().sort(),window.__PLAN.map(x=>x.id)]);
   const norm=a=>a.map(s=>s.replace(/^add-a5/,'ADD').replace(/^add-add-paprika[^:]*/,'ADD'));
   if(JSON.stringify(norm(js[0]))!==JSON.stringify(norm(py[0])))fail('App und build.py --apply: Bestand unterschiedlich');
   if(JSON.stringify(js[1])!==JSON.stringify(py[1]))fail('App und build.py --apply: Plan unterschiedlich '+js[1].join(',')+' / '+py[1].join(','));await ctx.close()}
  catch(e){fail('build.py --apply fehlgeschlagen: '+String(e.stderr||e.message).slice(0,200))}}
 // Karte „Heute ohne Einkaufen kochbar“: alle Zutaten da (oder höchstens eine fehlt und das ist gesagt); „gekocht“ wirkt
 {const ctx=await b.newContext();const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.clock.install({time:new Date('2026-12-10T17:00:00')});
  await p.addInitScript(()=>localStorage.setItem('vorrat-events',JSON.stringify([{id:'c',type:'cooked',ref:'tofu_ofenreis',date:'2026-12-09',at:1}])));await p.goto(FILE);
  const xrec=await p.evaluate(()=>[...document.querySelectorAll('#today .xrec')].map(d=>d.dataset.open.slice(2)));
  if(await p.evaluate(()=>document.getElementById('ready').hidden)){if(!xrec.length)fail('Karte „ohne Einkaufen“ fehlt, obwohl das nächste Gericht Einkauf braucht')}
  else{if(xrec.includes(await p.evaluate(()=>document.querySelector('#ready button.ck[data-k^="cooked:"]').dataset.k.split(':')[1])))fail('Dasselbe Rezept oben als Zwischendurch und als „ohne Einkaufen“');const lbl=await p.textContent('#ready small');const id=await p.evaluate(()=>document.querySelector('#ready button.ck[data-k^="cooked:"]').dataset.k.split(':')[1]);
   const miss=await p.evaluate(id=>{const r=JSON.parse(document.getElementById('db').textContent).recipes.find(x=>x.id===id);return r.ing.length},id);
   if(/fehlt nur/.test(lbl)===false&&!/ohne Einkaufen|alles da/i.test(lbl))fail('Karte „ohne Einkaufen“: unklare Überschrift '+lbl);
   const bt=p.locator('#ready button.ck[data-k^="cooked:"]');await bt.click();await bt.click();await p.waitForTimeout(100);
   if(!(await p.evaluate(id=>JSON.parse(localStorage.getItem('vorrat-events')).some(e=>e.type==='cooked'&&e.ref===id),id)))fail('Karte „ohne Einkaufen“: „gekocht“ wirkt nicht')}
  if(errs.length)fail('Karte „ohne Einkaufen“ Skriptfehler: '+errs.join(' | '));await ctx.close()}
 // Namenserkennung: Alltagswörter, Mehrzahl, lange Namen, reine Zahlen
 {const ctx=await b.newContext();const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.goto(FILE);
  const want={'Äpfel':'apfel','Möhren':'karotten','Pilze':'champignons','Schafskäse':'feta','Nudeln':'vollkornnudeln','Broccoli':'brokkoli','Joghurt':'naturjoghurt','Skyr':'naturjoghurt','Veggie-Hack':'sojahack','Sahne':'kochcreme','Erbsen':'tk_erbsen','Milch':'hafer_drink','Pangasius':'pangasius_tk'};
  for(const [n,k] of Object.entries(want)){const g=await p.evaluate(n=>{const g=guess(n);return g&&g.k},n);if(g!==k)fail(`Erkennung: „${n}“ -> ${g} statt ${k}`)}
  if(await p.evaluate(()=>guess('123')!==null))fail('Erkennung: reine Zahl wird als Artikel genommen');
  const long='X'.repeat(120);await p.evaluate(()=>location.hash='einkauf');const n0=await p.evaluate(()=>window.__STOCK.length);
  await p.fill('#bulk',long+'\n123\nÄpfel 2');await p.click('#bulkbtn');await p.waitForTimeout(100);const n1=await p.evaluate(()=>window.__STOCK.length);
  if(n1!==n0+2||!(await p.evaluate(()=>window.__STOCK.some(s=>/^add-.*apfel.*:2$/.test(s)))))fail(`Sammel-Eintrag: ${n1-n0} statt 2 Einträge (langer Name + 2 Äpfel als ein Eintrag mit 2 Stück)`);
  if(errs.length)fail('Erkennung Skriptfehler: '+errs.join(' | '));await ctx.close()}
 // Bestand bearbeiten: Haltbarkeit/MHD/Menge/Anzahl; Schätzung für Unbekanntes; Mengen-Summen; Sofort-Karte ohne Einkauf
 {const ctx=await b.newContext({viewport:{width:375,height:812}});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.clock.install({time:new Date('2026-12-11T12:00:00')});
  await p.goto(FILE+'#bestand');await p.click('[data-edit="bananen"]');await p.click('.edq[data-add="7"]');await p.click('.editf button[type=submit]');await p.waitForTimeout(80);
  if(!(await p.evaluate(()=>[...document.querySelectorAll('#stock li')].some(l=>/Bananen/.test(l.textContent)&&/~7 T\./.test(l.textContent)))))fail('Bearbeiten: Haltbarkeit +7 Tage nicht übernommen');
  await p.click('[data-edit="eier"]');await p.fill('.editf input[name=c]','6');await p.click('.editf button[type=submit]');await p.waitForTimeout(80);
  if(!(await p.evaluate(()=>window.__STOCK.includes('eier:6'))))fail('Bearbeiten: Anzahl Eier nicht übernommen');
  const est=await p.evaluate(()=>['Erdbeeren','Vollmilch','H-Milch','Thunfisch Dose','Brötchen'].map(n=>{const g=guess(n);return g.o+':'+g.d}));
  if(est.join(',')!=='Obst & Gemüse:3,Kühlschrank:7,Vorratsschrank:null,Vorratsschrank:null,Vorratsschrank:2')fail('Schätzung: '+est.join(','));
  await p.evaluate(()=>location.hash='einkauf');await p.click('[data-shopd="0"]');await p.waitForTimeout(60);
  if(!(await p.locator('#shopreq .amt').count()))fail('Einkaufsliste: Mengen fehlen');
  await p.evaluate(()=>location.hash='plan');if(await p.evaluate(()=>document.getElementById('ready').hidden))fail('Sofort-Karte fehlt');
  else if(/fehlt nur/.test(await p.textContent('#ready small')))fail('Sofort-Karte zeigt Rezept mit Einkauf, obwohl Vorratsküche geht');
  if(errs.length)fail('Bearbeiten/Schätzung Skriptfehler: '+errs.join(' | '));await ctx.close()}
 // Einkaufen für: Tage / nächste Gerichte / eigene Auswahl – Liste, Untertitel und Plan-Hinweise passen zusammen
 {const ctx=await b.newContext();const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.clock.install({time:new Date('2026-12-12T18:00:00')});await p.goto(FILE+'#einkauf');
  await p.click('[data-shopm="n"]');await p.click('[data-shopn="1"]');await p.waitForTimeout(60);
  if(!/[Ff]ür Nr\. 1 \(/.test(await p.textContent('#shopsub')))fail('Einkauf „1 Gericht“: Untertitel passt nicht: '+await p.textContent('#shopsub'));
  await p.click('[data-shopm="s"]');await p.waitForTimeout(60);
  if(!(await p.locator('[data-pick]:checked').count()))fail('Einkauf „Auswahl“: nicht mit bisheriger Auswahl vorbelegt');
  const n=await p.locator('[data-pick]').count();const want=Math.min(3,n-1);
  for(let i=0;i<n;i++){const cb=p.locator('[data-pick]').nth(i);if(i===want)await cb.check();else if(await cb.isChecked())await cb.uncheck();await p.waitForTimeout(40)}
  if(!new RegExp('[Ff]ür Nr\\. '+(want+1)+' \\(').test(await p.textContent('#shopsub')))fail('Einkauf „Auswahl“: Untertitel passt nicht: '+await p.textContent('#shopsub'));
  await p.reload();await p.waitForTimeout(60);if(!(await p.locator(`[data-pick]:checked`).count()===1))fail('Einkauf „Auswahl“: nach Neuladen weg');
  await p.evaluate(()=>location.hash='plan');const f=await p.locator('#plan .dish:not(.isdone)').nth(want).locator('.facts').textContent();
  if(/Fehlt/.test(f)&&!/auf der Liste/.test(f))fail('Plan-Hinweis passt nicht zur Auswahl: '+f);
  for(const sel of ['[data-shopm="n"]','[data-shopm="d"]']){await p.evaluate(()=>location.hash='einkauf');await p.click(sel);await p.waitForTimeout(40)}
  if(!(await p.isVisible('#shopdays')))fail('Einkauf: zurück auf „Tage“ klappt nicht');
  if(errs.length)fail('Einkauf-Auswahl Skriptfehler: '+errs.join(' | '));await ctx.close()}
 // Kassenzettel (echter EDEKA-Bon): alles erkannt, sinnvolle Mengen, Obst/Gemüse/Frühstück am Tag nach Ablauf weg
 {const ctx=await b.newContext();const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.clock.install({time:new Date('2026-12-12T11:00:00')});await p.goto(FILE+'#einkauf');
  const bon='EDEKA Schöck\nHerrenberger Str. 38\nBIO E.HAFERDR 0,90 € x 2 1,80 B\nMILDE.SAUERKRAUT 2,69 A\nG&G SONNENMAIS 0,89 A\nHERZ.MINI LAUGEN 3,99 A\nG&G FRISCHKAESE 1,69 A\nHERZ.VEG.SALAMI 1,29 A\nHERZ.VEG.LYONER 0,95 A\nG&G VOLLKORNTOAST 0,89 A\nSPITZPAPRIKA 1,49 AW\nHERZ.ORANGEN 2,49 AW\nAEPFEL LOSE 1,55 A\n0,518 kg x 2,99 €/kg\nPosten: 12\nSUMME € 19,72';
  const r=await p.evaluate(t=>window.__parseReceipt(t),bon);
  const want='hafer_drink:2,sauerkraut:1,mais:1,minilaugen:1,frischkaese:1,salami:1,lyoner:1,toast:1,spitzpaprika:1,orangen:1,apfel:1';
  if(r.map(x=>x.k+':'+x.c).join(',')!==want||r.some(x=>x.unsure))fail('Bon: nicht alles erkannt: '+JSON.stringify(r));
  if((r.find(x=>x.k==='apfel')||{}).g!==518)fail('Bon: Gewicht der Äpfel fehlt');if((r.find(x=>x.k==='frischkaese')||{}).n!=='Frischkäse')fail('Bon: Frischkäse mit Markenname aus dem Bestand benannt');
  await p.fill('#bulk','Äpfel 518 g\nMais 2\nHaferdrink 2\nSpitzpaprika\nFrischkäse\nVollkorntoast');await p.click('#bulkbtn');await p.waitForTimeout(100);await p.evaluate(()=>location.hash='bestand');
  const row=async n=>p.evaluate(n=>{const li=[...document.querySelectorAll('#stock li')].reverse().find(l=>l.querySelector('.nmbtn')&&l.querySelector('.nmbtn').textContent.replace('✎','').trim()===n);return li?li.closest('.box').querySelector('h3').firstChild.textContent.trim()+' | '+li.lastElementChild.textContent.replace(/\s+/g,' '):null},n);
  for(const[n,re]of [['Äpfel',/^Obst & Gemüse \| 3 Stück/],['Mais',/^Vorratsschrank \| 2 Dosen/],['Haferdrink',/^Vorratsschrank \| 2 × 1 l/],['Spitzpaprika',/^Obst & Gemüse \| 1 Beutel/],['Frischkäse',/^Kühlschrank \| 1 Becher/],['Vollkorntoast',/^Vorratsschrank \| 1 Packung/]]){const t=await row(n);if(!t||!re.test(t))fail(`Bon→Bestand: ${n} = ${t}`)}
  // Tag nach Ablauf: Obst/Gemüse und Frühstück weg (ohne MHD-Puffer), Käse/Kühlregal-Ware erst nach 3 Tagen
  await p.evaluate(()=>{batch(()=>{addEvent({type:'add',ref:'banane',date:'2026-12-01',item:{n:'Testbanane',k:'bananen',o:'Obst & Gemüse',q:'Stück',c:2,d:10}});addEvent({type:'add',ref:'aufs',date:'2026-12-01',item:{n:'Test-Aufstrich',k:'streichcreme',o:'Kühlschrank',q:'1 Becher',mhd:'2026-12-11'}});addEvent({type:'add',ref:'kaese',date:'2026-12-01',item:{n:'Testkäse',k:'feta',o:'Kühlschrank',q:'1 Packung',d:10}})})});
  const names=await p.evaluate(()=>[...document.querySelectorAll('#stock .nmbtn')].map(b=>b.textContent.replace('✎','').trim()));
  if(names.includes('Testbanane'))fail('Obst/Gemüse: bleibt nach Ablauf im Bestand');if(names.includes('Test-Aufstrich'))fail('Frühstück: MHD gestern, trotzdem noch im Bestand');if(!names.includes('Testkäse'))fail('Käse: sollte 3 Tage Puffer haben');
  // Stückware: Rezept mit „2“ nimmt 2 von 6 Paprika, nicht den ganzen Beutel
  const left=await p.evaluate(()=>{const st=[{id:'pp',k:'paprika',n:'Paprika',o:'Obst & Gemüse',q:'Stück',c:6,b:'2026-12-12',d:7}];const x=window.__find(st,'paprika',new Date(2026,11,13));window.__consume(st,{k:'paprika',a:'2',all:true},x);return st.length?st[0].c:0});
  if(left!==4)fail('Stückware: nach Rezept mit 2 Paprika sind '+left+' statt 4 übrig');
  const agg=await p.evaluate(()=>{const mk=()=>[{id:'a',k:'suesskartoffel',n:'S alt',o:'Obst & Gemüse',q:'Stück',c:1,b:'2026-11-15',d:28},{id:'b',k:'suesskartoffel',n:'S neu',o:'Obst & Gemüse',q:'Stück',c:1,b:'2026-11-28',d:28}];const d=new Date(2026,11,13);
   let st=mk();const x=window.__find(st,'suesskartoffel',d,2);window.__consume(st,{a:'2',all:true},x);return [x&&x.id,st.length,!!window.__find(mk(),'suesskartoffel',d,3)].join(',')});
  if(agg!=='a,0,false')fail('Stückware über mehrere Einträge: '+agg+' (erwartet: älteste zuerst, beide verbraucht, 3 nicht vorhanden)');
  const pap=await p.evaluate(()=>{const d=new Date(2026,11,13),sp=[{id:'s',k:'spitzpaprika',n:'Spitzpaprika',o:'Obst & Gemüse',q:'Stück',c:6,b:'2026-12-12',d:7}],gp=[{id:'g',k:'paprika',n:'Paprika',o:'Obst & Gemüse',q:'Stück',c:4,b:'2026-12-12',d:7}];
   const st=sp.map(x=>({...x}));const x=window.__find(st,'paprika',d,1);window.__consume(st,{k:'paprika',a:'1',all:true},x);
   return [!!window.__find(sp,'paprika',d,1),!window.__find(sp,'paprika_gross',d,4),!!window.__find(gp,'paprika_gross',d,4),st[0].c].join(',')});
  if(pap!=='true,true,true,4')fail('Paprika-Regel (Spitzpaprika ersetzt Paprika 2:1, aber nicht zum Füllen): '+pap);
  if(errs.length)fail('Bon/Mengen Skriptfehler: '+errs.join(' | '));await ctx.close()}
 // Neu: Erkennung von Dosen/TK/Getränken, angebrochene Packung, Frühstücks-Seite, „nächstes Gericht“ und „heute ohne Einkauf“ zusammengeführt
 {const ctx=await b.newContext({viewport:{width:390,height:900}});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await ctx.addInitScript(()=>{if(!sessionStorage.getItem('i')){sessionStorage.setItem('i','1');localStorage.setItem('vorrat-events',JSON.stringify([{id:'c13',type:'cooked',ref:'mex_ofentopf',date:'2026-12-13',at:1}]))}});
  await p.clock.install({time:new Date('2026-12-15T09:00:00')});await p.goto(FILE+'#plan');
  const g=await p.evaluate(()=>['Thunfisch','Pizza','Kürbis','Orangensaft','Tomatenmark','Babyspinat'].map(n=>{const x=guess(n);return x.k+':'+x.o+':'+(x.d==null?'-':x.d)}).join(','));
  if(g!=='thunfisch:Vorratsschrank:-,pizza:Tiefkühler:-,hokkaido:Obst & Gemüse:60,orangensaft:Vorratsschrank:-,tomatenmark:Vorratsschrank:-,babyspinat:Obst & Gemüse:3')fail('Erkennung: '+g);
  const nxid=await p.evaluate(()=>window.__PLAN[0]);if(nxid.date>'2026-12-15'&&!nxid.need.length){if(!/Auch heute schon ohne Einkauf/.test(await p.textContent('#next'))||!(await p.evaluate(()=>document.getElementById('ready').hidden)))fail('Nächstes Gericht = heute ohne Einkauf: nicht zusammengeführt')}
  else console.log('  ~ Zusammenführen nicht prüfbar (nächstes Gericht '+nxid.date+', fehlt '+nxid.need.length+')');
  // Bestand: schnell hinzufügen öffnet gleich das Bearbeiten; angebrochen
  await p.evaluate(()=>location.hash='bestand');await p.fill('#qn','Thunfisch');await p.press('#qn','Enter');await p.waitForTimeout(100);
  if(!(await p.locator('.editf').count())||(await p.inputValue('.editf select[name=o]'))!=='Vorratsschrank')fail('Schnell hinzufügen: Bearbeiten öffnet nicht / falscher Ort');
  await p.locator('.editf [data-cancel]').click();await p.click('[data-edit="kaese"]');await p.locator('.edpart[data-part="0.5"]').click();
  const until=await p.inputValue('.editf input[name=until]');await p.locator('.editf button[type=submit]').click();await p.waitForTimeout(100);
  const row=await p.evaluate(()=>[...document.querySelectorAll('#stock li')].map(l=>l.innerText.replace(/\s+/g,' ')).find(t=>/Geriebener Käse/.test(t))||'');
  if(until!=='2026-12-22'||!/½ Beutel \(offen\)/.test(row)||!/offen/.test(row))fail('Angebrochen: '+until+' / '+row);
  // Frühstücks-Seite: drei Bereiche, gegessen zieht Eier ab
  await p.evaluate(()=>location.hash='fruehstueck');const nM=await p.locator('.meal').count();if(nM<10)fail('Frühstücks-Seite: nur '+nM+' Ideen');
  const e0=await p.evaluate(()=>(window.__STOCK.find(s=>s.startsWith('eier:'))||'eier:0').split(':')[1]);const eat=p.locator('.meal',{hasText:'Rührei'}).locator('.mealeat');
  if(await eat.count()){await eat.click();await p.waitForTimeout(100);const e1=await p.evaluate(()=>(window.__STOCK.find(s=>s.startsWith('eier:'))||'eier:0').split(':')[1]);if(+e1!==Math.max(0,+e0-2))fail(`Frühstück gegessen: Eier ${e0} -> ${e1}`)}
  // Teilmengen beim Essen: 3 Scheiben Lyoner tragen keine ganze Packung aus, sondern fragen nach dem Rest
  {const ly0=await p.evaluate(()=>window.__STOCK.filter(s=>s.startsWith('lyoner')).join());await p.locator('.meal',{hasText:'Brotzeit'}).locator('.mealeat').click();await p.waitForTimeout(100);
   const ly1=await p.evaluate(()=>window.__STOCK.filter(s=>s.startsWith('lyoner')).join());if(ly0!==ly1)fail('Brotzeit: Lyoner '+ly0+' -> '+ly1);
   if(!(await p.locator('#mealmsg .mpart').count()))fail('Brotzeit: keine Rückfrage, was übrig ist')}
  // eine von zwei Packungen Haferdrink angebrochen: wird abgetrennt, kommt in den Kühlschrank
  await p.evaluate(()=>location.hash='bestand');await p.click('[data-edit="haferdrink_1212"]');await p.locator('.edpart[data-t="½"]').click();await p.waitForTimeout(100);
  {const m=await p.evaluate(()=>window.__LIVE.filter(x=>/^(haferdrink_1212|open-)/.test(x.id)).map(x=>x.id.slice(0,5)+':'+(x.c==null?'-':x.c)+':'+x.o+':'+x.q).join(','));
   if(!/hafer:1:Vorratsschrank:1 l/.test(m)||!/open-:-:Kühlschrank:½ Packung \(offen\)/.test(m))fail('Haferdrink angebrochen: '+m)}
  {const g2=await p.evaluate(()=>['Rucola','Sauerrahm','Maultaschen','Apfelsaft'].map(n=>guess(n).o).join());if(g2!=='Obst & Gemüse,Kühlschrank,Kühlschrank,Vorratsschrank')fail('Erkennung 2: '+g2)}
  // Fisch ist fällig (keiner in der Liste): muss im Plan stehen und sollte Pangasius sein
  {const f=await p.evaluate(()=>window.__PLAN.filter(x=>/fisch|seelachs|lachs/.test(x.id)).map(x=>x.id));if(!f.length)fail('Fisch fällig, aber nicht im Plan');else if(f[0]==='lachs_linsen')fail('Fisch: Lachs statt Pangasius')}
  // Nach dem Kochen: Verbrauch prüfen – Sauerkraut nicht verwendet, 2 statt 1 Apfel, bestätigen
  {const c2=await b.newContext();const q=await c2.newPage();const er2=[];q.on('pageerror',e=>er2.push(e.message));await q.clock.install({time:new Date('2026-12-16T18:00:00')});await q.goto(FILE+'#plan');
   const ck=q.locator('button.ck[data-k="cooked:schupfnudel_auflauf:0"]').first();await ck.evaluate(e=>e.click());await ck.evaluate(e=>e.click());await q.waitForTimeout(100);
   if(await q.evaluate(()=>document.getElementById('cookchk').hidden))fail('Verbrauch prüfen: Kasten fehlt nach dem Kochen');
   else{const s0=await q.evaluate(()=>window.__STOCK.filter(x=>/sauerkraut|aepfel/.test(x)).join());
    await q.locator('#cookchk li',{hasText:'Sauerkraut'}).locator('.adjl[data-v="1"]').evaluate(e=>e.click());await q.waitForTimeout(50);
    await q.locator('#cookchk li',{hasText:'Äpfel'}).locator('.adjn[aria-label="eins mehr"]').evaluate(e=>e.click());await q.waitForTimeout(50);
    const s1=await q.evaluate(()=>window.__STOCK.filter(x=>/sauerkraut|aepfel/.test(x)).join());
    if(s0!=='aepfel_1212:2'||s1!=='aepfel_1212:1,sauerkraut_1212')fail('Verbrauch prüfen: '+s0+' -> '+s1);
    if(await q.evaluate(()=>JSON.parse(localStorage.getItem('vorrat-events')).filter(e=>e.type==='adj').length)!==2)fail('Verbrauch prüfen: Anpassungen doppelt gespeichert');
    await q.locator('.chkok').evaluate(e=>e.click());await q.waitForTimeout(50);if(!(await q.evaluate(()=>document.getElementById('cookchk').hidden)))fail('Verbrauch prüfen: „Stimmt so“ schließt nicht')
    if(!(await q.evaluate(()=>JSON.parse(localStorage.getItem('vorrat-events')).some(e=>e.type==='adj'&&e.k==='__ok'))))fail('Verbrauch prüfen: Bestätigung wird nicht abgeglichen (kein Eintrag)');
    await q.evaluate(()=>location.hash='mehr');await q.waitForTimeout(50);const ck=q.locator('#clicklist li',{hasText:'gekocht'}).locator('.undo');await ck.first().evaluate(e=>e.click());await q.waitForTimeout(100);
    const left=await q.evaluate(()=>JSON.parse(localStorage.getItem('vorrat-events')).filter(e=>e.type==='adj'||e.type==='cooked').length);if(left)fail('Gekocht rückgängig: '+left+' Anpassungen bleiben übrig');
    if(await q.evaluate(()=>window.__STOCK.filter(x=>/sauerkraut|aepfel_1212:3|schupf/.test(x)).length)!==3)fail('Gekocht rückgängig: Bestand nicht wie vorher '+await q.evaluate(()=>window.__STOCK.join()))}
   if(er2.length)fail('Verbrauch prüfen Skriptfehler: '+er2.join(' | '));await c2.close()}
  // Verpackte Kühlware bleibt nach Ablauf im Bestand („seit N Tagen abgelaufen“), „noch gut“ plant sie wieder ein; Obst realistisch geschätzt
  {const c3=await b.newContext();const q=await c3.newPage();const er3=[];q.on('pageerror',e=>er3.push(e.message));await q.clock.install({time:new Date('2026-12-20T12:00:00')});await q.goto(FILE+'#bestand');
   if(await q.evaluate(()=>window.__GONE.includes('kaesspatzen')))fail('Kässpatzen 6 Tage nach MHD schon ausgetragen');
   const row=await q.evaluate(()=>[...document.querySelectorAll('#stock li')].map(l=>l.innerText.replace(/\s+/g,' ')).find(t=>/^Kässpatzen/.test(t))||'');
   if(!/seit 6 Tagen abgelaufen/.test(row)||!/noch gut/.test(row))fail('Kässpatzen-Zeile: '+row);
   if(!(await q.evaluate(()=>window.__GONE.includes('spitzpaprika_1212'))))fail('Obst (Spitzpaprika) nicht am Tag nach Ablauf ausgetragen');
   await q.locator('.okgood[data-ok="kaesspatzen"]').evaluate(e=>e.click());await q.waitForTimeout(100);
   if(!(await q.evaluate(()=>window.__PLAN.some(x=>/kaesspatzen/.test(x.id)))))fail('„noch gut“: Kässpatzen werden nicht wieder eingeplant');
   const g=await q.evaluate(()=>['Orangen','Äpfel','Clementinen','Bananen','Baguette'].map(n=>guess(n).d).join());if(g!=='10,12,8,5,3')fail('Obst-Haltbarkeit: '+g);
   {const c5=await b.newContext();const r=await c5.newPage();await r.clock.install({time:new Date('2026-12-20T13:00:00')});await r.goto(FILE+'#plan');
    await r.evaluate(()=>{const s=document.getElementById('other');s.value='kaesspatzen_spinat';s.dispatchEvent(new Event('change'))});const ob=r.locator('#otherbtn');await ob.evaluate(x=>x.click());await ob.evaluate(x=>x.click());await r.waitForTimeout(100);
    if(await r.evaluate(()=>window.__STOCK.some(x=>x.startsWith('kaesspatzen'))))fail('Gekocht mit abgelaufenen Kässpatzen: nicht ausgetragen');
    if(!/Kässpatzen/.test(await r.innerText('#cookchk')))fail('Verbrauch prüfen zeigt die abgelaufenen Kässpatzen nicht');await c5.close()}
   {const c4=await b.newContext();const r=await c4.newPage();await r.clock.install({time:new Date('2026-12-29T12:00:00')});await r.goto(FILE+'#bestand');if(!(await r.evaluate(()=>window.__GONE.includes('schupfnudeln'))))fail('Schupfnudeln 15 Tage nach MHD noch im Bestand');await c4.close()}
   if(er3.length)fail('Ablauf Skriptfehler: '+er3.join(' | '));await c3.close()}
  if(errs.length)fail('Neue Funktionen Skriptfehler: '+errs.join(' | '));await ctx.close()}
 // Zwei Fenster gleichzeitig offen (Home-Bildschirm + Browser): kein Eintrag darf verloren gehen, Rückgängig wirkt überall
 {const ctx=await b.newContext();const A=await ctx.newPage(),B=await ctx.newPage();const errs=[];[A,B].forEach(q=>q.on('pageerror',e=>errs.push(e.message)));
  await A.goto(FILE+'#einkauf');await B.goto(FILE+'#einkauf');
  await A.evaluate(()=>addEvent({type:'shopadd',ref:'t1',item:{n:'Fenster A'},date:'2026-12-12'}));await B.evaluate(()=>addEvent({type:'shopadd',ref:'t2',item:{n:'Fenster B'},date:'2026-12-12'}));
  await A.evaluate(()=>addEvent({type:'shopadd',ref:'t3',item:{n:'Fenster A2'},date:'2026-12-12'}));await A.waitForTimeout(150);
  const names=async q=>q.evaluate(()=>JSON.parse(localStorage.getItem('vorrat-events')).filter(e=>e.item).map(e=>e.item.n).sort().join(','));
  if(await names(A)!=='Fenster A,Fenster A2,Fenster B')fail('Zwei Fenster: Einträge verloren: '+await names(A));
  if(!(await B.textContent('#shopman')).includes('Fenster A2'))fail('Zwei Fenster: Eintrag aus Fenster A erscheint nicht in B');
  const id=await B.evaluate(()=>JSON.parse(localStorage.getItem('vorrat-events')).find(e=>e.item&&e.item.n==='Fenster A').id);await B.evaluate(id=>undo(id),id);await A.waitForTimeout(150);
  await A.evaluate(()=>addEvent({type:'shopadd',ref:'t4',item:{n:'Fenster A3'},date:'2026-12-12'}));
  if(await names(A)!=='Fenster A2,Fenster A3,Fenster B')fail('Zwei Fenster: Rückgängig aus B kommt zurück oder Eintrag fehlt: '+await names(A));
  if(errs.length)fail('Zwei Fenster Skriptfehler: '+errs.join(' | '));await ctx.close()}
 // Ersatz aus dem Bestand: Rezept mit TK-Brokkoli nimmt frischen Brokkoli, der bald abläuft
 {const p=await b.newPage();await p.goto(FILE);const r=await p.evaluate(()=>{const st=[{id:'b1',k:'brokkoli',n:'Brokkoli',b:'2026-12-10',d:3},{id:'t1',k:'tk_brokkoli',n:'TK-Brokkoli'}];return (window.__find(st,'tk_brokkoli',new Date(2026,11,11))||{}).id});
  if(r!=='b1')fail('Ersatz: TK-Brokkoli-Rezept nimmt nicht den frischen, bald ablaufenden Brokkoli ('+r+')');await p.close()}
 // Geräte-Abgleich über GitHub-Gist (nachgebildet): Ablage wird angelegt bzw. mit dem Schlüssel wiedergefunden, Einträge/Einstellungen/Rückgängig wandern
 {const gists={};const errs=[];const wait=ms=>new Promise(r=>setTimeout(r,ms));let patches=0;
  const dev=async(pre)=>{const ctx=await b.newContext();const p=await ctx.newPage();p.on('pageerror',e=>errs.push(e.message));
   await ctx.route('https://api.github.com/**',async route=>{const q=route.request(),u=q.url(),m=q.method();if(!/^Bearer ghp_test[A-Za-z0-9_]{20}$/.test(q.headers()['authorization']||''))return route.fulfill({status:401,body:'{}'});
    if(/\/gists\?/.test(u))return route.fulfill({status:200,contentType:'application/json',body:JSON.stringify(Object.keys(gists).map(id=>({id,updated_at:'2026-12-11T12:00:00Z',files:{'vorrat-sync.json':{}}})))});
    if(m==='POST'){const id='abc123def456abc123de';gists[id]=JSON.parse(q.postData()).files['vorrat-sync.json'].content;return route.fulfill({status:201,contentType:'application/json',body:JSON.stringify({id})})}
    const id=u.split('/gists/')[1];if(!(id in gists))return route.fulfill({status:404,body:'{}'});
    if(m==='GET')return route.fulfill({status:200,contentType:'application/json',body:JSON.stringify({id,files:{'vorrat-sync.json':{content:gists[id]}}})});
    patches++;gists[id]=JSON.parse(q.postData()).files['vorrat-sync.json'].content;return route.fulfill({status:200,contentType:'application/json',body:'{}'})});
   if(pre)await ctx.addInitScript(pre);await p.clock.install({time:new Date('2026-12-11T12:00:00')});await p.goto(FILE+'#mehr');return{ctx,p}};
  const TOK='ghp_test'+'x'.repeat(20);
  const A=await dev();await A.p.fill('#gs_in','ghp_falsch'+'y'.repeat(20));await A.p.click('#gs_join');await wait(400);
  if(!/ungültig/.test(await A.p.textContent('#gs_state'))||await A.p.isVisible('#gs_on'))fail('Abgleich: falscher Schlüssel nicht gemeldet');
  await A.p.fill('#gs_in','  '+TOK+'\n');await A.p.click('#gs_join');await wait(600);
  if(!Object.keys(gists).length||!(await A.p.isVisible('#gs_on')))fail('Abgleich: Ablage nicht angelegt');
  await A.p.click('#gs_code');const code=await A.p.inputValue('#gs_codeout');
  await A.p.evaluate(()=>{location.hash='plan';document.querySelectorAll('.taktbox').forEach(d=>d.open=true)});await A.p.click('.tk[data-r="2"]');
  const first=await A.p.evaluate(()=>window.__PLAN[0].id);const bt=A.p.locator(`button[data-k="cooked:${first}:0"]`).first();await bt.click();await bt.click();await wait(2200);
  // eine künftige Eintragsart, die diese Version nicht kennt, darf nicht verloren gehen
  {const id=Object.keys(gists)[0];const d=JSON.parse(gists[id]);d.events.push({id:'zukunft-1',type:'zukunft',ref:'x',date:'2026-12-11',at:1});gists[id]=JSON.stringify(d)}
  // Gerät B hatte schon eigene Einträge -> Rückfrage; „Nur Stand der Ablage“ verwirft sie
  const B=await dev(()=>{if(!localStorage.getItem('vorrat-events'))localStorage.setItem('vorrat-events',JSON.stringify([{id:'shopadd-b-1',type:'shopadd',ref:'x',item:{n:'Doppelt gekauft'},date:'2026-12-10',at:5}]))});
  await B.p.fill('#gs_in',TOK);await B.p.click('#gs_join');await wait(600);
  if(!(await B.p.isVisible('#gs_choice')))fail('Abgleich: keine Rückfrage bei eigenen Einträgen auf Gerät B');
  await B.p.click('#gs_take');await wait(700);
  if((await B.p.evaluate(()=>window.__PLAN[0].takt))!==2)fail('Abgleich: Einstellung (Rhythmus) nicht auf Gerät B');
  if(await B.p.evaluate(id=>window.__PLAN.some(x=>x.id===id),first))fail('Abgleich: gekochtes Gericht nicht auf Gerät B');
  if(await B.p.evaluate(()=>JSON.parse(localStorage.getItem('vorrat-events')).some(e=>e.id==='shopadd-b-1')))fail('Abgleich: „Nur Stand der Ablage“ hat eigene Einträge behalten');
  await B.p.locator('.undo').first().click();await wait(2200);await A.p.evaluate(()=>location.hash='mehr');await A.p.click('#gs_now');await wait(700);
  if(!(await A.p.evaluate(id=>window.__PLAN.some(x=>x.id===id),first)))fail('Abgleich: Rückgängig von Gerät B kommt auf A nicht an');
  if(!JSON.parse(Object.values(gists)[0]).events.some(e=>e.id==='zukunft-1'))fail('Abgleich: unbekannte Eintragsart ging verloren');
  // Gerät C mit Verbindungscode (über Zeilen umbrochen eingefügt), ohne eigene Einträge -> keine Rückfrage
  const C=await dev();await C.p.fill('#gs_in',code.slice(0,30)+'\n'+code.slice(30));await C.p.click('#gs_join');await wait(700);
  if(!(await C.p.isVisible('#gs_on'))||!(await C.p.evaluate(id=>window.__PLAN.some(x=>x.id===id),first)))fail('Abgleich: Verbindungscode auf Gerät C klappt nicht');
  const p0=patches;await C.p.click('#gs_now');await wait(500);await C.p.click('#gs_now');await wait(500);if(patches!==p0)fail('Abgleich: schreibt ohne Änderung erneut ('+(patches-p0)+'×)');
  if(errs.length)fail('Abgleich Skriptfehler: '+errs.join(' | '));await A.ctx.close();await B.ctx.close();await C.ctx.close()}
 // Seite bleibt über Mitternacht offen -> muss ohne Neuladen neu rechnen
 {const ctx=await b.newContext();const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
  const t0=new Date();t0.setHours(23,58,0,0);await p.clock.install({time:t0});await p.goto(FILE);
  const before=await p.evaluate(()=>[document.getElementById('stand').textContent,document.getElementById('fresh').innerText]);
  await p.clock.runFor(5*60*1000);
  const after=await p.evaluate(()=>[document.getElementById('stand').textContent,document.getElementById('fresh').innerText]);
  if(before[1]===after[1])fail('Mitternacht: Frische-Leiste hat sich nicht aktualisiert');
  if(errs.length)fail('Mitternacht-Test Skriptfehler: '+errs.join(' | '));await ctx.close()}
 await b.close();console.log(bad?`\nCHECK FEHLGESCHLAGEN (${bad})`:'\nCHECK OK');process.exit(bad?1:0)})();
