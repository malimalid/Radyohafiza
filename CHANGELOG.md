# Sürüm geçmişi

## 3.3.2 — Radiopaedia metin erişimi

- Ana makale, ilgili vaka ve eğitim PDF’leri ayrı değerlendirilir. İndekslenmiş metnin kapsamı ve erişim yolu ayrı kaydedilir.
- Bölüm aramaları ve bağımsız kaynakla güncellik kontrolü için araştırma kaydı eklendi. Yeni ders planlarında radiopaedia dizisi gerekir. Salt tekrar ve sınav akışı değişmedi.
- 10 yeni otomatik test eklendi. Betik erişim izni sağlamaz ve web taraması yapmaz.

## 3.3.1 — Sohbet içi kartlar ve görüntülü sınav

- Desteklenen istemcilerde aynı yanıt içinde tek çalışma penceresi, kesit büyütme ve bağımsız kart ve sınav sonuçları.
- Yerel başlatma, ders ve görsel bütünlük denetimi, Türkçe yanıt ipucu kontrolleri ve 36 otomatik test.
- Kişisel öğrenme kayıtlarını içermeyen ortak paket. GitHub sürümünde mevcut Claude ve Codex kurulum yapısı korundu.

## 3.2.13 — Tam 20 başlık ve kanıta dayalı uygulama denetimi
- Hastalık, makale, ayırıcı tanı, sign, sekans ve karşılaştırma isteklerinde 1–20 ayrı başlık zorunlu varsayılan; açık kısa/dar kapsam ve salt kart, sınav, tekrar veya yönetim istekleri istisna. Başlıklar teslim öncesi ayrı ayrı sayılır.
- V3.2.12 altı aşamalı uygulama denetimi: gerçek akademik araştırma, panel doğrulama, bilimsel kapsam, çalışma alanı, kayıt ve son kontrol. V3.2.11 teslim yaklaşımı ve yerleşik etkileşim yoksa taşınabilir HTML çalışma ekranı eklendi.
- Gerçek/sentetik görseller ayrılır; erişilemeyen kaynaklar ve denenmemiş arayüzler açıkça bildirilir. Gerçek yeni görselli sınav hedefleri ve bağımsız kart/konu-sınav geçmişi korunur.
- V3.0 ana eğitim metni, platforma özgü beceri adları, Claude/Codex marketplace ve kişiye özel arşiv şemaları korundu. Özel hesap ve arşiv kimlikleri depoya taşınmadı. Temiz istemci kurulum/yükseltme testi yapılmadı.

## 3.2.9 — Kurulum ve beceri tutarlılığı
- OpenAI katalog ve manifest kategorileri eşitlendi. İki başlangıç talimatından sabit paket sürümü kaldırıldı.
- Claude ve Codex kurulum adımları, kişisel arşiv izinleri ve sabit sürüm indirme yolu açıklandı.
- Paket başlıkları güncellendi. 3.2.8 karma sınav akışı, eğitim kuralları ve arşiv şeması korundu.

## 3.2.8 — Görüntülü karma sınav ve bağımsız konu arşivi
- Görüntü yorumlamaya uygun soruların en az yarısı görüntülü hedeflenir; önceki gerçek veya sentetik paneller tekrar kullanılmaz. Kaynak ve tanı yanıt sonrasında açılır.
- Normal mini sınavda %25–40 eski eğitim konusu; önce gerçek sınav yanlışları, ardından ölçülmemiş veya uzun süredir sorulmamış konular. Aynı soru metni veya vaka tekrarlanmaz.
- Konu envanteri, soru/görsel dizini ve nesnel sınav sonuçları kart geçmişinden bağımsızdır. Claude özel koleksiyonları ve ChatGPT kullanıcı yetkili ayrı Page yönergeleri eklendi; kişisel kayıtlar depoya konmadı.
- Önceki Claude/Codex kurulum, gizlilik, lisans ve 18–20 başlıklı ders/3+5 kart akışı korundu. İstemci çalışma testi henüz yapılmadı.

## 3.2.7 — Claude eklenti dizini hazırlığı
- Eklenti klasörüne dizin listesi için `README.md` eklendi: eklentinin yaptığı her şey (web araması, kullanıcıya özel arşiv, Google Fonts, isteğe bağlı Sheets yedeği), gizlilik ve tıbbi kapsam uyarısı.
- Eklenti klasörüne `LICENSE` eklendi: ücretsiz kişisel ve eğitim amaçlı kullanım; izinsiz yeniden dağıtım ve ticari kullanım yok.
- Arşiv sayfası şablonu `assets/arsiv.html` dizinin dosya türü kuralı nedeniyle `references/arsiv-sayfasi.md` içine (aynı içerikle, çitli kod bloğu olarak) taşındı; arşiv yönergesi buna göre güncellendi.
- Gizlilik politikası (`PRIVACY.md`) eklendi; plugin.json'a gizlilik, destek, belge ve kullanım şartları bağlantıları eklendi.
- Eğitim içeriği ve beceriler değişmedi.

## 3.2.6 — Claude uyumu: kişisel arşiv ve beceri adları
- Claude'da her kullanıcıya, ilk eğitim kullanımında kendi hesabında otomatik oluşturulan özel tekrar arşivi (Claude artifact veritabanı: `cards`, `assessments`, `meta/archive`). Arşiv bulma/oluşturma yönergesi `references/arsiv.md`, arşiv sayfası şablonu `assets/arsiv.html`.
- ChatGPT'de kullanıcının kendi seçtiği özel ChatGPT Page arşivi aynı RH-CARD/RH-ASSESS alanlarıyla korunur.
- Beceri adları `radyohafiza-egitimi` ve `radyohafiza-gorsel` olarak değiştirildi; ayrı kurulu `radyoloji-egitimi` eklentisiyle ad çakışması giderildi.
- Claude'da görünen ad "RadyoHafıza"; marketplace açıklaması eklendi.
- V3.2.4 bilimsel ve görsel eğitim içeriği ile 3.2.5 herkese açık dağıtım ve gizlilik kuralları korundu.

## 3.2.5 — İlk herkese açık dağıtım
- V3.2.4 bilimsel ve görsel eğitim becerileri korundu.
- Geliştiriciye ait kişisel arşiv bağlantısı kaldırıldı; kullanıcıya özel izinli arşiv kuralları eklendi.
- Claude Code ve OpenAI marketplace tanımları eklendi.
- Sürüm yönetimi platformun yerleşik güncelleme mekanizmasına bırakıldı.
