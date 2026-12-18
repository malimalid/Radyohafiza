"""RadyoHafıza 3.3 • yerel ders doğrulayıcı ve çevrimdışı çalışma ekranı üreticisi."""
import base64, hashlib, io, json, math, re, sys
from pathlib import Path
from urllib.parse import urlsplit
try:
    from PIL import Image
except ImportError:
    Image = None

VERSION = '3.3.2'
ROOT = Path(__file__).resolve().parents[2]
FILES = ['radyohafiza-egitimi/references/baslat.md', 'radyohafiza-egitimi/SKILL.md', 'radyohafiza-gorsel/SKILL.md', 'radyohafiza-egitimi/references/calisma-ekrani.md', 'radyohafiza-egitimi/references/geri-bildirim.md', 'radyohafiza-egitimi/references/pencere.html']
HASHES = {'radyohafiza-egitimi/references/baslat.md': '5f8c237624434079f70741368450fe6472c96996f47b09bdaf60c313fbd6ff61', 'radyohafiza-egitimi/SKILL.md': '8cb6d1649f004ff5b9bd2f5807a2a6800353b6f818ad2c4e3ed0d719902ec997', 'radyohafiza-gorsel/SKILL.md': '9a7c82b8a6b2f829894dcdee1f321fd5448ae436ea4100e721c5ac2f702b874b', 'radyohafiza-egitimi/references/calisma-ekrani.md': 'a31df2cc69e7f41d6db6c612f17925ff9864f460301016fc01d6c3c36acd47bf', 'radyohafiza-egitimi/references/geri-bildirim.md': 'b57dc32df622c05926f30503900de146792a682e19beb925516df612d593e8d8', 'radyohafiza-egitimi/references/pencere.html': '585954f486a969f9db3943b0a0f5c3b845d764f68bc9ca25f2687267fef6b58c'}  # release-hashes
def sha(b): return hashlib.sha256(b).hexdigest()
def read(p): return p.read_text(encoding='utf-8')
def load(p): return json.loads(read(p))
def check(ok,msg):
    if not ok: raise ValueError(msg)
def present(s): return isinstance(s,str) and bool(s.strip())
def norm(s): return ' '.join(s.casefold().replace('\u0307','').replace('ı','i').split())
def link(s):
    u=urlsplit(s)
    return u.scheme=='https' and u.hostname and '.' in u.hostname and not re.search(r'\s',s)
def fields(x,keys,where):
    for key in keys.split(): check(present(x.get(key)),where+' • eksik '+key)
def safe(base,file):
    p=(base/file).resolve()
    check(p.is_file() and base.resolve() in p.parents,'Yerel dosya yok veya kapsam dışı. '+file)
    return p
def start():
    docs={k:read(ROOT/k) for k in FILES}
    for k,v in docs.items():
        check(sha(v.strip().encode())==HASHES.get(k),'Eksik veya farklı sürüm. '+k)
    main=docs[FILES[1]]
    check([int(n) for n in re.findall(r'^## (\d+)\.',main,re.M)]==list(range(1,21)),'Bilimsel modül eksik')
    check('## 20.' in main and 'RH-TOPIC' in docs[FILES[2]],'Arşiv yönergesi eksik')
    html=docs[FILES[3]].split('\x60\x60\x60html\n')[1].split('\x60\x60\x60')[0]
    check(html.count('__RH_DATA__')==1,'Şablon hatası')
    return html
