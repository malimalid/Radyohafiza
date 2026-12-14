# RadyoHafıza

**Sürüm 3.2.8** — Türkçe uzmanlık düzeyinde radyoloji eğitimi ve adaptif hafıza sistemi. GitHub üzerinden ücretsiz indirme. Yapay zekâ platformlarının kendi kullanım koşulları ve ücretleri ayrıca geçerlidir.

## Özellikler
- 18–20 başlıklı uzmanlık dersi, kaynak doğrulama, sekans ve ayırıcı tanı.
- Doğrulanmış gerçek radyolojik örnekler ve etiketli öğretici şemalar (platform araçları elverdiğinde).
- Vaka sınavları, raporlama, Anki–Mochi tarzı adaptif kartlar ve aralıklı tekrar.
- Yeni görüntülü karma sınavlar: yaklaşık %25–40 geçmiş eğitim konusu; gerçek sınav yanlışlarına öncelik. Konu/sınav kayıtları ve kart tekrarları birbirinden bağımsızdır.
- Her kullanıcıya ait ayrı, özel öğrenme arşivi: Claude'da ilk derste kullanıcının kendi hesabında otomatik oluşturulur; ChatGPT'de kullanıcının seçtiği özel Page kullanılır. Arşiv erişimi yoksa sohbet içi çalışma.

## İndirme
[En güncel kaynak ZIP'i](https://github.com/malimalid/Radyohafiza/archive/refs/heads/main.zip) — GitHub hesabı gerekmez. Arşiv içinde eklenti `plugins/radyohafiza/` klasöründedir.

## Claude (web, masaüstü, Cowork)
1. **Customize → Plugins → Add → Add marketplace** yolunu aç ve `malimalid/Radyohafiza` yaz.
2. Listeden **RadyoHafıza**'yı ekle ve aç.
3. Güncellemeleri otomatik almak için marketplace'te **Sync automatically** seçeneğini aç (ya da **Check for updates** ile elle yenile).

İlk derste Claude, hesabında yalnızca sana görünen "RadyoHafıza Merkezi Tekrar Arşivi" sayfasını açar; kartların ve tekrar tarihlerin orada tutulur. Beceriler `/radyohafiza:radyohafiza-egitimi` ve `/radyohafiza:radyohafiza-gorsel` adıyla görünür.

## Claude Code
Claude Code oturumunda sırayla:

```
/plugin marketplace add malimalid/Radyohafiza
/plugin install radyohafiza@radyohafiza-market
```

Otomatik güncelleme için `/plugin` → Marketplaces → radyohafiza-market → Enable auto-update. Üçüncü taraf kataloglarda varsayılan olarak kapalı olabilir. Gerekirse `/reload-plugins` veya yeni oturum. Kişisel arşiv Claude'un artifact araçlarına erişebildiği ortamlarda çalışır; erişilemeyen yerde eklenti bunu bildirir ve dersi kayıt olmadan sürdürür. Bu depo resmî Claude dizininde onaylanmış değildir.

## ChatGPT / Codex
Desteklenen Codex CLI ile kataloğu ekleyin:

```sh
codex plugin marketplace add malimalid/Radyohafiza
```

Ardından ChatGPT masaüstü uygulamasındaki Plugins Directory'de kataloğu seçip eklentiyi kurun. Yerel katalog yenilemesi: `codex plugin marketplace upgrade radyohafiza-market` ve gerektiğinde uygulamayı yeniden başlatın. Desteklenen çalışma alanı yöneticileri GitHub marketplace içe aktarma ve senkronizasyon seçeneklerini kullanabilir. Bireysel ChatGPT web/mobil hesabında GitHub'dan otomatik kurulum ve güncelleme garanti edilmez. Resmî Plugins Directory yayını ayrı inceleme gerektirir.

## Güncellemeler
Bakımcı her yeni dağıtımda VERSION ve üç plugin.json dosyasının sürümünü birlikte yükseltmeli, CHANGELOG.md'yi güncellemeli ve değişiklikleri main dalına göndermelidir. Claude Code otomatik güncelleme açık olduğunda katalogdan yeni sürümü alır. ChatGPT çalışma alanı senkronizasyonu veya yerel katalog yenilemesi platform tarafından yönetilir. Elle indirilen kopyalar otomatik güncellenmez; yeni ZIP indirilir. Kullanıcı arşivleri eklenti dosyalarından ayrı tutulur. Kurulum ve otomatik güncelleme henüz gerçek istemcilerde uçtan uca doğrulanmamıştır.

## Gizlilik ve tıbbi kapsam
Hasta kimliği, kişisel sağlık bilgisi veya kişisel öğrenme arşivi GitHub'a gönderilmez. Kalıcı kişisel arşiv ancak kullanıcının izin verdiği ve platformun desteklediği özel bir hedefte tutulur. Kaynaklar, görseller ve klinik bilgiler erişim ve telif koşulları çerçevesinde kullanılır. Eğitim amaçlıdır; klinik karar ve uzman değerlendirmesinin yerini tutmaz. Eklenti kendi başına veri toplayan bir sunucu veya otomatik kod çalıştıran güncelleyici içermez.

## Kullanım örneği
“Glioblastoma: tam uzmanlık dersi ve görsel ayırıcı tanı.” veya “Bana beyin MR görüntüleme vaka sınavı yap.”

## Haklar
Ücretsiz kişisel ve eğitim amaçlı kullanım; izinsiz yeniden dağıtım, değiştirilmiş sürüm dağıtımı ve ticari kullanım yoktur. Ayrıntılar: [LICENSE](plugins/radyohafiza/LICENSE).
