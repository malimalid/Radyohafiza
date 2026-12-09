# RadyoHafıza

**Sürüm 3.2.7** — Türkçe uzmanlık düzeyinde radyoloji eğitimi ve adaptif hafıza sistemi. GitHub üzerinden ücretsiz indirme. Yapay zekâ platformlarının kendi kullanım koşulları ve ücretleri ayrıca geçerlidir.

## Özellikler
- 18–20 başlıklı uzmanlık dersi, kaynak doğrulama, sekans ve ayırıcı tanı.
- Doğrulanmış gerçek radyolojik örnekler ve etiketli öğretici şemalar (platform araçları elverdiğinde).
- Vaka sınavları, raporlama, Anki–Mochi tarzı adaptif kartlar ve aralıklı tekrar.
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

## Güncellemeler
Bakımcı her yeni dağıtımda VERSION, üç plugin.json dosyası, README sürüm başlığı ve becerilerin paket sürümü etiketlerini birlikte yükseltmeli, CHANGELOG.md'yi güncellemeli ve değişiklikleri main dalına göndermelidir. Birleştirme ve doğrulamadan sonra ilgili commit'e `vX.Y.Z` etiketiyle GitHub Release yayımlanarak sabit kaynak ZIP'i sunulmalıdır. Bilimsel protokol sürümleri (V3.2.3/V3.2.4) paket sürümünden ayrıdır; korunur. Claude Code otomatik güncelleme açık olduğunda katalogdan yeni sürümü alır. ChatGPT çalışma alanı senkronizasyonu veya yerel katalog yenilemesi platform tarafından yönetilir. Elle indirilen kopyalar otomatik güncellenmez; yeni ZIP indirilir. Kullanıcı arşivleri eklenti dosyalarından ayrı tutulur. Kurulum ve otomatik güncelleme henüz gerçek istemcilerde uçtan uca doğrulanmamıştır. Sürüm yayımlanmadan önce Claude web/masaüstü/Cowork, Claude Code ve desteklenen ChatGPT/Codex istemcilerinde temiz kurulum ve 3.2.6'dan geçiş; iki becerinin keşfi, sürüm etiketi, kişisel arşiv erişimi ve erişim yokken güvenli geri dönüş kontrol edilmelidir.

## Gizlilik ve tıbbi kapsam
Hasta kimliği, kişisel sağlık bilgisi veya kişisel öğrenme arşivi GitHub'a gönderilmez. Kalıcı kişisel arşiv ancak kullanıcının izin verdiği ve platformun desteklediği özel bir hedefte tutulur. Kaynaklar, görseller ve klinik bilgiler erişim ve telif koşulları çerçevesinde kullanılır. Eğitim amaçlıdır; klinik karar ve uzman değerlendirmesinin yerini tutmaz. Eklenti kendi başına veri toplayan bir sunucu veya otomatik kod çalıştıran güncelleyici içermez.

## Kullanım örneği
“Glioblastoma: tam uzmanlık dersi ve görsel ayırıcı tanı.” veya “Bana beyin MR görüntüleme vaka sınavı yap.”

## Haklar
Ücretsiz indirmeye sunulmuştur. Yeniden dağıtım, değiştirme ve ticari kullanım için ayrıca lisans verilmiş değildir.
