# RadyoHafıza

**Sürüm 3.3.2** — Türkçe uzmanlık düzeyinde radyoloji eğitimi ve adaptif hafıza sistemi. GitHub üzerinden ücretsiz indirme. Yapay zekâ platformlarının kendi kullanım koşulları ve ücretleri ayrıca geçerlidir.

## Özellikler
- Hastalık, makale, ayırıcı tanı, sign, sekans ve karşılaştırmada varsayılan tam 20 ayrı numaralı başlık; yalnız açık kısa/dar kapsam isteğinde odaklı ders.
- Altı aşamalı uygulama protokolü: kapsam, akademik araştırma, özgün panel doğrulama, bilimsel ders, kart/sınav ve arşiv/teslim kontrolü. Kaynak ve görsel erişimi başarısızsa sınırlar açıklanır.
- Doğrulanmış gerçek radyolojik örnekler ve etiketli öğretici şemalar (platform araçları elverdiğinde).
- Vaka sınavları, raporlama, Anki–Mochi tarzı adaptif kartlar ve aralıklı tekrar. Kartlar ve sınavlar desteklenen sohbetlerde yanıt içindeki tek pencerede açılır. Diğer ortamlarda tek kart veya tek soru kullanılır.
- Yeni görüntülü karma sınavlar: yaklaşık %25–40 geçmiş eğitim konusu; gerçek sınav yanlışlarına öncelik. Konu/sınav kayıtları ve kart tekrarları birbirinden bağımsızdır.
- Her kullanıcıya ait ayrı, özel öğrenme arşivi: Claude'da gerekli artifact ve veritabanı araçları erişilebiliyorsa ilk eğitim kullanımında kullanıcının kendi hesabında bulunur veya oluşturulur; ChatGPT'de kullanıcının izin verdiği özel Page veya desteklenen kişisel depolama kullanılır. Arşiv erişimi yoksa sohbet içi çalışma.

