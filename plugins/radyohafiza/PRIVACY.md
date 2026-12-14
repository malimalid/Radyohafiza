# RadyoHafıza Gizlilik Politikası

Son güncelleme: 14 Aralık 2026

RadyoHafıza, Claude için hazırlanmış bir eğitim eklentisidir. Eklentinin kendi sunucusu yoktur; geliştirici hiçbir kullanıcı verisini toplamaz, görmez veya saklamaz.

## Hangi veriler, nerede tutulur

- **Kişisel tekrar arşivi:** Eklenti ilk eğitim kullanımında, kullanıcının kendi Claude hesabında yalnızca ona görünen özel bir artifact sayfası ve veritabanı oluşturur. Burada öğrenme kartları (soru, cevap, kaynak bağlantısı) ve tekrar tarihleri ile bunlardan bağımsız olarak eğitim konu başlıkları, sunulan soru/görsel kaynaklarının ayırt edici bilgileri ve kullanıcının kaydetmeyi seçtiği gerçek sınav sonuçları (cevap, doğruluk, varsa bildirilen güven) tutulur. ChatGPT'de kullanıcı tarafından yetkilendirilen ayrı özel Page'lerde tutulabilir. Bu veriler Anthropic'in altyapısında, kullanıcının hesabında kalır; geliştiriciye, GitHub'a veya üçüncü bir tarafa gönderilmez. Başka bir kullanıcı bu arşive erişemez.
- **Web araması:** Ders hazırlarken Claude'un kendi arama araçlarıyla herkese açık radyoloji kaynakları (Radiopaedia, RadioGraphics, AJR, PubMed vb.) aranır ve okunur. Bu aramalara kullanıcının kişisel bilgisi eklenmez.
- **Yazı tipi:** Arşiv sayfası açıldığında görünüm için Google Fonts'tan (fonts.googleapis.com) yazı tipi yüklenir. Bu istek arşiv içeriği taşımaz; Google'ın kendi gizlilik koşulları geçerlidir.
- **İsteğe bağlı Google Sheets yedeği:** Yalnızca kullanıcı açıkça isterse ve Google Drive bağlantısını kendisi kurduysa, kartların kullanıcının kendi Google Sheets dosyasına yedeği alınır.

## Sağlık verisi

Arşive hasta kimliği, kişisel sağlık bilgisi veya ham sohbet metni kaydedilmez. Kullanıcılardan görüntü paylaşırken hasta kimlik bilgilerini kaldırmaları beklenir.

## Silme

Kullanıcı arşivini dilediği zaman Claude'daki artifact listesinden silebilir. Eklentiyi kaldırmak arşivi otomatik silmez.

## İletişim

Sorular için: https://github.com/malimalid/Radyohafiza/issues
