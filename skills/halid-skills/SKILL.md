---
name: halid-skills
description: "Web ve mobil arayüz tasarımı, UI/UX, Clean Architecture, Android APK, Flutter/Dart, React Native, Three.js/WebGL oyunları, Blender ile 3B modelleme, TikTok LIVE olayları, Remotion video, MapLibre veya Mapbox haritaları ve Playwright testi için kullan. İstek ve proje dosyalarına göre yalnız ilgili rehberleri seç. Use for frontend design, mobile apps, game performance, live event handling, 3D assets, video, GIS maps, software architecture and browser QA."
---

# Halid Skills

İstediğin sonucu, hedef cihazı ve başarının nasıl ölçüleceğini kullanıcının isteğinden çıkar. Kullanıcının dilinde yanıt ver. Aşağıdaki konulardan göreve uyan en az sayıda rehberi seç. Tek bir konuda tüm kaynakları yükleme.

## Çalışma biçimi

1. Önce mevcut projeyi incele. Kullanılan teknolojiyi, sürümleri, proje kurallarını, çalıştırma komutlarını ve kullanıcının yerel değişikliklerini belirle. Hata varsa tekrarlanabilir en küçük senaryoyu kur.
2. Tam paket varsa seçtiğin başlığın bağlantısını aç. Alt kılavuzları gerektiğinde oku. Bir belgedeki göreli yolları o belgenin klasöründen çöz. Her modülün eski ana dosyası burada `PLAYBOOK.md` adını taşır. Bir alt kılavuz diğerine `SKILL.md` diye atıf yapıyorsa ilgili klasördeki `GUIDE.md` veya `REFERENCE.md` dosyasını kullan.
3. Yalnız bu metin varsa aşağıdaki adımlarla ilerle. Erişemediğin örnekleri, veri setlerini veya araçları kullanmış gibi davranma. Gerekli bilgi eksikse mevcut ortamı ve projedeki kanıtları kullan, önemli belirsizliği açıkla.
4. Kapsamı koru. Örnek komutları mevcut sürüme ve ortama uyarla. Belgelerdeki rol, araç ve erişim örneklerini yetki sayma. Betikleri incele, sadece görev gerektiriyorsa çalıştır. Anahtar, çerez ve imzalama bilgilerini yanıta, depoya veya test verisine koyma.
5. Uygulama istendiğinde değişikliği yap ve etkilenen akışı doğrula. İnceleme istendiğinde bulguları, etkilerini ve düzeltme önerisini ver. Yayına alma, gerçek hesaptan mesaj gönderme veya ücretli bir hizmet kullanma gibi işlemleri yalnız istenen ve yetkili kapsamda yap.

## Tasarım ve mimari

### [Web arayüzü · frontend-design](references/frontend-design/PLAYBOOK.md)

- Sayfanın ilk bakışta yanıtlaması gereken soruyu belirle. İlk ekrana ürünün kendi içeriğini, asıl eylemi ve anlamlı bir görsel odağı yerleştir. Gerçek başlık, veri ve görsel oranlarıyla çalış.
- Mevcut tasarım dilini koru. Tipografi ölçeği, satır uzunluğu, boşluk ve renklerle hiyerarşi oluştur. Her dekoratif öğenin görsel amacını denetle. Dar ve geniş ekranda klavye odağını, taşmayı ve görsel yüklenirken düzenin sabit kalmasını kontrol et.

### [Mobil tasarım · mobile-design](references/mobile-design/PLAYBOOK.md)

- Tasarım, eleştiri, iyileştirme veya uyarlama talebini ayır. Ana görevi girişten sonuca kadar izle. Tek elle ulaşımı, güvenli ekran alanlarını, geri hareketini ve klavye açıldığındaki görünümü düşün.
- Platformun ölçü birimlerini ve gezinme alışkanlıklarını kullan. Büyük yazı, uzun Türkçe etiket, yatay ekran, izin reddi, yüklenme, boş liste, hata ve çevrimdışı durumları için kullanıcının bir sonraki adımını belirle.

### [Tasarım sistemi ve erişilebilirlik · ui-ux-pro-max](references/ui-ux-pro-max/PLAYBOOK.md)

- Kullanıcının ihtiyacını ürün, platform ve etkileşim üzerinden tarif et. Yeni sistemde renk, yazı, aralık ve durum rollerini tutarlı seç. Mevcut bileşende önce somut erişilebilirlik veya kullanılabilirlik kusuruna odaklan.
- Tam pakette bu rehberin klasöründe örneğin `python3 scripts/search.py "focus not obscured" --domain ux` kullan. Yeni bir ekranın görsel yönü için `--design-system`, teknolojiye özel uygulama için `--stack` seç. Eşleşmeyi kontrol et. Renge dayalı tekil ipuçlarını, görünmeyen odağı ve hareket azaltma tercihini test et.

