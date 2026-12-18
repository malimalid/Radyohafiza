"""Yerel birim testleri. Sentetik veriler sadece geçici klasörde kullanılır."""
import json,struct,tempfile,unittest,zlib
from pathlib import Path
import rh
def png(i):
    def chunk(k,b):
        return struct.pack('>I',len(b))+k+b+struct.pack('>I',zlib.crc32(k+b))
    return (b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',2,2,8,2,0,0,0))
            +chunk(b'IDAT',zlib.compress((b'\0'+bytes([i,23,92])*2)*2))+chunk(b'IEND',b''))
class Cases(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup);self.base=Path(t.name)
        url='https://example.org/fixture'
        def fig(i):
            name=f'im{i}.png';(self.base/name).write_bytes(png(i))
            return dict(file=name,kind='schema' if i in (2,3,4) else 'real',labeled=True,
                checked=True,url=url,panel=str(i),modality='test',plane='test',finding='test')
        figures=[fig(i) for i in range(5)]
        for i in range(2):figures[i]['panel']='|'.join(f'{i}x{j}' for j in range(5))
        self.p=dict(mode='full',evidenceReviewed=True,clinicalReviewed=True,blindReviewed=True,
                    figures=figures,cardArchive='empty',examArchive='empty',availableTopics=0,citations=['s'])
        self.p['radiopaedia']=[dict(target='Test',via='none',sections=[],direct='Test',indexSearch='Test',
                                    sectionSearch='Test',related='Test',crosscheck='s',comparison='Test')]
        def q(i):
            x=dict(id=f'Q{i}',s='s',q=f'Test maddesi {i}',o=['Bir','İki','Üç','Dört'],k=1,
                why=['a','','c','d'],tag='test',lesson='test',e='test')
            if i not in [8,9,13,14,15]:x['visual']=fig(i)
            return x
        self.d=dict(title='Test',sources={'s':['Test fig. 1',url]},
            cards=[dict(id=f'C{i}',q=f'Kart {i}',a='Gizli metin',s='s') for i in range(5)],
            main=[q(i) for i in range(5,10)],hard=[q(i) for i in range(10,16)])
        self.body='\n'.join(f'## {i}. Konu {i}\nYalnız deneme amaçlı bölüm {i}.'+
            {1:'\n![a](im0.png)',4:'\n![b](im2.png)\n![c](im3.png)\n![d](im4.png)',
             12:'\n![e](im1.png)',18:' Rapor',19:' https://example.org/fixture',20:' [[RH_WORKSPACE]]'}.get(i,'') for i in range(1,21)).replace('19. Konu','19. Kaynaklar')
    def runcheck(self):return rh.audit(self.base,self.p,self.d,self.body)
    def fails(self,msg):
        with self.assertRaisesRegex(ValueError,msg):self.runcheck()
    def record(self,**changes):
        self.d['sources']['rp']=['Test','https://radiopaedia.org/articles/example']
        self.p['citations'].append('rp')
        r=dict(target='Test',via='index',sections=['MRI'],complete=False,article='rp',updated='unknown',
               direct='blocked',indexSearch='title',sectionSearch='MRI',related='case',crosscheck='s',comparison='test')
        r.update(changes)
        self.p['radiopaedia']=[r]
        return rh.article_access(self.p,self.d)[0]['status']
    def test_index_partial(self):self.assertEqual(self.record(),'partial')
    def test_index_full(self):self.assertEqual(self.record(complete=True),'full')
    def test_live_partial(self):self.assertEqual(self.record(via='live'),'partial')
    def test_access_conflict(self):
        with self.assertRaisesRegex(ValueError,'çelişiyor'):self.record(status='none')
    def test_no_text(self):
        self.assertEqual(self.record(via='none',sections=[],article=None),'none')
    def test_section_search(self):
        with self.assertRaisesRegex(ValueError,'Alternatif'):self.record(sectionSearch='')
    def test_case_is_not_article(self):
        self.record()
        self.d['sources']['rp'][1]='https://radiopaedia.org/cases/example'
        self.fails('Vaka veya PDF')
    def test_independent(self):
        with self.assertRaisesRegex(ValueError,'Bağımsız'):self.record(crosscheck='rp')
    def test_no_research(self):
        self.p['radiopaedia'][0].update(via='skipped',reason='Test')
        self.assertEqual(self.runcheck()[0]['radiopaedia'][0]['status'],'unchecked')
    def test_missing_record(self):
        del self.p['radiopaedia']
        self.fails('araştırma kaydı')

    def test_integrity(self):
        self.assertIn('__RH_DATA__',rh.start())
        k=rh.FILES[1];old=rh.HASHES[k]
        try:
            rh.HASHES[k]='bad'
            with self.assertRaisesRegex(ValueError,'Eksik'):rh.start()
        finally:rh.HASHES[k]=old
    def test_full(self):
        c,f,d=self.runcheck()
        self.assertEqual((c['sections'],c['realPanels'],c['schemas'],c['main']['real'],f),(20,10,3,3,[]))
        self.assertNotIn('visual',d['main'][0])
    def test_headers(self):
        self.body=self.body.replace('## 8.','## 9.');self.fails('Başlıklar')
    def test_link_only(self):
        self.body=self.body.replace('![a]','[a]');self.fails('Gömülmeyen')
    def test_panel_count(self):
        self.p['figures'][1]['panel']='0x0';self.fails('Yinelenen')
    def test_missing_image(self):
        (self.base/'im0.png').unlink();self.fails('Yerel dosya')
    def test_bad_image(self):
        (self.base/'im0.png').write_bytes(b'html');self.fails('Bozuk')
    def test_reused_media(self):
        self.d['main'][1]['visual']=self.d['main'][0]['visual'];self.fails('Tekrarlanan')
    def test_wrong_source(self):
        self.d['main'][0]['visual']['url']='https://example.org/other';self.fails('uyuşmuyor')
    def test_counts(self):
        self.d['cards'].pop();self.fails('Kart sayısı')
    def test_old_cards(self):
        self.p['cardArchive']='verified'
        for i in range(3):self.d['cards'].insert(0,dict(id='old'+str(i),q='Eski '+str(i),s='s',a='Gizli',old=True))
        self.assertEqual(self.runcheck()[0]['oldCards'],3)
        self.d['cards'].insert(0,self.d['cards'][0]);self.fails('Kart sayısı')
    def test_leak(self):
        self.body+='\nÖrneğin B – %80';self.fails('ipucu')
    def test_hint(self):
        self.d['main'][0]['o'][1]+=' ✅';self.fails('Şık')
    def test_cardleak(self):
        self.body+='\n| Ön yüz | Arka yüz |';self.fails('Açık')
    def test_repeat(self):
        self.d['hard'][0]['q']=self.d['main'][1]['q'];self.fails('Tekrar eden')
    def test_duplicate_ui(self):
        self.body+='\n[[RH_WORKSPACE]]';self.fails('Tek çalışma')
    def test_bad_key(self):
        self.d['main'][0]['k']=5;self.fails('anahtarı')
    def test_partial(self):
        self.p['cardArchive']='unavailable';self.p['cardArchiveReason']='Test'
        self.assertEqual(len(self.runcheck()[1]),1)
    def test_short(self):
        self.p.update(mode='focused',requestScope='Yalnız ayrım')
        self.body=self.body.replace('## 9.','Alt bilgi')
        self.runcheck()
    def test_missing_visual(self):
        del self.d['main'][0]['visual'];self.fails('mainImages')
        self.p['limits']={'mainImages':'Test kapsamı'}
        self.assertEqual(len(self.runcheck()[1]),1)
    def test_quiz_only(self):
        self.p.update(mode='practice',requestScope='Sınav',cards=False)
        self.assertFalse(self.runcheck()[2]['cards'])
    def test_history(self):
        self.p.update(examArchive='verified',availableTopics=2)
        self.fails('konu dengesi')
        for i in range(2):self.d['main'][i]['priorTopic']='Konu '+str(i)
        self.runcheck()
    def test_lecture_only(self):
        self.p.update(requestScope='Ders',cards=False,exam=False)
        self.body=self.body.replace('[[RH_WORKSPACE]]','');self.assertIsNone(self.runcheck()[2])
    def test_card_only(self):
        self.p.update(mode='practice',requestScope='Kart',exam=False)
        self.assertFalse(self.runcheck()[2]['main'])
    def test_build_and_verify(self):
        (self.base/'plan.json').write_text(json.dumps(self.p))
        (self.base/'ders.md').write_text(self.body)
        (self.base/'veri.json').write_text(json.dumps(self.d))
        report,out=rh.build(self.base)
        self.assertEqual(report['status'],'checked')
        self.assertIn('sandbox:',out['sunum.md'])
        self.assertNotIn('[[RH_WORKSPACE]]',out['sunum.md'])
        self.assertNotIn('__RH_DATA__',out['radyo-hafiza.html'])
        self.assertIn('data:image/png;base64,',out['radyo-hafiza.html'])
        self.assertNotIn('cardArchive',out['radyo-hafiza.html'])
    def test_cards_not_history(self):
        self.p.update(cardArchive='verified',availableTopics=2)
        self.fails('Konu geçmişi')
    def test_media_history(self):
        self.p['previousImages']=[rh.sha(png(5))]
        self.fails('Tekrarlanan')
    def test_visible_source(self):
        self.body=self.body.replace('https://','')
        self.fails('akademik')
    def test_scope(self):
        self.p['mode']='focused'
        self.fails('Kapsam')
    def test_hint_possessive(self):
        self.body+=' Yanıtım B, güvenim yüksek';self.fails('ipucu')
    def test_hint_direction(self):
        self.body+=' B şıkkını işaretle';self.fails('ipucu')
    def test_hint_example(self):
        self.body+=' Cevabını B şeklinde yaz';self.fails('ipucu')
    def test_bad_grid(self):
        self.d['main'][0]['visual']['grid']=[0,2];self.fails('panel düzeni')
    def test_embedded(self):
        self.d['title']='Test < &amp; çıktı'
        _,_,d=self.runcheck()
        v=rh.inline_view(d)
        self.assertIn('rh-study',v)
        self.assertNotIn('&amp; çıktı',v)
        self.assertNotIn('<html',v)
    def test_output_modes(self):
        (self.base/'ders.md').write_text(self.body)
        (self.base/'veri.json').write_text(json.dumps(self.d))
        (self.base/'plan.json').write_text(json.dumps(self.p))
        _,out=rh.build(self.base)
        self.assertIn('visualize',out['sunum.md'])
        self.assertNotIn('[RadyoHafiza.html]',out['sunum.md'])
        self.p.update(delivery='file',requestScope='HTML dosyası')
        (self.base/'plan.json').write_text(json.dumps(self.p))
        _,out=rh.build(self.base)
        self.assertIn('[RadyoHafiza.html]',out['sunum.md'])
    def test_gate(self):
        self.p['clinicalReviewed']=False;self.fails('klinik')
if __name__=='__main__':unittest.main()
