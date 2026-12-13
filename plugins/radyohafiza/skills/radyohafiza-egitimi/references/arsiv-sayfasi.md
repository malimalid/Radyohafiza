# RadyoHafıza arşiv sayfası şablonu

Bu dosya, [arşiv yönergesinin](arsiv.md) 2. adımında yayımlanan kişisel tekrar arşivi sayfasının kaynağıdır. Aşağıdaki kod bloğunun içeriği, ilk ve son satırdaki çit işaretleri hariç, harfi harfine `index.html` olarak kullanılır; hiçbir satırı değiştirme, kısaltma veya ekleme yapma. Sayfa yalnızca kullanıcının kendi Claude hesabındaki özel arşiv veritabanını okur ve görünüm için Google Fonts'tan IBM Plex yazı tipini yükler.

````html
<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>RadyoHafıza Merkezi Tekrar Arşivi</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Sans+Condensed:wght@500;600&display=swap" rel="stylesheet">
<style>
/* VOICE: clinical, calm, exact — a reading-room tool, not a poster.
   IDEA: a PACS worklist — studies due today at the top, the archive below.
   PICTURE: the due worklist itself plus the 0–7 stage ladder as bars.
   COLOUR and TYPE: white / deep reading-room slate; contrast-teal lead, red only for overdue; IBM Plex.
   LAYOUT: title + figures band, ladder beside worklist on wide screens, full archive table below. */
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#0d1519);--ink:light-dark(#13202b,#e3ecef);--mute:light-dark(#5b6b77,#8fa2ab);--line:light-dark(#dfe6ea,#22323a);--panel:light-dark(#f3f7f8,#131f25);--teal:light-dark(#0f7479,#3fc1c4);--red:light-dark(#c2392f,#ff7a6e)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "IBM Plex Sans",system-ui,sans-serif;overflow-x:clip}
h1,h2{font-family:"IBM Plex Sans Condensed","IBM Plex Sans",sans-serif;font-weight:600;line-height:1.05;text-wrap:balance;margin:0}
.band{padding:clamp(24px,4vw,56px) max(5vw,16px)}.wrap{max-width:1240px;margin:0 auto}
.muted{color:var(--mute)}.scroll{overflow-x:auto}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
@media(max-width:600px){table{font-size:13px}.stack thead{display:none}.stack tr{display:grid;padding-block:10px}.stack td{display:flow-root;border:0;padding:3px 0;padding-inline-start:8em;text-align:start}.stack td::before{content:attr(data-l);float:inline-start;width:7.5em;margin-inline-start:-8em;white-space:normal;color:var(--mute)}.stack td:empty{display:none}}
</style>
<script>new MutationObserver(()=>{for(const c of document.querySelectorAll('.stack td:not([data-l])')){let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}}).observe(document,{childList:true,subtree:true})</script>
</head>
<body>
<style>
.top{border-bottom:1px solid var(--line)}
.top h1{font-size:clamp(32px,5vw,48px)}
.top .sub{margin:10px 0 0;max-width:66ch}
.figs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1px;background:var(--line);border:1px solid var(--line);margin-top:28px}
.fig1{background:var(--bg);padding:16px 18px}.fig1 b{display:block;font:600 clamp(28px,4vw,40px)/1 "IBM Plex Sans Condensed",sans-serif}
.fig1 span{font-size:14px;color:var(--mute)}.fig1.due b{color:var(--teal)}
#state{margin-top:14px;font-size:14px}#state.err{color:var(--red)}
@media(max-width:720px){.figs{grid-template-columns:repeat(2,minmax(0,1fr))}}
</style>
<header class="band top"><div class="wrap">
  <h1>RadyoHafıza — Merkezi Tekrar Arşivi</h1>
  <p class="sub muted">Bugün <strong id="today"></strong> (Europe/Istanbul). Kayıtları RadyoHafıza eklentisiyle Claude yazar; bu sayfa arşivi gösterir ve değiştirmez.</p>
  <div class="figs">
    <div class="fig1 due"><b id="fDue">–</b><span>Vadesi gelen kart</span></div>
    <div class="fig1"><b id="fNew">–</b><span>Henüz değerlendirilmemiş</span></div>
    <div class="fig1"><b id="fAll">–</b><span>Toplam kart</span></div>
    <div class="fig1"><b id="fAs">–</b><span>Objektif değerlendirme kaydı</span></div>
  </div>
  <p id="state" class="muted">Arşiv yükleniyor…</p>