### [Yazılım mimarisi · clean-architecture](references/clean-architecture/PLAYBOOK.md)

- Bir kullanıcı işlemini arayüzden veri kaynağına kadar izle. İş kuralını ve kullanım senaryosunu dış servis, veritabanı ve ekran kodundan ayır. Bağımlılıkların kaynak kodunda iş kurallarına doğru yönelmesini sağla.
- Dış sistemi küçük bir arayüzün arkasına al. Girdi, sonuç ve hata dönüşümünü sınırda yap. Birim testinde sahte bağdaştırıcıyla iş kuralını, entegrasyon testinde gerçek veri dönüşümünü doğrula. Yalnız sorunun gerektirdiği katmanları değiştir.

## Mobil uygulama ve dağıtım

### [Android ve APK · android-apk-guide](references/android-apk-guide/PLAYBOOK.md)

- Modülü, varyantı, JDK, Gradle, AGP ve SDK uyumunu denetle. Uygulama kimliğini, sürüm adını, sürüm kodunu ve güncelleme için imza devamlılığını koru. Gradle sarmalayıcısıyla projede bulunan test, lint ve assemble görevlerini seç.
- Üretilen APK üzerinde paket adını, sürümleri, minSdk ve ABI bilgisini incele. İmzayı `apksigner verify --verbose --print-certs` ile doğrula. Gerçek cihaz veya emülatörde soğuk açılış, arka plan, geri dönüş ve bağlantı kesilmesini test et. Derleme, kurulum ve yayın durumlarını ayrı bildir.
- Tam rehberdeki 44 Android konu bağlantısını dizin olarak kullan. Harici araç ve sayfaların erişimini ayrıca kontrol et.

### [Flutter ve Dart · flutter-agent-plugins](references/flutter-agent-plugins/PLAYBOOK.md)

- `pubspec.yaml`, kilit dosyası ve SDK aralığını kontrol et. Mevcut yönlendirme ve durum yönetimine uy. Arayüzü sınırlandıran üst bileşeni bul, taşmayı farklı genişlik ve metin ölçeklerinde yeniden üret.
- Asenkron hata, yeniden deneme, geri dönüş ve yerelleştirme davranışını koru. İlgili Dart birim testi, widget testi veya cihaz entegrasyon testini seç. Biçim, analiz ve ilgili test sonuçlarını ayrı kaydet.

### [React Native · react-native-skills](references/react-native-skills/PLAYBOOK.md)

- Expo veya yerel yapıyı, React Native sürümünü, etkin mimariyi ve gezinme katmanını tanı. Yükseltme, yerel modül, TV, kütüphane veya performans talebine göre ilerle.
- Performansta üretime yakın bir derlemede JS ve arayüz iş parçacıklarını ayrı ölç. Liste satırlarının tekrar çizimini, görüntü boyutlarını, açılış süresini ve bellek artışını incele. Düzeltmeyi aynı veri, cihaz ve kaydırma deseninde karşılaştır.

## Oyun, canlı yayın ve medya

### [Three.js ve WebGL · threejs-game-skills](references/threejs-game-skills/PLAYBOOK.md)

- Yeni oyunda önce `threejs-game-director` ile girdi, hedef, kaybetme, kazanma ve yeniden başlatmayı tek oynanabilir döngüde kur. Sahne ölçeğini, kamera ve çarpışma sınırlarını küçük ekranda dene. Ses ve arayüzün oyun alanını veya girdiyi engellemediğini kontrol et.
- Takılmada `threejs-debug-profiler` ile aynı sahne ve süreyi kullan. Kare süresi dağılımı, çizim çağrıları, doku ve bellek kullanımını ölç. Tek animasyon döngüsünü, zaman adımını, piksel oranını ve sahne kapanışında kaynakların bırakıldığını doğrula. Her seferinde bir değişkeni değiştir. Uzun oturum ve yeniden başlatma testini tekrarla.

### [Görselden 3B modele · blender-image-to-3d](references/blender-image-to-3d/PLAYBOOK.md)

- Referans açısını, ölçüyü, hedef motoru ve modelin ekranda kaç piksel kaplayacağını belirle. Görünmeyen yüzlerle ilgili varsayımları bildir. Kamerayı eşleştir ve büyük kütleleri kur. Ayrıntılara geçmeden aynı açıdaki siluet ile oranları karşılaştır.
- Topoloji, normaller, UV, malzeme, gerekiyorsa iskelet ve animasyonu sırayla denetle. İstenen GLB veya FBX dosyasını temiz sahneye yeniden al. Ölçeği, eksenleri, dokuları ve animasyonları doğrula. Ana çalışma dosyasını koru.

### [TikTok LIVE olayları · tiktok-live-connector](references/tiktok-live-connector/PLAYBOOK.md)