def inline_view(study):
    markup=read(ROOT/FILES[5])
    check(markup.count('__RH_DATA__')==1,'Gömülü şablon')
    def render():
        value=json.dumps(study,ensure_ascii=False,separators=(',',':')).replace('&',r'\u0026').replace('<',r'\u003c').replace('>',r'\u003e')
        return markup.replace('__RH_DATA__',value)
    page=render()
    if len(page.encode())>=1000000 and Image:
        photos=[x for group in ('main','hard','cards') for x in study[group] if x.get('img')]
        for x in sorted(photos,key=lambda v:-len(v['img'])):
            raw=base64.b64decode(x['img'].split(',',1)[1])
            with Image.open(io.BytesIO(raw)) as picture:
                buf=io.BytesIO()
                try:
                    picture.thumbnail((1490,1150),Image.Resampling.LANCZOS)
                    picture.save(buf,format="WEBP",quality=89,method=5)
                except (ValueError,KeyError,OSError):continue
                if buf.tell()<len(raw):x['img']='data:image/webp;base64,'+base64.b64encode(buf.getvalue()).decode()
            page=render()
            if len(page.encode())<1000000:break
    check(len(page.encode())<1000000,'Gömülü alan fazla büyük. Görselleri okunabilir ve uygun boyutta yeniden hazırla veya sohbet akışını kullan.')
    return page

def leak(s):
    if re.search(r'\b(?:(?:yanıtım|cevabım|cevabını|yanıtını)\s*[:=]?\s*[a-e]\b|[a-e]\s+(?:şıkkını|seçeneğini)\s+(?:seç|işaretle))',s,re.I):return True
    return bool(re.search(r'(?:\b(?:dogru|doğru) (?:seçenek|şık|cevap|yanıt)|\b(?:cevap|yanıt) (?:anahtarı|anahtari)|\b(?:cevap|yanıt)\s*[:=]?\s*[a-e]\b|(?:^|\s)[a-e]\s*[-–—:,]?\s*%\s*\d|[✓✔✅☑]|(?:örneğin|örnek (?:cevap|yanıt))\s*[: ]*\s*[a-e]\b)',s,re.I))
def image_info(raw):
    if raw.startswith(b'\x89PNG\r\n\x1a\n') and raw.endswith(b'IEND\xaeB\x60\x82'):
        fmt='png'
    elif raw.startswith(b'\xff\xd8\xff') and raw.endswith(b'\xff\xd9'): fmt='jpeg'
    else: raise ValueError('Bozuk veya desteklenmeyen görüntü')
    if Image:
        with Image.open(io.BytesIO(raw)) as im:
            check(im.format.lower()==fmt,'Görüntü biçimi')
            im.verify()
        with Image.open(io.BytesIO(raw)) as im: im.load()
    return fmt,sha(raw)
def source(d,k):
    entry=d['sources'].get(k)
    check(isinstance(entry,list) and len(entry)==2 and present(entry[0]) and link(entry[1]),'Kaynak eksik veya geçersiz. '+str(k))
    return entry[1]
def visual(base,x):
    fields(x,'file kind','Görsel')
    check(x['kind'] in ['real','schema'],'Görsel türü')
    check(x.get('checked') is True,'Görsel inceleme kaydı eksik')
    raw=safe(base,x['file']).read_bytes()
    fmt,h=image_info(raw)
    if x['kind']=='real':
        fields(x,'panel modality plane finding','Gerçek görsel')
        check(link(x.get('url','')),'Görsel için özgün kaynak gerekli')
    else: fields(x,'finding','Özgün şema')
    return raw,fmt,h
