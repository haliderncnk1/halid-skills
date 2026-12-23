# Halid Skills

**14 kişisel skill, tek kurulum.** Hedefini yaz. Asistan yalnızca ilgili rehberlere başvursun. Oyun, mobil uygulama, harita, tasarım, video ve test için hazırlanan bu sürüm 23 Aralık 2026 tarihli bir kopyadır.

[**Tam paketi indir · halid-skills.skill**](https://github.com/haliderncnk1/halid-skills/raw/refs/heads/main/dist/halid-skills.skill) · [Tek metni aç · SKILL.md](skills/halid-skills/SKILL.md) · [Kaynaklar](skills/halid-skills/references/sources.json)

## Telefonda veya başka hesapta kullan

1. Bu depoya erişebildiğin hesapla **tam paketi** telefonuna indir. Başka hesapta kullanmak için dosyayı o hesaba yükleyebilirsin. Depoya ayrıca erişim vermen gerekmez.
2. Hedef uygulamada varsa skill yükleme seçeneğini aç ve indirdiğin dosyayı seç. **ZIP isteyen bir uygulamada** dosyanın bir kopyasının adını `halid-skills.zip` yap. İçerik ZIP biçimindedir ve kökünde tek bir `halid-skills/` klasörü bulunur. GitHub’ın tüm depoyu indiren seçeneği ek klasörler içerir.
3. Yalnızca metin kabul eden bir asistanda [SKILL.md](https://github.com/haliderncnk1/halid-skills/raw/refs/heads/main/skills/halid-skills/SKILL.md) dosyasını ekle veya içeriğini proje talimatlarına yapıştır. Bu kısa sürüm 14 iş akışını anlatır. Yerel arama, betikler, görseller ve ayrıntılı rehberler tam pakette bulunur.

Skill yükleyebilen bir asistana dosyayla birlikte şu mesajı gönderebilirsin.

> Bu paketi incele. Destekliyorsan halid-skills adıyla tek bir skill olarak kur. Mevcut skill’lerimi koru. Kurulum yapamıyorsan SKILL.md içindeki ilgili adımları bu konuşmada kullan ve neyi okuyabildiğini belirt.

Dizinle kurulum yapan bir araçta [skills/halid-skills](skills/halid-skills) klasörünün tamamını aracın skill dizinine kopyala. Aynı adlı bir kurulum varsa önce sürümleri karşılaştır. Hedef platform kendi dosya türü, boyut, tarama ve yetki kurallarını uygular.

## Hızlı deneme

> TikTok LIVE oyununda aynı hediye serisinin toplamı 1, 2, 2, 3 ve tekrar 3 olarak geliyor. Kaç hediye işlemeliyim? Bir de WebView içinde FPS düşüşünü nasıl ölçerim?

Beklenen sonuç aynı seride **3 hediye**. Asistanın sayacı ve kare sürelerini ayrı sınaması, cihazda ölçmediği sonuçları tahmin olarak belirtmesi gerekir.

## Pakette neler var?

| Konu | Rehber | İçerik |
| --- | --- | --- |
| Web | [Frontend Design](skills/halid-skills/references/frontend-design/PLAYBOOK.md) | Sayfa yapısı, tipografi ve görsel dil |
| Mobil | [Mobile Design](skills/halid-skills/references/mobile-design/PLAYBOOK.md) | iOS ve Android akışları, etkileşim ve erişilebilirlik |
| UI/UX | [UI/UX Pro Max](skills/halid-skills/references/ui-ux-pro-max/PLAYBOOK.md) | Yerel Python araması, tasarım verileri ve kontrol listeleri |
| Mimari | [Clean Architecture](skills/halid-skills/references/clean-architecture/PLAYBOOK.md) | İş kuralları, bağımlılıklar ve test sınırları |
| Android | [Android APK](skills/halid-skills/references/android-apk-guide/PLAYBOOK.md) | Özel derleme ve doğrulama rehberi, 44 dış konu bağlantısı |
| Flutter | [Flutter ve Dart](skills/halid-skills/references/flutter-agent-plugins/PLAYBOOK.md) | 25 alt rehber |
| React Native | [React Native Skills](skills/halid-skills/references/react-native-skills/PLAYBOOK.md) | 9 alt rehber ve profil görselleri |
| Oyun | [Three.js Game Skills](skills/halid-skills/references/threejs-game-skills/PLAYBOOK.md) | 10 alt rehber, oyun döngüsü ve performans |
| 3B | [Blender Image to 3D](skills/halid-skills/references/blender-image-to-3d/PLAYBOOK.md) | Modelleme, ölçüm, dışa aktarma ve yeniden içe alma |
| Canlı yayın | [TikTok LIVE Connector](skills/halid-skills/references/tiktok-live-connector/PLAYBOOK.md) | Özel entegrasyon rehberi ve gelen olaylar için API belgesi |
| Video | [Remotion](skills/halid-skills/references/remotion-best-practices/PLAYBOOK.md) | Kompozisyon, altyazı, ses, haritalar ve çıktı |
| Harita | [MapLibre](skills/halid-skills/references/maplibre-agent-skills/PLAYBOOK.md) | 12 alt rehber |
| Harita | [Mapbox](skills/halid-skills/references/mapbox-agent-skills/PLAYBOOK.md) | 31 alt rehber |
| Tarayıcı | [Playwright CLI](skills/halid-skills/references/playwright-cli/PLAYBOOK.md) | Etkileşim, test, kayıt ve hata ayıklama |

## Kapsam ve doğrulama

Sürüm **1.0.0** tek bir `SKILL.md` içerir. 14 özgün giriş dosyası, ayrı birer kurulum olarak görünmemeleri için kendi klasörlerinde `PLAYBOOK.md` adıyla saklanır. 696 kaynak dosyaya birleşik rehber, arayüz tanımı ve kaynak dizini eklenmiştir. Her kaynak kendi bildirimlerini korur. Kaynak eşleştirmesi, mevcut lisans dosyaları ve bilinen sürüm kimlikleri [sources.json](skills/halid-skills/references/sources.json) içinde yer alır.

Android rehberi bağlantı verdiği haricî içerikleri indirmez. TikTok rehberi bağlantı kütüphanesini, yayın hesabını veya sohbet iznini sağlamaz. Blender, Android SDK, Node.js, tarayıcılar ve haricî hizmetler gerektiğinde hedef ortamda ayrıca bulunmalıdır. Skill kurulumu bu programları kendiliğinden kurmaz. Paket hesaptaki değişiklikleri otomatik olarak izlemez.

**Dosya doğrulama** için kaynak kodun bulunduğu dizinde Python 3 ile aşağıdaki komutu çalıştırabilirsin. Ek paket gerekmez.

```bash
python3 tools/package.py --check
```

**Ayrı kurulum** gerekirse aşağıdaki komut 14 özgün klasörü önceden var olmayan bir dizine çıkarır. Her birinin giriş adını tekrar `SKILL.md` yapar. Hesap veya uygulama ayarlarını değiştirmez.

```bash
python3 tools/package.py --split ayri-skiller
```

**Yeni paket** üretmek için yeni bir dosya yolu kullan. Bir modülün dosya sayısı ya da boyutu değişirse önce kaynak dizinini güncelle.

```bash
python3 tools/package.py --output yeni-surum.skill
```

[Agent Skills biçimi](https://agentskills.io/specification) · [ChatGPT yükleme yardımı](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [Claude paketleme yardımı](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)