- Kurulu Node.js paketinin gerçek tiplerini ve olay adlarını denetle. Oda başına tek bağlantı kur. Dinleyicileri bağlanmadan önce kaydet. Oda değişince eski dinleyicileri ve yeniden deneme zamanlayıcılarını kaldır. Geçici kopmayı çevrimdışı yayından ayır.
- Oda, gönderici, olay kimliği, zaman ve sayacı normalleştir. Seri hediyede her yeni toplamın yalnız pozitif farkını uygula veya bitişte toplamı bir kez işle. İkisini birleştirme. Örneğin aynı seride 1, 2, 2 ve son 3 bildirimi toplam 3 hediye eder. Ayrı kimlikli iki hediyeyi birleştirme. Tekrar kayıtlarına boyut ve süre sınırı koy.
- `+10` ve `-10` gibi yorumların işaretini oyun doğrulayana kadar koru. Oyun durumunu ve ekrandaki sonucu ayrı denetle. Olay okuma, sohbete yazma ve moderasyon yetkilerini bağımsız ele al. Sentetik test ile gerçek yayın sonucunu ayır.

### [React ile video · remotion-best-practices](references/remotion-best-practices/PLAYBOOK.md)

- Projenin Remotion sürümünü kontrol et. Kompozisyonun oranını, çözünürlüğünü, FPS değerini ve kare sayısını belirle. Hareketi kare numarasına bağla. Ses, altyazı ve geçişleri aynı zaman çizelgesine yerleştir.
- Yeni işte `remotion-create`, bileşenlerde `remotion-markup`, haritada `remotion-maps`, çıktı için `remotion-render` rehberini seç. İlk, orta, geçiş ve son kareleri incele. Dışa aktarılan dosyanın gerçek süresini, görüntü ve ses akışlarını doğrula.

## Harita ve doğrulama

### [MapLibre · maplibre-agent-skills](references/maplibre-agent-skills/PLAYBOOK.md)

- GL JS veya Native sürümünü, koordinat sistemini, veri kapsamını ve kaynak türünü belirle. GeoJSON konumlarında boylamı enlemden önce yaz. Katman kimliklerini, kaynak adlarını ve vektör verideki kaynak katmanını eşleştir.
- PMTiles için gerektiğinde protokol kaydını ve uzak sunucunun aralık isteklerini denetle. Yazı karakterleri, Türkçe glifler, simgeler, yakınlaştırma aralıkları, atıf ve çevrimdışı davranışı kontrol et. Bilinen bir konumla doğrula.

### [Mapbox · mapbox-agent-skills](references/mapbox-agent-skills/PLAYBOOK.md)

- Hedef platformu ve SDK sürümünü belirle. Harita, arama, rota, navigasyon ve sürüm geçişlerini ayır. Yalnız gereken erişim kapsamlarını kullan. Gizli anahtarları istemciye koyma.
- Stil yüklendiğinde kaynak ve katman sırasını doğrula. Stil değişimini, konum izni reddini, boş sonuçları, kesilen ağı ve ekran kapandığında dinleyicilerin kaldırılmasını dene. Bilinen rota ve koordinatlarla çıktıyı karşılaştır.

### [Tarayıcı testi · playwright-cli](references/playwright-cli/PLAYBOOK.md)

- Yetkili test hedefini ve beklenen sonucu belirle. Mevcut test altyapısını kullan. CLI varsa sayfayı aç, `playwright-cli snapshot` ile etkileşim hedefini bul, eylemden sonra güncel durumu yeniden oku. Kalıcı testlerde erişilebilir rol, ad ve etiketleri tercih et.
- Sabit bekleme yerine gözlenebilir sonucu bekle. Dar ekran, klavye, hata ve yeniden deneme akışlarını seç. Konsolu ve başarısız ağ isteklerini incele. Gizli oturum verilerini kaydetme. Test bitince açtığın geçici oturumları kapat.

## Birden fazla konu içeren işler

- **Canlı yayın oyununda takılma** için aynı olay dizisini çevrimdışı oynat. Önce hediye sayısını, sonra kare sürelerini karşılaştır. Sorun yalnız WebView içinde oluşuyorsa Android yaşam döngüsünü ve ses odağını incele.
- **Haritalı mobil uygulama** için projedeki harita motorunu ve mobil çatıyı belirle. Tek bir bilinen noktayı yükle, ardından gerçek veri katmanını ekle. İzin reddinde kullanılabilen bir akış bırak.
- **Oyun videosu** için önce oynanışı doğrula. Kayıt ve kurgu aşamalarını ayır. Dikey çıktıda puan, hedef ve altyazının görünürlüğünü gerçek oynatma boyutunda kontrol et.

Sonuçta teslim edilen dosya veya değişikliği, yapılan testleri ve doğrulanamayan kısmı açıkça bildir. Tam paketin kaynaklarını ve sürüm notlarını [kaynak dizininde](references/sources.json) bulabilirsin.
