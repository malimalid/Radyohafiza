# RadyoHafıza 3.3.2 • Yerel denetim ve sohbet içi gösterim

Kurulu paketin scripts/rh.py aracını kullan. Betik otomatik tetiklenmez. Yeni ders veya yeni çalışma üretiminde başlatmayı, denetimi ve teslimi asistan yürütür. Kullanıcıya dosya hazırlatma. Yetkili bir yürütme ortamı yoksa elle denetle ve otomatik kontrolü yaptığını söyleme. Salt yönetim ve test isteğinde eğitim geçmişine yazma. Dosyalar bulut okuyucusundaysa aynı paketin aşağıdaki metinlerini eksiksiz, göreli yolları koruyarak geçici çalışma dizinine al. Her başlatmada dosya bütünlüğünü kontrol et. Eksik parçalar için sayfalama yap.

- skills/radyohafiza-egitimi/references/baslat.md
- skills/radyohafiza-egitimi/SKILL.md
- skills/radyohafiza-gorsel/SKILL.md
- skills/radyohafiza-egitimi/references/calisma-ekrani.md
- skills/radyohafiza-egitimi/references/geri-bildirim.md
- skills/radyohafiza-egitimi/references/pencere.html
- skills/radyohafiza-egitimi/scripts/rh.py

1. python -B skills/radyohafiza-egitimi/scripts/rh.py start ile sürüm ve bütünlüğü doğrula. Numaralı uzun metinleri gerekirse rh.py read DOSYA_NO PARÇA_NO ile son parçaya kadar al. Özet kontrolü okumanın yerine geçmez.
2. İzinli iki arşivi ayrı değerlendir. Gerçek kaynak incelemesini, hasta kimliği içermeyen görselleri ve denetlenen çalışma verilerini oturuma özel boş klasörde hazırla. Kalıcı arşivleri paket dışında tut. Önceki kurulumun gizlilik kuralları geçerlidir.
3. python -B skills/radyohafiza-egitimi/scripts/rh.py build KLASÖR ve aynı yolla verify KLASÖR çalıştır. Hataları gider, eski dosyayı kullanma. kontrol.json içindeki partial nedenlerini değerlendir. Bilimsel doğruluk, görüntü ve yanıt sızıntısını ayrıca incele. Otomatik testler için python -B skills/radyohafiza-egitimi/scripts/test_rh.py çalıştır.
4. Varsayılan delivery değeri inline. sunum.md içindeki çalışma alanını desteklenen sohbet içi görselleştirme aracıyla bir kez doğrudan yanıtın içinde göster. Gömülü çıktı radyo-hafiza.html yanıt parçasıdır. İndirme bağlantısı verme. Sahip platformda görselleştirme yönergelerini uygula. Desteklemeyen ortamda ham referans yazma. Eşdeğer yerleşik pencere varsa onu kullan, yoksa sohbet içinde tek soru veya kapalı kartla sürdür. Kullanıcı açıkça dosya isterse delivery alanına file ve requestScope alanına isteği koy. Gerekmedikçe kişisel kayıtları dışa aktarma.
5. visual içindeki isteğe bağlı grid değeri eş hücreli görüntüler için [sütun,satır] şeklindedir. Düzensiz figürde varsayılan [1,1] kullan. Küçültme gerekiyorsa eğitim amaçlı görüntünün okunabilirliğini doğrula. Pillow varsa büyük dosyalar aynı piksel boyutunda WebP biçimine sıkıştırılabilir. Her sorunun esas bulgusunu dönüşümden sonra kontrol et. Pencere 1 MB altına inmezse önce uygun çözünürlüğü seç, gerekirse sohbet akışına geç. Şablon kaynağı references/pencere.html dosyasıdır. Metin ve görseller yereldir. Gösterim öncesi görsellerin açılmasını, yanıt kilidini ve sonuçları dene.
6. Arşivlere yalnızca izinli kayıtları yaz ve tekrar oku. Kullanıcı tarafından aktarılmış sonuçları, kimliği, doğru seçeneği ve olayı doğrulamadan puanlama. Geliştirme testlerini kaydetme. Aynı kullanıcı verisini farklı platformlar arasında taşıma.

## Girdiler

Tüm dosyalar UTF-8. 'ders.md' son yanıtın asıl metnidir. Ana başlıkları '## 1. …' ile '## 20. …' arasında numarala. Alt başlıklarda ### kullan. Tam derste 18 rapor, 19 kaynaklar, 20 aktif hatırlama yeridir. Çalışma istenirse son bölüme yalnızca bir [[RH_WORKSPACE]] yerleştir. Kaynakları görünür atıflarla ver. Görselleri ![Nötr tanım](gorseller/01.png) biçiminde ekle. Sınavı ders sonunda tekrar yazma. Ders ve görsellerin son konumlarını doğrula.

### Makale araştırma kaydı

full ve focused için plan.json içinde radiopaedia dizisine her hedef için bir nesne ekle. practice muaf. Değerleri gerçekleşen incelemeye göre yaz. Betik tarama yapmaz, kayıtların tutarlılığını kontrol eder. Araştırma notlarını yanıta dökme.