def article_access(plan,data):
    rows=plan.get('radiopaedia')
    check(isinstance(rows,list) and rows,'Radiopaedia araştırma kaydı eksik')
    result=[]
    def rp(url):
        host=(urlsplit(url).hostname or '').lower().rstrip('.')
        return host=='radiopaedia.org' or host.endswith('.radiopaedia.org')
    for r in rows:
        check(isinstance(r,dict),'Makale kaydı geçersiz')
        fields(r,'target','Radiopaedia')
        via=r.get('via')
        parts=r.get('sections')
        check(isinstance(parts,list) and all(present(x) for x in parts),'Okunan bölümleri belirt')
        check(via in ('live','index','both','provided','none','skipped'),'Erişim yolu eksik')
        check(bool(parts)==(via not in ('none','skipped')),'Metin ile erişim yolu çelişiyor')
        if via=='skipped':
            fields(r,'reason','Araştırma yapılmadı')
            status='unchecked'
        else:
            if via!='provided':
                fields(r,'direct','Doğrudan erişim')
            if parts:
                check(type(r.get('complete')) is bool,'Tamlık kontrolü eksik')
                fields(r,'article updated','Makale kaynağı ve sürümü')
                key=r['article']
                check(key in plan['citations'],'Makale kaynakçada yok')
                url=source(data,key)
                check(rp(url) and urlsplit(url).path.startswith('/articles/'),'Vaka veya PDF ana makale değildir')
                status='full' if r['complete'] else 'partial'
            else:
                check(not r.get('complete') and not r.get('article'),'Metinsiz makale kaynak gösterilemez')
                status='none'
            if status!='full' and via!='provided':
                fields(r,'indexSearch sectionSearch related','Alternatif araştırma eksik')
                if 'reason' in r: fields(r,'reason','Kısıt')
        check(r.get('status',status)==status,'Erişim düzeyi okunan metinle çelişiyor')
        key=r.get('crosscheck')
        if key:
            check(present(key) and key in plan['citations'] and not rp(source(data,key)),'Bağımsız kaynak gerekli')
            fields(r,'comparison','Karşılaştırma sonucu')
        else:
            fields(r,'limitation','Bağımsız doğrulama eksik')
        result.append(dict(r,status=status))
    return result


