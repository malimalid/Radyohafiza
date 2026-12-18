# Yalnız açıkça istenen bağımsız dosya

Bu şablon, kart ve sınav istenen eğitimler içindir. Yalnız kart veya yalnız sınav isteğinde ilgili görünümü tek başına kullan. İzin verilmeyen kayıtlara erişme. Arşiv kimliklerini, hesap bilgilerini, ham geçmişi veya hasta kimliğini dosyaya yazma.

V3.3.2 sabit şablonu. Otomatik üretimde radyohafiza-egitimi/scripts/rh.py build kullan. Yalnızca betik çalışmıyorsa HTML bloğunda __RH_DATA__ yer tutucusunu bir kez UTF-8 JSON nesnesiyle değiştir. JSON serileştiricisinden sonra bütün < karakterlerini Unicode kaçışı `\u003c` yap. İçeriği çalıştırılabilir kod olarak ekleme. Yapı şöyledir.

- title konu adı. Sınavda genel başlık gösterilir. Görselde kind real veya schema olur. Üretici girdisinde img yerine visual alanını kılavuza göre doldur. sources nesnesinde benzersiz kaynak anahtarı başına [kısa atıf, doğrulanmış HTTPS adresi] bulunur.
- cards dizisinde her kart için id, q (ön yüz), a (yanıt), s (kaynak anahtarı), eski kartlarda old=true. Önce geçerli vadeli kartlar, sonra beş yeni hedef.
- main ve hard dizilerinde her soru için id, tag (beceri), q, o (seçenekler dizisi), k (doğru yanıtın sıfır tabanlı indeksi), why (aynı sırada her çeldiricinin kısa hata açıklaması, doğru seçenekte boş metin), e (gerekçe), lesson (hedefli yeniden öğretim), s. İleri set ana setten daha uzun ve farklı olmalıdır. Kullanıcı seçmedikçe ileri turu başlatma.
- Görsel sorularda img değerine yalnız kullanım izni olan doğrulanmış görüntünün data:image/png;base64 veya data:image/jpeg;base64 adresini koy. Kimlik ve tanı sızıntısını kontrol et. Etiketler yanıtı veriyorsa farklı panel veya farklı ölçme hedefi kullan. Kaynakta paneli belirt. Gerçek görsel doğrulanamıyorsa görsel modüldeki yedek akış geçerlidir.
- Uygun araç varsa tarayıcıda ilk kart, yanıtın gizli olması, tek soru, geri bildirim, seçim kilidi, sonuçlar, tekrar çözme, dar ekranda görüntü ve kaynak bağlantılarını denetle. Doldurulmamış şablon gönderme. Uygulama kendi başına kalıcı kayıt yapmaz. Sonuç aktarımı için kullanıcının sunduğu gerçek kayıtları kontrol et. Gizli anahtar gerektiren resmî sınavlar için bu yerel alıştırma uygun değildir.

