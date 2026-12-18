# RadyoHafıza

Türkçe, uzmanlık düzeyinde radyoloji eğitimi ve adaptif hafıza eklentisi. Bir hastalık adı, radyolojik sign, sekans, sınıflama ya da Radiopaedia veya başka bir makale bağlantısı gönderdiğinizde desteklenen platform, açıkça kısa veya dar kapsam istemediğiniz sürece konuyu 20 ayrı numaralı ana başlıklı kapsamlı bir derse dönüştürür. Ayırıcı tanı ve karşılaştırma istekleri de aynı kapsamdadır. Ders; kaynak doğrulamalı araştırma, gerçek radyolojik görüntüler, etiketli öğretici şemalar, ayırıcı tanı, raporlama ipuçları ve vaka temelli sınavlar içerir. Ardından Anki–Mochi tarzı kompakt kartlarla aralıklı tekrar sunar.

*English summary: RadyoHafıza is a Turkish-language radiology teaching plugin for residents. Send a disease name, sign, sequence, classification or article link and Claude builds a full lesson with verified real images, labelled diagrams, differential diagnosis, case quizzes and spaced-repetition flashcards kept in the user's own private archive.*

V3.3.2: Tam 20 başlık, altı aşamalı kanıt ve teslim denetimi. Sohbet içi çalışma alanı veya tek kart/tek soru sohbet akışı; erişim ve doğrulama sınırları açıkça bildirilir.

V3.2.8: Görüntü yorumlamaya uygun sınavlarda yeni görüntüler hedeflenir. Geçmiş konuların bağımsız envanteri, önceki sorular ve gerçek sınav yanlışları karma sınavı yönlendirir; kartların öz değerlendirmeleri ve vadeleri sınav seçimini etkilemez.

## Beceriler

- **radyohafiza-egitimi**: Ana ders, vaka sınavı, kartlar ve aralıklı tekrar.
- **radyohafiza-gorsel**: Ana beceriyle birlikte çalışan görsel eğitim protokolü (gerçek görüntüler ve özgün öğretici görseller).

## Kurulum

Özel kataloglara izin veren Claude hesaplarında Customize → Plugins bölümünden malimalid/Radyohafiza kataloğunu ekleyip RadyoHafıza’yı etkinleştirin. Claude Code için aşağıdaki komutları kullanın.

```
/plugin marketplace add malimalid/Radyohafiza
/plugin install radyohafiza@radyohafiza-market
```

## Kullanım örneği

- "Glioblastoma: tam uzmanlık dersi ve görsel ayırıcı tanı."
- "Bana beyin MR vaka sınavı yap."
- "Tekrar zamanı gelen kartlarımı sor."

## Eklentinin yaptığı her şey

- **Web araması ve sayfa okuma:** Ders hazırlarken Claude'un kendi arama araçlarıyla Radiopaedia, RadioGraphics, AJR, AJNR, PubMed gibi herkese açık kaynakları arar ve okur. Kullanıcının bilgisi bu aramalara eklenmez.
- **Kişisel tekrar arşivi:** Gerekli izinler ve araçlar varsa ilk eğitim kullanımında, kullanıcının kendi Claude hesabında yalnızca ona görünen "RadyoHafıza Merkezi Tekrar Arşivi" adlı özel bir artifact sayfası ve veritabanı bulur veya oluşturur. Kartlar ve tekrar tarihleri ayrı koleksiyonda, eğitim konusu envanteri, sunulan soru/görsel dizini ve kullanıcının kaydetmeyi seçtiği gerçek sınav sonuçları bağımsız koleksiyonlarda tutulur. ChatGPT'de kullanıcı yetkili ayrı özel Page kullanılır. Başka bir kullanıcının veya geliştiricinin arşivine erişilmez; veriler GitHub'a ya da üçüncü bir sunucuya gönderilmez. Arşiv araçları yoksa ders kayıt yapılmadan sohbet içinde sürer.
- **Arşiv sayfası yazı tipi:** Arşiv sayfası görünüm için Google Fonts'tan (fonts.googleapis.com) IBM Plex yazı tipini yükler. Bu istek arşiv içeriği taşımaz.
- **İsteğe bağlı Google Sheets yedeği:** Yalnızca kullanıcı açıkça isterse ve Google Drive bağlantısı zaten kuruluysa, kartların kullanıcının kendi Sheets dosyasına tek yönlü yedeği alınır.
- Eklenti kod çalıştıran hook, MCP sunucusu, betik veya otomatik güncelleyici içermez; beceri metinleri, arşiv sayfası ve isteğe bağlı ders sonu çalışma ekranı şablonlarından oluşur. Çalışma ekranı kendiliğinden kalıcı kayıt yapmaz.

## Gizlilik ve tıbbi kapsam

Eğitim amaçlıdır; klinik karar, tanı veya uzman değerlendirmesinin yerini tutmaz. Hasta kimliği ve kişisel sağlık bilgisi arşive kaydedilmez; görüntü paylaşırken kimlik bilgilerini kaldırın. Görseller ve kaynaklar özgün yayıncılarının erişim ve telif koşullarına tabidir ve bağlantılarıyla gösterilir.

## Lisans

Ücretsiz kişisel ve eğitim amaçlı kullanım. Ayrıntılar için [LICENSE](LICENSE) dosyasına bakın. Gizlilik: [PRIVACY.md](PRIVACY.md). Destek ve geri bildirim: https://github.com/malimalid/Radyohafiza/issues

Kaynak ve sürüm geçmişi: https://github.com/malimalid/Radyohafiza

## Çalışma alanı ve denetim

Sınav seçimi kilitlenir. Gerekçe ve kaynak yanıt verildikten sonra açılır. Kartlar çevrilene kadar yanıt gizlidir. Kullanıcı ayrıca isterse bağımsız HTML üretilebilir. Sonuç gösterimi kişisel arşive otomatik kayıt anlamına gelmez.

Paket dizininde Python 3 ile denetim ve test komutları aşağıdadır. Pillow görüntü çözümleme ve gerektiğinde sıkıştırma sağlar. İstemci betiği kendi başına başlatmaz. Kullanılan asistanın yerel araç desteği gerekir.

```sh
python3 -B skills/radyohafiza-egitimi/scripts/rh.py start
python3 -B skills/radyohafiza-egitimi/scripts/test_rh.py
```

## Radiopaedia araştırması

Yeni tam ve odaklı derslerde okunan metnin kapsamı, erişim yolu ve bağımsız doğrulama ayrı kaydedilir. Önceki planları yeniden üretirken uygulama kılavuzundaki radiopaedia dizisini gerçek araştırma sonuçlarıyla doldurun. Denetleyici kendisi internete bağlanmaz.
