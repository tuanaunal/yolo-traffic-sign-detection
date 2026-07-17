# YOLOv8 ile Otonom Trafik İşareti Algılama ve Karar Destek Sistemi (PROJE FİNALİ)

Bu proje; bilgisayarlı görü (computer vision) ve derin öğrenme teknolojilerini bir araya getirerek, otonom araçların yoldaki trafik levhalarını gerçek zamanlı tespit etmesini ve bu tespitlere göre milisaniyeler içinde sürüş kararları almasını sağlayan uçtan uca bir **akıllı karar destek sistemi** prototipidir.

Sadece nesnelerin yerini tespit etmekle kalmayıp, elde edilen verileri otonom araç mekanik sistemleri için anlamlı eylemlere dönüştüren mantıksal bir kontrol katmanına sahiptir.

---

## Proje Özeti: Nerede, Ne Kullandık?

Projenin her bir aşamasında kullanılan teknolojiler, araçlar ve tercih edilme nedenleri aşağıda detaylandırılmıştır:

### 1. Geliştirme Ortamı ve Bağımlılık Yönetimi

- **Sanal Ortam (`venv`):** Projeye özel, izole bir çalışma alanı oluşturarak kütüphanelerin birbiriyle çakışmasını engellemek amacıyla kullanıldı.
- **Paket Yönetimi (`python -m pip`):** Windows yerel güvenlik ve uygulama denetimi (`AppLocker`) engellerini aşarak, gerekli tüm kütüphanelerin onaylı Python motoru üzerinden güvenli ve hatasız yüklenmesi sağlandı.

### 2. Derin Öğrenme ve Model Eğitimi

- **YOLOv8 (`Ultralytics`):** Gerçek zamanlı nesne tespiti görevlerinde sunduğu yüksek hız ve isabet oranı sebebiyle tercih edildi. Projede hafif ve hızlı çalışan `yolov8n.pt` (YOLOv8 Nano) modeli kullanıldı.
- **Veri Seti (Roboflow):** Özel olarak etiketlenmiş, farklı hava koşullarına ve açılara sahip zengin trafik levhası veri kümesi eğitim ve test aşamalarının temelini oluşturdu.
- **Aktarımlı Öğrenme (Transfer Learning):** Önceden milyonlarca görselle eğitilmiş YOLOv8 ağırlıkları, bizim trafik levhası veri setimizle yeniden eğitilerek (`train.py`) projemize özel en başarılı model ağırlığı (`best.pt`) elde edildi.

### 3. Görselleştirme ve Grafik İşlemleri

- **OpenCV (`cv2`):** Test resimlerini okumak (`imread`), işlenen resimleri kaydetmek (`imwrite`) ve sonuç penceresini ekranda göstermek (`imshow`) için kullanıldı.
- **Dinamik Sınır Kontrolü (Yazı Taşma Algoritması):** OpenCV'nin `putText` fonksiyonuyla çizilen etiketlerin, resmin üst sınırından dışarı taşarak kaybolmasını önlemek amacıyla akıllı bir koordinat denetim mantığı (`text_y` kontrolü) geliştirildi.

### 4. Otomasyon ve Karar Mekanizması

- **Toplu Test Döngüsü (`glob` & `os`):** Test klasörü altındaki yüzlerce görseli otomatik olarak bulan ve sırayla yapay zeka modeline besleyen tam otomatik bir batch processing hattı kuruldu.
- **Otonom Kontrol Katmanı (`if-else` Karar Bloğu):** Modelden gelen sınıf ismi ve güven skoru (`confidence >= %60`) verileri işlenerek otonom eylemler üretildi:
  - 🛑 **Stop (Dur):** Fren sistemini tetikleme simülasyonu.
  - ⚠️ **Speed Limit 40:** Motor gücünü ve maksimum hızı sınırlama simülasyonu.
  - ❌ **No Entry (Girilmez):** Navigasyon rotasını güncelleme ve sokağa girişi engelleme simülasyonu.

### 5. Bilimsel Doğrulama ve Performans Analizi

- **Otomatik Doğrulama Modülü (`model.val`):** Binlerce resmi manuel kontrol etmek yerine, test veri kümesindeki hazır cevap anahtarlarını (Ground Truth) baz alarak modelin başarısını tek seferde ölçmek için kullanıldı.
- **Metrik Raporlama:** Sistemin kararlılığını ölçmek amacıyla `Precision` (İsabetlilik), `Recall` (Duyarlılık/Yakalama) ve `mAP50` (Genel Başarı) oranları otomatik olarak hesaplandı.

---

## Model Başarım Sonuçları (Test Metrikleri)

| Metrik                             | Yüzde Değeri | Sayısal Değeri (0-1 Arası) | Teknik Açıklama                                                                                                                                     |
| :--------------------------------- | :----------: | :------------------------: | :-------------------------------------------------------------------------------------------------------------------------------------------------- |
| **mAP50 (Genel Başarı)**           |  **%74.43**  |         **0.7443**         | Modelin genel başarı ve nesne konumlandırma kalitesini ifade eder. İlk denemeler için oldukça tatmin edici bir seviyedir.                           |
| **Precision (İsabetlilik)**        |  **%81.72**  |         **0.8172**         | Modelin "tabela var" dediği durumların doğruluğudur. Modelin neredeyse hiç yalancı alarm vermediğini ve kararlı çalıştığını gösterir.               |
| **Recall (Duyarlılık / Yakalama)** |  **%61.28**  |         **0.6128**         | Yoldaki gerçek tabelaların ne kadarını yakalayabildiğimizi gösterir. Eğitim süresi (epoch sayısı) artırılarak bu değer daha da yukarı taşınacaktır. |

## Proje Dosya Yapısı

```text
├── traffic-sign-detection/   # Roboflow Veri Seti (Train, Val, Test)
├── runs/                     # Eğitim çıktıları ve kaydedilen model ağırlıkları
│   └── detect/
│       └── traffic-sign-model/
│           └── weights/
│               └── best.pt   # Eğitilmiş en başarılı final model ağırlığı
├── test_results/             # Yapay zekanın kutulayıp karara bağladığı test görselleri
├── train.py                  # Model eğitim scripti
├── test.py                   # Toplu test, otonom karar mekanizması ve otomatik raporlama
├── requirements.txt          # Proje bağımlılık kütüphaneleri listesi
└── README.md                 # Proje final dökümantasyonu
```