## İndirme
[GitHub Releases](https://github.com/malimalid/Radyohafiza/releases) — yayımlanmış sabit sürümler için. [En güncel kaynak ZIP'i](https://github.com/malimalid/Radyohafiza/archive/refs/heads/main.zip) — değişebilen main dalının anlık kopyasıdır, sabit sürüm paketi değildir. GitHub hesabı gerekmez. Arşiv içinde eklenti `plugins/radyohafiza/` klasöründedir.

## Claude (web, masaüstü, Cowork)
Bu yol, özel marketplace eklemeyi destekleyen ve buna izin verilen hesaplar içindir. Kurumsal hesaplarda yönetici izinleri ve marketplace politikaları geçerlidir.

1. **Customize → Plugins** bölümünde marketplace ekleme seçeneği varsa aç; GitHub deposu olarak `malimalid/Radyohafiza` (veya depo URL'si) gir.
2. Listeden **RadyoHafıza**'yı (teknik adı `radyohafiza`) ekle ve etkinleştir. Beceri seçicisinde `radyohafiza-egitimi` ve `radyohafiza-gorsel` becerilerini kullan veya doğal dille eğitim iste.
3. Marketplace'te **Sync automatically** seçeneği varsa ve yetkin varsa etkinleştir; aksi halde mevcut elle yenileme seçeneğini kullan veya yöneticine başvur.

İlk eğitim kullanımında gerekli artifact ve veritabanı araçları erişilebiliyorsa Claude, hesabındaki özel "RadyoHafıza Merkezi Tekrar Arşivi"ni bulur veya güvenli biçimde oluşturur. Erişim yoksa veya arşiv kimliği doğrulanamıyorsa ders kalıcı kayıt olmadan devam eder.

## Claude Code
Claude Code oturumunda sırayla:

```
/plugin marketplace add malimalid/Radyohafiza
/plugin install radyohafiza@radyohafiza-market
```

Beceri çağırma örnekleri: `/radyohafiza:radyohafiza-egitimi` ve `/radyohafiza:radyohafiza-gorsel`.

Otomatik güncelleme için `/plugin` → Marketplaces → radyohafiza-market → Enable auto-update. Üçüncü taraf kataloglarda varsayılan olarak kapalı olabilir. Gerekirse `/reload-plugins` veya yeni oturum. Kişisel arşiv Claude'un artifact araçlarına erişebildiği ortamlarda çalışır; erişilemeyen yerde eklenti bunu bildirir ve dersi kayıt olmadan sürdürür. Bu depo resmî Claude dizininde onaylanmış değildir.

## ChatGPT / Codex
Desteklenen Codex CLI ile kataloğu ekleyin:

```sh
codex plugin marketplace add malimalid/Radyohafiza
```

Ardından ChatGPT masaüstü uygulamasındaki Plugins Directory'de kataloğu seçip eklentiyi kurun. Yerel katalog yenilemesi: `codex plugin marketplace upgrade radyohafiza-market` ve gerektiğinde uygulamayı yeniden başlatın. Desteklenen çalışma alanı yöneticileri GitHub marketplace içe aktarma ve senkronizasyon seçeneklerini kullanabilir. Bireysel ChatGPT web/mobil hesabında GitHub'dan otomatik kurulum ve güncelleme garanti edilmez. Resmî Plugins Directory yayını ayrı inceleme gerektirir. Kurulumdan sonra becerileri seçiciden `radyohafiza-egitimi` ve `radyohafiza-gorsel` adlarıyla çağırabilir veya doğal dille tam uzmanlık dersi isteyebilirsin.

### Codex CLI

Katalog eklendikten sonra aşağıdaki komutlarla eklentiyi kurup durumunu kontrol edin.

```sh
codex plugin add radyohafiza@radyohafiza-market
codex plugin list --marketplace radyohafiza-market --json
```

Git kataloğunu yeniledikten sonra eski sürüm görünüyorsa kurulum komutunu yeniden çalıştırıp yeni oturum açın.

## Güncellemeler

GitHub Actions, main dalında VERSION değiştiğinde paket bilgilerini denetleyip yeni etiketi ve GitHub Release kaydını oluşturur. Üç manifest, README, beceri başlıkları ve CHANGELOG aynı değişiklikte güncellenmelidir. Bilimsel ve görsel protokol numaraları paket sürümünden bağımsızdır. Elle kurulan kopyalar için yeni ZIP indirin. Kişisel arşivleri eklenti klasörünün dışında tutun.

Yerel katalogla Claude Code ve Codex CLI kurulumları sınandı. Web ve masaüstü uygulamaları, uzak katalogdan otomatik eşitleme ve izinli kişisel arşiv işlemleri ayrıca doğrulanmalıdır.

## Gizlilik ve tıbbi kapsam
Hasta kimliği, kişisel sağlık bilgisi veya kişisel öğrenme arşivi GitHub'a gönderilmez. Kalıcı kişisel arşiv ancak kullanıcının izin verdiği ve platformun desteklediği özel bir hedefte tutulur. Kaynaklar, görseller ve klinik bilgiler erişim ve telif koşulları çerçevesinde kullanılır. Eğitim amaçlıdır; klinik karar ve uzman değerlendirmesinin yerini tutmaz. Eklenti kendi başına veri toplayan bir sunucu veya otomatik kod çalıştıran güncelleyici içermez.

## Kullanım örneği
“Glioblastoma: tam uzmanlık dersi ve görsel ayırıcı tanı.” veya “Bana beyin MR görüntüleme vaka sınavı yap.”

## Haklar
Ücretsiz kişisel ve eğitim amaçlı kullanım; izinsiz yeniden dağıtım, değiştirilmiş sürüm dağıtımı ve ticari kullanım yoktur. Ayrıntılar: [LICENSE](plugins/radyohafiza/LICENSE).

## Çalışma alanı ve denetim

Sınav seçimi kilitlenir. Gerekçe ve kaynak yanıt verildikten sonra açılır. Kartlar çevrilene kadar yanıt gizlidir. Kullanıcı ayrıca isterse bağımsız HTML üretilebilir. Sonuç gösterimi kişisel arşive otomatik kayıt anlamına gelmez.

Paket dizininde Python 3 ile denetim ve test komutları aşağıdadır. Pillow görüntü çözümleme ve gerektiğinde sıkıştırma sağlar. İstemci betiği kendi başına başlatmaz. Kullanılan asistanın yerel araç desteği gerekir.

```sh
python3 -B skills/radyohafiza-egitimi/scripts/rh.py start
python3 -B skills/radyohafiza-egitimi/scripts/test_rh.py
```

## Radiopaedia araştırması

Yeni tam ve odaklı derslerde okunan metnin kapsamı, erişim yolu ve bağımsız doğrulama ayrı kaydedilir. Önceki planları yeniden üretirken uygulama kılavuzundaki radiopaedia dizisini gerçek araştırma sonuçlarıyla doldurun. Denetleyici kendisi internete bağlanmaz.