```html
<!doctype html>
<html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>RadyoHafıza · Çalışma</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f3f6f6;color:#112f3e;font:16px/1.52 system-ui,sans-serif}main{max-width:810px;margin:0 auto;padding:23px 16px 60px}header,nav,.line,.actions{display:flex;align-items:center;gap:9px;flex-wrap:wrap}header,.line{justify-content:space-between}header b{letter-spacing:-.5px}header b:before{content:"◉";color:#00786d;margin-right:7px}h1{font-size:clamp(26px,5vw,34px);line-height:1.15;letter-spacing:-1px;margin:24px 0 17px}h2{font-size:clamp(19px,3.2vw,23px);line-height:1.35;margin:18px 0}small,footer,.sub{color:#506975;font-size:13px}nav{gap:0;border-bottom:1px solid #c9d7d9;margin-bottom:18px}button{font:inherit;color:inherit;font-weight:550;cursor:pointer;background:white;border:1px solid #cad6da;border-radius:11px;padding:11px 15px;min-height:44px}nav button{background:none;border:0;border-bottom:3px solid transparent;border-radius:0;padding:10px 12px}nav .on{color:#006d65;border-color:#008579}button:hover:not(:disabled){background:#e4f4f1;border-color:#008579}button:disabled{cursor:default;opacity:1}.primary,.primary:hover:not(:disabled){background:#006c64;color:white;border-color:#006c64}.primary:hover:not(:disabled){background:#00554f}section{background:white;border:1px solid #dce5e7;border-radius:19px;box-shadow:0 5px 20px #12364106;padding:clamp(17px,4vw,30px)}.tag{font-size:12px;letter-spacing:1px;color:#006c64;font-weight:750;text-transform:uppercase}progress{display:block;width:100%;height:6px;appearance:none;border:0;margin:12px 0 18px;border-radius:9px;overflow:hidden}progress::-webkit-progress-bar{background:#e6efef}progress::-webkit-progress-value{background:#008579}.choice{display:flex;gap:12px;text-align:left;width:100%;margin:8px 0;align-items:center;font-size:15px;font-weight:480}.choice b{color:#516872}.good{background:#e1f5ec;border-color:#40936f}.bad{background:#fff0e9;border-color:#ca6847}.note{padding:15px;border-radius:12px;margin:14px 0;background:#edf5f5}.note p{margin:4px 0}a{color:#006c64}footer{margin-top:17px}img{display:block;width:100%;border-radius:10px;background:#101c24;max-height:365px;object-fit:contain;cursor:zoom-in}img.zoom{max-height:none}.actions{margin-top:16px}.actions button{font-size:14px}.flip{min-height:190px;width:100%;border:1px solid #cce5df;background:#f4fbf9;font-size:21px;padding:25px}.flip small{display:block;margin-bottom:16px}.row{padding:12px 0;border-bottom:1px solid #dee8e8}.row p{margin:4px 0}.muted{color:#49626e}select{font:inherit;padding:6px;border-radius:8px;border:1px solid #c9d7d9;background:white;color:inherit}summary{cursor:pointer}textarea{width:100%;height:140px}button:focus-visible,select:focus-visible{outline:3px solid #cf8d11}p{overflow-wrap:anywhere}
.scan{border-radius:12px;overflow:auto;max-height:65vh;background:#101c24}.scan img.zoom{max-height:none;max-width:none;width:175%;min-width:780px;cursor:zoom-out}
h1,h2,.choice,.flip,a{overflow-wrap:anywhere}button{max-width:100%}button:focus-visible,img:focus-visible{outline-offset:-3px;outline:3px solid #eba720}
@media(max-width:480px){main{padding:14px 10px 36px}section{padding:14px}.choice{padding:10px}h1{font-size:25px}}
</style>
<main><header><b>RadyoHafıza</b><small>Oturumluk çalışma</small></header><h1 id="title"></h1><nav id="tabs"></nav><section id="panel" aria-live="polite"></section><footer id="foot"></footer></main>
<script type="application/json" id="data">__RH_DATA__</script>
<script>
const D=JSON.parse(document.querySelector('#data').textContent),$=s=>document.getElementById(s),esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])),ABC='ABCDE',E=esc;
const link=q=>D.sources[q.s]&&/^https:\/\//.test(D.sources[q.s][1])?'<a target="_blank" rel="noopener noreferrer" href="'+E(D.sources[q.s][1])+'">'+E(D.sources[q.s][0])+'</a>':'';
const btn=(name,act,cls='')=>'<button class="'+cls+'" data-act="'+act+'">'+E(name)+'</button>';
let deck=D.cards,ci=0,flip=false,review=[],test=D.main,answers=[],idx=0,mode=D.main.length?'quiz':'cards',focus=false,record='',session=Date.now().toString(36),turn=1,round=1;
document.title='RadyoHafıza · Çalışma';
$('foot').textContent='Sonuçları bitirdiğin bölümden indirebilirsin. Sayfa yenilenince oturum sıfırlanır.';
function progressHeader(txt,i,n){return '<div class="line"><span class="tag">'+E(txt)+'</span><small>'+Math.min(i+1,n)+' / '+n+'</small></div><progress max="'+n+'" value="'+Math.min(i+1,n)+'"></progress>'}
const pic=q=>q.img?((q.kind==='schema'?'<p class="sub">Özgün öğretici şema · Gerçek hasta görüntüsü değildir.</p>':'')+'<div class="scan"><img tabindex="0" role="button" aria-pressed="false"  alt="Görseli büyüt" class="clinical" src="'+E(q.img)+'"></div><small>Büyütmek için görsele dokun.</small>'):'';
function summary(items){return '<div class="actions">'+items+'</div>'}
function card(){
 if(ci===deck.length){return '<div class="tag">Kart turu tamamlandı</div><h2>'+review.filter(r=>r.grade>1).length+' / '+deck.length+' kartta hatırlama bildirdin.</h2><p>Bu bir öz değerlendirme. </p>'+summary((test.length?btn('Sınava geç','quiz','primary'):'')+btn('Kartları yeniden çalış','resetcards')+btn('Kart sonuçlarını kaydet','cardsout'))}
 const c=deck[ci];return progressHeader(c.old?'Vadesi gelen kart':'Hafıza kartı',ci,deck.length)+pic(c)+'<button class="flip" data-act="flip"><small>'+(flip?'Yanıt · Soruyu gör':'Önce hatırla · Yanıtı aç')+'</small>'+E(flip?c.a:c.q)+'</button>'+(flip?'<p class="sub">'+link(c)+'</p><b>Ne kadar hatırladın?</b>'+summary(['Unuttum','Zor','Hatırladım','Kolay'].map((s,j)=>btn(s,'grade'+j,j===2?'primary':'')).join('')):'<p class="sub">Kartı çevir, ardından hatırlama düzeyini seç.</p>')
}
function quiz(){
 if(idx===test.length)return results();
 const q=test[idx],a=answers[idx];let out=progressHeader(test===D.main?'Çoktan seçmeli':'İleri düzey',idx,test.length)+pic(q)+'<h2>'+E(q.q)+'</h2>';
 if(!a)out+='<label class="sub">Güven düzeyi <select id="confidence"><option value="">İsteğe bağlı</option><option>Düşük</option><option>Orta</option><option>Yüksek</option></select></label>';
 out+=q.o.map((v,j)=>'<button class="choice '+(a?j===q.k?'good':j===a.pick?'bad':'':'')+'" data-act="pick'+j+'" '+(a?'disabled':'')+'><b>'+ABC[j]+'</b>'+E(v)+(a&&j===q.k?' ✓':a&&j===a.pick?' ✕':'')+'</button>').join('');
 if(a)out+='<div class="note"><b>'+(a.pick===q.k?'Doğru':'Yanlış · Doğru seçenek '+ABC[q.k])+'</b><p>'+E(a.pick!==q.k&&q.why?q.why[a.pick]+' ':'')+E(q.e)+'</p><small>'+link(q)+'</small></div>'+summary(btn(idx+1===test.length?'Sınav sonucunu gör':'Sonraki soru','next','primary'));
 return out
}
function results(){
 const errors=answers.map((a,i)=>i).filter(i=>answers[i].pick!==test[i].k),right=test.length-errors.length;
 return '<div class="tag">Sınav sonucu</div><h2>%'+Math.round(right/test.length*100)+' başarı · '+right+' doğru · '+errors.length+' yanlış</h2>'+
 (errors.length?errors.map(i=>'<div class="row"><b>'+ (i+1)+'. '+E(test[i].tag)+'</b><p>Seçimin '+ABC[answers[i].pick]+' · '+E(test[i].o[answers[i].pick])+'</p><p>Doğru '+ABC[test[i].k]+' · '+E(test[i].o[test[i].k])+'</p></div>').join(''):'<p>Tüm soruları doğru yanıtladın.</p>')+
 summary(btn(errors.length?'Yanlışlarıma odaklan':'İleri pekiştirme','focus','primary')+(test===D.main&&D.hard.length?btn('Daha zor sınav · '+D.hard.length,'hard'):'')+(test===D.hard?btn('Ana sınava dön','base'):'')+btn('Tekrar çöz','again')+btn('Sınav sonuçlarını kaydet','examout'))+
 (focus?(errors.length?errors:test.map((_,i)=>i).slice(-2)).map(i=>'<div class="note"><b>'+E(test[i].tag)+'</b><p>'+E(test[i].lesson||test[i].e)+'</p>'+link(test[i])+'</div>').join(''):'')
}
function render(scroll=false){
 $('title').textContent=mode==='quiz'?'Vaka sınavı':D.title;
 $('tabs').innerHTML=(deck.length?btn('Kartlar · '+deck.length,'cards',mode==='cards'?'on':''):'')+(test.length?btn('Sınav · '+test.length,'quiz',mode==='quiz'?'on':''):'');
 $('panel').innerHTML=(mode==='cards'?card():quiz())+(record?'<p class="sub">Yalnızca bu bölümün sonuçları. Kalıcı arşive gönderilmedi. Aktarım için dosyayı veya metni sohbette paylaşabilirsin.</p><button data-act="download">JSON dosyasını indir</button><textarea readonly>'+E(record)+'</textarea>':'');
 if(scroll) $('tabs').scrollIntoView({block:'start'});
}
document.addEventListener('click',e=>{
 if(e.target.tagName==='IMG'){e.target.setAttribute('aria-pressed',String(e.target.classList.toggle('zoom')));return}
 let b=e.target.closest('[data-act]');if(!b||b.disabled)return;
 let a=b.dataset.act;
 if(a==='download'&&record){
  const url=URL.createObjectURL(new Blob([record],{type:'application/json'})),anchor=document.createElement('a');
  anchor.href=url;anchor.download='RadyoHafiza-'+(mode==='quiz'?'sinav':'kart')+'-'+session+'.json';anchor.click();setTimeout(()=>URL.revokeObjectURL(url),2000);return
 }
 if(a===mode)return;
 record='';let scroll=false;
 if(a==='cards'||a==='quiz')mode=a;
 if(a==='flip')flip=!flip;
 if(a.startsWith('grade')&&flip&&ci<deck.length){review.push({id:deck[ci].id,grade:+a.slice(-1)});ci++;flip=false;scroll=true}
 if(a==='resetcards'){round++;ci=0;review=[];flip=false}
 if(a.startsWith('pick')&&!answers[idx]){answers.push({id:test[idx].id,pick:+a.slice(-1),confidence:$('confidence').value||null})}
 if(a==='next'&&answers[idx]){idx++;scroll=true}
 if(a==='focus')focus=!focus;
 if(['again','hard','base'].includes(a)){turn++;if(a==='hard')test=D.hard;if(a==='base')test=D.main;idx=0;answers=[];focus=false;scroll=true}
 if(a==='cardsout')record=JSON.stringify({version:'3.3.2',event:session+'-cards-'+round,topic:D.title,cards:review.map(r=>({id:r.id,rating:['Unuttum','Zor','Hatırladım','Kolay'][r.grade]}))});
 if(a==='examout')record=JSON.stringify({version:'3.3.2',event:session+'-exam-'+turn,level:test===D.main?'main':'hard',topic:D.title,exam:answers.map((r,i)=>({id:r.id,question:test[i].q,skill:test[i].tag,correct:r.pick===test[i].k,choice:test[i].o[r.pick],correctAnswer:test[i].o[test[i].k],confidence:r.confidence}))});
 render(scroll);
 if(a.startsWith('pick'))document.querySelector('.note').scrollIntoView({block:'nearest'});
});
document.addEventListener('keydown',e=>{if(e.target.tagName==='IMG'&&['Enter',' '].includes(e.key)){e.preventDefault();e.target.click()}});
document.addEventListener('error',e=>{
 if(e.target.tagName!=='IMG')return;
 const message=document.createElement('p');message.className='note';message.textContent='Görüntü açılamadı. Bu soruyu yanıtlamadan önce dosyayı tarayıcıda yeniden aç.';
 e.target.parentElement.replaceWith(message);
 document.querySelectorAll('.choice,.flip').forEach(b=>b.disabled=true);
},true);
render()
</script></html>

```