</div></header>

<style>
.main{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:clamp(24px,4vw,56px)}
.main h2{font-size:24px;margin-bottom:14px}
.lad{display:grid;gap:8px}
.row{display:grid;grid-template-columns:7.2em minmax(0,1fr) 2.6em;align-items:center;gap:10px;font-size:14px}
.bar{height:22px;background:var(--panel);border-radius:3px;overflow:hidden}.bar i{display:block;height:100%;background:var(--teal);width:0;transition:width .5s}
.row .n{text-align:right;font-variant-numeric:tabular-nums}
.note{font-size:13px;color:var(--mute);margin-top:12px}
.wl{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
.wl li{padding:14px 0;border-bottom:1px solid var(--line)}
.meta{display:flex;flex-wrap:wrap;gap:4px 14px;font-size:13px;color:var(--mute)}.meta .late{color:var(--red);font-weight:500}
.q{margin:4px 0 6px;font-weight:500}
details summary{cursor:pointer;color:var(--teal);font-size:14px;min-height:28px}details p{margin:6px 0 0}
.empty{padding:18px;background:var(--panel);border-radius:4px;color:var(--mute)}
@media(max-width:860px){.main{grid-template-columns:minmax(0,1fr)}}
</style>
<section class="band"><div class="wrap main">
  <div>
    <h2>Tekrar basamakları</h2>
    <div class="lad" id="ladder"></div>
    <p class="note">Basit aralık merdiveni (FSRS değildir): basamak 1–7 → 1, 3, 7, 14, 30, 60, 120 gün. Basamak 0 yeni veya unutulmuş karttır.</p>
    <p class="note" id="sheet"></p>
  </div>
  <div>
    <h2>Bugün vadesi gelenler</h2>
    <ul class="wl" id="due"></ul>
  </div>
</div></section>

<style>
.arch h2{font-size:24px}
.tools{display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin:14px 0}
input[type=search]{font:inherit;font-size:16px;padding:10px 12px;min-height:44px;border:1px solid var(--line);border-radius:4px;background:var(--bg);color:var(--ink);width:min(100%,340px)}
input:focus-visible,summary:focus-visible{outline:2px solid var(--teal);outline-offset:2px}
table{width:100%;border-collapse:collapse;font-size:14px}
th,td{text-align:left;padding:9px 10px;border-bottom:1px solid var(--line);vertical-align:top}
th{font-weight:600;color:var(--mute);font-size:13px}
td.num,th.num{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}td.d{white-space:nowrap}
</style>
<section class="band arch" style="padding-top:0"><div class="wrap">
  <h2>Tüm kartlar</h2>
  <div class="tools"><input type="search" id="find" placeholder="Konu, etiket veya soru ara" aria-label="Kartlarda ara"><span class="muted" id="count"></span></div>
  <div class="scroll"><table class="stack" id="tbl">
    <thead><tr><th>Konu</th><th>Soru</th><th class="num">Basamak</th><th>Vade</th><th>Son tekrar</th><th class="num">Doğru / Yanlış</th><th>Güven</th></tr></thead>
    <tbody id="rows"></tbody>
  </table></div>
</div></section>

<script>
{
const $=id=>document.getElementById(id);
const esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const today=new Intl.DateTimeFormat('en-CA',{timeZone:'Europe/Istanbul'}).format(new Date());
$('today').textContent=today;
const LAD=['yeni / unutuldu','1 gün','3 gün','7 gün','14 gün','30 gün','60 gün','120 gün'];
let cards=[],q='';
const dayDiff=(a,b)=>Math.round((Date.parse(a+'T00:00:00Z')-Date.parse(b+'T00:00:00Z'))/864e5);
function state(t,err){const s=$('state');s.textContent=t;s.className=err?'err':'muted'}
function render(){
  const due=cards.filter(c=>typeof c.due==='string'&&c.due<=today).sort((a,b)=>a.due<b.due?-1:a.due>b.due?1:0);
  $('fDue').textContent=due.length;$('fAll').textContent=cards.length;
  $('fNew').textContent=cards.filter(c=>!c.last_review).length;
  const counts=LAD.map((_,i)=>cards.filter(c=>Number(c.stage)===i).length),max=Math.max(1,...counts);
  $('ladder').innerHTML=LAD.map((l,i)=>`<div class="row"><span>${i} · ${l}</span><div class="bar"><i style="width:${counts[i]/max*100}%"></i></div><span class="n">${counts[i]}</span></div>`).join('');
  $('due').innerHTML=due.length?due.map(c=>{const late=dayDiff(today,c.due);
    return `<li><div class="meta"><span>${esc(c.topic)}</span><span>Basamak ${esc(c.stage)}</span>${late>0?`<span class="late">${late} gün gecikmiş</span>`:'<span>Bugün</span>'}</div>
    <p class="q">${esc(c.question)}</p><details><summary>Cevabı göster</summary><p>${esc(c.answer)}</p>${/^https:\/\//.test(c.source_url||'')?`<p><a href="${esc(c.source_url)}" target="_blank" rel="noopener">Kaynak</a></p>`:''}</details></li>`}).join('')
    :`<li class="empty">${cards.length?'Bugün vadesi gelen kart yok.':'Arşiv henüz boş. İlk RadyoHafıza dersinden sonra kartlar burada görünür.'}</li>`;
  const f=q.toLocaleLowerCase('tr');
  const list=cards.filter(c=>!f||[c.topic,c.question,...(Array.isArray(c.tags)?c.tags:[])].join(' ').toLocaleLowerCase('tr').includes(f))
    .sort((a,b)=>String(a.due).localeCompare(String(b.due)));
  $('count').textContent=`${list.length} kart`;
  $('rows').innerHTML=list.map(c=>`<tr><td>${esc(c.topic)}</td><td>${esc(c.question)}</td><td class="num">${esc(c.stage)}</td><td class="d">${esc(c.due)}</td><td class="d">${esc(c.last_review||'—')}</td><td class="num">${esc(c.correct??0)} / ${esc(c.incorrect??0)}</td><td>${esc(c.confidence||'—')}</td></tr>`).join('')
    ||'<tr><td colspan="7" class="muted">Gösterilecek kart yok.</td></tr>';
}
$('find').addEventListener('input',e=>{q=e.target.value.trim();render()});
render();
(async()=>{
  const db=await claude.use('db');
  if(!db){state('Arşive bu görünümden erişilemiyor. Sayfayı claude.ai üzerinde oturum açıkken aç.',true);return}
  let timer=setTimeout(()=>state('Arşive henüz ulaşılamadı; gösterilenler güncel olmayabilir.',true),10000);
  db.collection('cards').onSnapshot(s=>{
    cards=s.docs.map(d=>({id:d.id,...d.data()}));render();
    if(!s.metadata.fromCache){clearTimeout(timer);state(`Arşiv güncel · son okuma ${new Date().toLocaleTimeString('tr-TR',{timeZone:'Europe/Istanbul'})}`)}
  },e=>{clearTimeout(timer);state('Arşiv okunamadı ('+e.code+').',true)});
  db.collection('assessments').onSnapshot(s=>{$('fAs').textContent=s.size},()=>{});
  db.doc('meta/archive').onSnapshot(d=>{const m=d.exists?d.data():null;
    const u=m&&/^https:\/\//.test(m.sheet_url||'')?m.sheet_url:'';
    $('sheet').innerHTML=u?`Google Sheets yedeği: <a href="${esc(u)}" target="_blank" rel="noopener">tek yönlü kopya</a> (${esc(m.sync_mode||'tek yönlü')})`:'Google Sheets yedeği bağlı değil.'},()=>{});
})();
}
</script>
</body>
</html>
````