def audit(base,plan,data,body):
    flags=[]; counts={}; used=set(); panels=set(); previous=set(plan.get('previousImages',[]))
    def target(ok,label):
        if ok:return
        why=plan.get('limits',{}).get(label)
        check(present(why),'Hedef eksik • '+label+' • tamamla veya gerçek engeli belirt')
        flags.append(label+' • '+why)
    mode=plan['mode']
    check(mode in ('full','focused','practice'),'Kapsam türü')
    if mode!='full' or plan.get('cards',True) is False or plan.get('exam',True) is False:
        fields(plan,'requestScope','Kapsam istisnası')
    check(isinstance(plan.get('cards',True),bool) and isinstance(plan.get('exam',True),bool),'Modül seçimi')
    cards,exam=plan.get('cards',True),plan.get('exam',True)
    check(mode!='practice' or cards or exam,'Boş çalışma alanı')
    check(not plan.get('testOnly'),'Test verisi teslim edilemez')
    for a in ('cardArchive','examArchive'):
        state=plan.get(a)
        check(state in ('verified','empty','partial','unavailable','skipped'),'Arşiv durumu eksik • '+a)
        if state in ('partial','unavailable','skipped'):
            fields(plan,a+'Reason','Arşiv')
            flags.append(a+' • '+plan[a+'Reason'])
    counts['cardArchive']=plan['cardArchive'];counts['examArchive']=plan['examArchive']
    if not Image:flags.append('Pillow yok, yalnızca görüntü dosya imzası kontrol edildi')
    if mode!='practice':
        check(present(body),'Ders metni eksik')
        prose=re.sub(r'(?ms)^\x60{3}.*?^\x60{3}[ \t]*$','',body)
        check(not re.search(r'(?im)^\s*(?:\*\*)?[A-E][.)]\s+',prose) or not exam,'Ders içinde ikinci bir sınav olasılığı')
        if mode=='full':
            hs=list(re.finditer(r'(?m)^#{1,2}[ \t]+(\d+)[.)][ \t]+([^\n]+)$',prose))
            check([int(m[1]) for m in hs]==list(range(1,21)),'Başlıklar 1–20 sıralı ve eksiksiz olmalı')
            sections=[prose[m.end():hs[i+1].start() if i<19 else None].strip() for i,m in enumerate(hs)]
            check(len({norm(m[2]) for m in hs})==20,'Tekrarlanan başlık')
            check(len(set(map(norm,sections)))==20 and all(len(norm(s))>=18 and norm(s) not in ('todo','...') for s in sections),'Boş veya yinelenen bölüm')
            check(re.search('rapor',norm(hs[17][2]+sections[17])) and re.search('kaynak|literatür',norm(hs[18][2])),'18. rapor veya 19. kaynak bölümü eksik')
            check(not leak(sections[-1]),'20. bölümde yanıt ipucu')
            counts['sections']=20
        if exam:
            check(not re.search(r'(?i)\b[a-e]\s*[-–—:,]?\s*%\s*\d',prose),'Örnek şıkla güven düzeyi verilmiş')
        if cards or exam:
            check(prose.count('[[RH_WORKSPACE]]')==1 and (mode!='full' or '[[RH_WORKSPACE]]' in sections[-1]),'Tek çalışma alanı işareti gerekli')
        else: check('[[RH_WORKSPACE]]' not in prose,'İstenmeyen çalışma alanı')
        check(not re.search(r'(?im)^\s*\|\s*(?:ön yüz|soru|kart)\s*\|\s*(?:arka yüz|cevap|yanıt)',prose) or not cards,'Açık cevaplı kart tablosu')
        check(plan.get('evidenceReviewed') is True and plan.get('clinicalReviewed') is True,'Kaynak ve klinik değerlendirme eksik')
        for k in plan['citations']: source(data,k)
        check(plan['citations'],'Bilimsel kaynak eksik')
        counts['radiopaedia']=article_access(plan,data)
        for row in counts['radiopaedia']:
            if row['status']=='unchecked':flags.append('Radiopaedia • '+row['reason'])
            if not row.get('crosscheck'):flags.append('Doğrulama • '+row['limitation'])
        check('https://' in prose or 'genui' in prose,'Görünen akademik atıf eksik')
        real=drawings=0
        placed=re.findall(r'!\[[^\]\n]*\]\(([^)\n]+)\)',prose)
        listed=set()
        for x in plan['figures']:
            _,_,h=visual(base,x)
            check(x['file'] in placed and h not in used,'Gömülmeyen veya mükerrer görsel • '+x['file'])
            listed.add(x['file']);used.add(h)
            if x['kind']=='schema':
                check(x.get('labeled') is True,'Şema etiketi eksik')
                drawings+=1
            else:
                check(x['url'] in [source(data,k) for k in plan['citations']],'Figür kaynağı ders kaynaklarında yok')
                names=x['panel'].split('|')
                for p in names:
                    key=(x['url'],norm(p))
                    check(present(p) and key not in panels,'Yinelenen veya boş panel • '+p)
                    panels.add(key)
                real+=len(names)
        check(set(placed)==listed,'Kayıtsız ders görseli')
        counts.update(realPanels=real,schemas=drawings)
        report_assets={x['file']:sha(safe(base,x['file']).read_bytes()) for x in plan['figures']}
        counts['assets']=report_assets
        if mode=='full':
            target(real>=10,'panels');target(drawings>=3,'schemas')
            target('![' in sections[0],'opening');target('![' in sections[11],'differential')
    if not (cards or exam): return counts,flags,None
    fields(data,'title','Çalışma başlığı')
    ids=set(); stems=set(); hist={norm(v) for v in plan.get('previousQuestions',[])}
    def item(x,is_q):
        fields(x,'id q s','Soru veya kart')
        check(x['id'] not in ids,'Yinelenen kimlik')
        ids.add(x['id'])
        url=source(data,x['s'])
        question=norm(x['q'])
        check(question not in stems,'Tekrar eden soru')
        stems.add(question)
        check(not leak(x['q']) and not re.search(r'https?://|!\[',x['q']),'Ön yüzde yanıt veya bağlantı')
        check('img' not in x,'Girdide img yerine visual kullan')
        v=x.get('visual')
        y={k:x[k] for k in ('id','q','s')}
        if v:
            raw,fmt,h=visual(base,v)
            check(h not in used and (h not in previous or plan.get('replay') is True),'Tekrarlanan sınav/kart görseli')
            used.add(h)
            if v['kind']=='real':
                check(v['url']==url,'Soru görsel kaynağı uyuşmuyor')
                check(re.search(r'(?i)fig|şekil|panel|vaka|olgu',data['sources'][x['s']][0]),'Görsel kaynağında figür veya olgu bilgisi yok')
                for p in v['panel'].split('|'):
                    key=(url,norm(p))
                    check(present(p) and key not in panels,'Ders veya sınav paneli tekrar edilmiş')
                    panels.add(key)
            grid=v.get('grid',[1,1])
            check(isinstance(grid,list) and len(grid)==2 and all(type(n) is int and 1<=n<=24 for n in grid),'Geçersiz panel düzeni')
            y.update(grid=grid)
            y.update(img='data:image/'+fmt+';base64,'+base64.b64encode(raw).decode(),kind=v['kind'])
        if not is_q:
            check(type(x.get('old',False)) is bool,'Eski kart işareti')
            fields(x,'a','Kart')
            check(norm(x['a']) not in question,'Ön yüzde kart yanıtı')
            y.update(a=x['a'],old=bool(x.get('old',False)))
            return y
        fields(x,'tag e lesson','Soru')
        check(question not in hist or plan.get('replay') is True,'Eski soru tekrarı')
        opts,k,why=x['o'],x['k'],x['why']
        check(isinstance(opts,list) and 4<=len(opts)<=5 and len(set(map(norm,opts)))==len(opts) and all(present(o) and not leak(o) for o in opts),'Şık sayısı, tekrar veya yanıt işareti')
        check(type(k) is int and 0<=k<len(opts),'Yanıt anahtarı geçersiz')
        check(isinstance(why,list) and len(why)==len(opts) and all(w=='' if j==k else present(w) for j,w in enumerate(why)),'Çeldirici açıklamaları eksik')
        check(norm(opts[k]) not in question or len(norm(opts[k]))<5,'Soru kökünde tam yanıt')
        y.update({a:x[a] for a in ('tag','e','lesson','k','why','o')})
        return y
    result={'title':data['title'],'cards':[],'main':[],'hard':[]}
    if cards:
        deck=data['cards']
        old=sum(bool(c.get('old')) for c in deck)
        check(all(bool(c.get('old'))==(i<old) for i,c in enumerate(deck)),'Önce eski kartlar')
        if mode!='practice':
            check(len(deck)-old==5 and old<=(1 if mode=='focused' else 3),'Kart sayısı yanlış')
        check(deck and (not old or plan['cardArchive'] in ('verified','partial')),'Vade geçmişi doğrulanmamış veya boş kart seti')
        result['cards']=[item(x,False) for x in deck]
        counts.update(oldCards=old,newCards=len(deck)-old)
    if exam:
        check(plan.get('blindReviewed') is True,'Yanıt gizliliği incelemesi eksik')
        check(len(data['main']) in range(5,11) if mode!='practice' else bool(data['main']),'Ana sınav uzunluğu')
        check(len(data['hard'])>len(data['main']),'İleri sınav daha uzun olmalı')
        for key in ('main','hard'):
            group=data[key]
            result[key]=[item(x,True) for x in group]
            r=sum(y.get('kind')=='real' for y in result[key])
            s=sum(y.get('kind')=='schema' for y in result[key])
            counts[key]=dict(real=r,schema=s,text=len(group)-r-s)
            target(r>=min(2,len(group)) and r+s>=math.ceil(len(group)/2),key+'Images')
        n=sum(bool(x.get('priorTopic')) for x in data['main'])
        available=plan['availableTopics']
        check(type(available) is int and available>=0 and (not available or plan['examArchive'] in ('verified','partial') or plan.get('conversationEvidence') is True),'Konu geçmişi doğrulanmadı')
        if not plan.get('newOnly') and not plan.get('replay'):
            total=len(data['main'])
            wanted=2 if total==5 else math.ceil(total*0.25)
            check(min(wanted,available)<=n<=min(available,math.ceil(total*0.4),total//2),'Eski konu dengesi')
        else:
            fields(plan,'requestScope','Sınav kapsamı')
            check(not plan.get('newOnly') or n==0,'Sadece yeni konu istenmiş')
        counts['priorQuestions']=n
    result['sources']={y['s']:data['sources'][y['s']] for k in ('cards','main','hard') for y in result[k]}
    counts['mediaHashes']=sorted(used)
    return counts,flags,result

def build(folder):
    html=start()
    plan=load(folder/'plan.json')
    data=load(folder/'veri.json')
    body=read(folder/'ders.md') if plan['mode']!='practice' else ''
    counts,flags,result=audit(folder,plan,data,body)
    report=dict(version=VERSION,status='partial' if flags else 'checked',counts=counts,limits=flags)
    payload={}
    inline=plan.get('delivery','inline')=='inline'
    check(inline or plan.get('delivery')=='file' and present(plan.get('requestScope')),'Ayrı dosya için açık talep olmalı')
    insert=''
    if result and inline:
        name='radyo-hafiza.html'
        payload[name]=inline_view(result)
        insert='visualize'+json.dumps({'path':str(folder/name)},ensure_ascii=False,separators=(',',':'))+''
    elif result:
        value=json.dumps(result,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
        page=html.replace('__RH_DATA__',value)
        check('__RH_DATA__' not in page and page.count('id="data"')==1,'Şablon üretimi başarısız')
        payload['RadyoHafiza.html']=page
        insert='[RadyoHafiza.html](sandbox:'+(folder/'RadyoHafiza.html').as_posix()+')'
    if body:
        for x in plan['figures']:
            name=x['file']
            check(not re.search(r'[\s()<>]',name),'Görsel yolunu Markdown için sadeleştir')
            body=body.replace(']('+name+')','](sandbox:'+safe(folder,name).as_posix()+')')
        payload['sunum.md']=body.replace('[[RH_WORKSPACE]]',insert)
    if not body:payload['sunum.md']=insert
    report['sha256']={k:sha(v.encode()) for k,v in payload.items()}
    return report,payload

def main():
    if len(sys.argv)==4 and sys.argv[1]=='read':
        start()
        k,part=int(sys.argv[2]),int(sys.argv[3])
        check(1<=k<=len(FILES) and part>=1,'Dosya veya parça sınır dışı')
        doc=read(ROOT/FILES[k-1])
        a=(part-1)*6000
        check(a<len(doc),'Parça yok')
        print(FILES[k-1],part,'/',math.ceil(len(doc)/6000),a,min(a+6000,len(doc)),len(doc))
        print(doc[a:a+6000])
        return
    if sys.argv[1:]==['start']:
        start();print(VERSION,'• Kaynak dosyalar eksiksiz • içerik okuması ve klinik kontrol ayrıca gerekli')
        for i,name in enumerate(FILES,1):print(i,name,math.ceil(len(read(ROOT/name))/6000),'parça')
        return
    check(len(sys.argv)==3 and sys.argv[1] in ('build','verify'),'rh.py start | build KLASÖR | verify KLASÖR')
    folder=Path(sys.argv[2]).resolve()
    report,payload=build(folder)
    payload['kontrol.json']=json.dumps(report,ensure_ascii=False,indent=2)
    for name,content in payload.items():
        p=folder/name
        check(not p.is_symlink(),'Sembolik bağlantıya yazılamaz')
        if sys.argv[1]=='build':p.write_text(content,encoding='utf-8')
        check(read(p)==content,'Üretilen çıktı uyuşmuyor • '+name)
    print(payload['kontrol.json'])
if __name__=='__main__':
    try:main()
    except (ValueError,KeyError,IndexError,TypeError,AttributeError,OSError,OverflowError) as exc:
        sys.exit('DUR • Önceki çıktı varsa kullanma • '+str(exc))