- target başlık veya adres, direct doğrudan deneme sonucu, sections yalnızca fiilen okunan bölümlerin adları. via alanı live, index, both, provided (kullanıcının verdiği metin), none (araştırıldı ama metin yok) veya skipped (araştırma yapılmadı, reason zorunlu). Son iki durumda sections boş liste, article yok. Sadece bağlantı verilmesi provided sayılmaz.
- Metin varsa article, citations içinde yer alan özgün Radiopaedia makalesinin kaynak anahtarıdır. updated doğrulanmış revizyon tarihi veya unknown, complete yalnızca tüm temel bölümler okunduysa true. Eksik metin veya sonuçsuz araştırmada indexSearch, sectionSearch ve related alanlarına sorgu ve sonuçları kısa metin olarak kaydet. Kullanıcı kısıtı varsa nedenini belirt. Uydurma kayıt ekleme.
- crosscheck bağımsız güncel kaynağın citations anahtarı, comparison karşılaştırılan iddia ve sonuçtur. Bağımsız doğrulama mümkün değilse limitation alanında açıkla ve doğrulanmamış iddiayı kullanma. Betik status değerini full, partial, none olarak hesaplar. unchecked araştırmanın yapılmadığını gösterir.

'plan.json' örnek yapısı aşağıdadır. Değerleri gerçekten doğruladığın durumlara göre doldur. false ile başlayan denetim işaretlerini ancak karşılık gelen çalışma tamamlandığında true yap.

```json
{"mode":"full","radiopaedia":[],"cards":true,"exam":true,"clinicalReviewed":false,"evidenceReviewed":false,"blindReviewed":false,"cardArchive":"unavailable","cardArchiveReason":"","examArchive":"unavailable","examArchiveReason":"","availableTopics":0,"previousQuestions":[],"previousImages":[],"citations":[],"figures":[],"limits":{}}
```

- mode full varsayılan, focused açık kısa veya belirli alt bölüm, practice salt kart veya sınavdır. practice için ders.md gerekmiyor. Kısıt, sadece ders, sadece kart, sadece yeni konu (newOnly) veya açık tekrar (replay) durumunda requestScope alanına kısa kapsam gerekçesi yaz. Salt ders için cards ve exam false. Salt kart veya sınavda diğerini false yap. Kullanıcının istediği farklı özel sınav akışı sabit formata uymuyorsa tercihi uygula, hangi kontrolün uygulanamadığını bildir.
- cardArchive ve examArchive birbirinden bağımsız verified, empty, partial, unavailable veya skipped alır. Son üçünde ilgili Reason zorunlu. availableTopics kullanılabilir eski sınav konusu sayısıdır. Sadece mevcut konuşmadaki doğrulanmış geçmiş varsa conversationEvidence true. previousQuestions eski soru kökleri, previousImages erişilebilir görsellerin küçük harfle SHA-256 özetleridir. Ham geçmişi içeren özel dosyaları dağıtma. Dosya özeti aynı görüntünün kırpılmış ya da yeniden kodlanmış halini saptayamaz. Vaka, DOI, figür, panel ve konu benzerliğini ayrıca incele. Eski konudan yeni soru yaz, kart notları soru seçimine girmesin.
- citations, veri.json içindeki gerçekten incelenen kaynak anahtarlarıdır. figures her ayrı görüntü dosyası için tek kayıt içerir. Örnek gerçek kayıt {"file":"gorseller/01.png","kind":"real","url":"https://example.org/article","panel":"Fig 2a|Fig 2b","modality":"MR T2","plane":"aksiyel ve sagittal","finding":"İki panelin ayrı bulguları","checked":false}. Gerçek URL'yi kaynakla birebir eşleştir. '|' sadece aynı figürde doğruladığın bağımsız panelleri ayırır. Özgün çizim için {"file":"gorseller/02.png","kind":"schema","finding":"Anatomik karşılaştırma","checked":false,"labeled":false}. Öğretici şema etiketini metinde gördükten sonra labeled true. PNG/JPEG kullan. Her birini görsel olarak aç. Aynı dosyayı ayrı gösterimlerle yeni panel sayma.
- limits alanı yalnızca gerekçeli hedef istisnaları içindir. panels (10–16 gerçek panel hedefi), schemas (3–5 özgün çizim hedefi), opening, differential, mainImages ve hardImages anahtarlarını gerektiğinde somut gerekçeyle doldur. Gerçek panel, şema ve metin soruları ayrı sayılır. Uygun yeni görüntü eksikliğinde önce alternatif yayın, sonra etiketli özgün şema, sonra metin sorusu düşün. Erişim ve bilimsel uygunluk gerekçesi olmadan hedefi atlama.

'veri.json' şeması radyohafiza-egitimi/references/calisma-ekrani.md içindeki title, sources, cards, main, hard alanlarını kullanır. Betikteki farklar şunlardır.

- Doğrudan img verme. Soruya veya karta gerekiyorsa visual anahtarıyla yukarıdaki tek görsel kaydını ekle. Üretici dosyayı gömer. Gerçek soru görselinde s ile gösterilen kısa atıf figür, şekil veya olgu numarasını içersin. Seçeneklere doğru cevap işareti koyma. why dizisinde doğru indeks boş dize, diğerlerinde kısa hata açıklaması yer alır. Her soru ve kartın id değeri benzersiz olmalı. Sınavda eski konudan üretilen yeni soruya priorTopic alanı ekle. Kartta old yalnızca gerçek vadesi gelen kayıttır.
- Sınavda 5–10 ana soru ve daha uzun, farklı bir ileri set hazırla. Beş sorunun ikisi yeterli geçmiş varsa eski konudur. Gerçek ve sentetik ayrımını koru. Kart olmadan yalnızca sınav, sınav olmadan yalnızca kart kullanılabilir. Cevabı tahmin ettiren şık uzunluğunu, tanıyı yazan görüntüyü, mesleki düzeyi ve tıbbi tek doğruyu elle denetle. Kullanıcının görmediği veya yanıtlamadığı içeriği öğrenilmiş sayma.


Bakım sırasında değişen metinlerin SHA-256 değerlerini sürümle beraber, inceleme sonrasında güncelle. Çalışma esnasında bütünlük değerlerini değiştirme.
