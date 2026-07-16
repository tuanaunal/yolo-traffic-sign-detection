# YOLO ile Trafik Levhaları Tespiti (Traffic Sign Detection)

Bu proje, otonom araç teknolojilerinin en temel ve kritik görevlerinden biri olan **çevreyi tanıma ve anlamlandırma** sürecini gerçekleştirmek amacıyla geliştirilmiştir. Proje kapsamında, elektro-optik (EO) kamera sensörlerinden alınan anlık görüntüler üzerinden trafik kurallarının ve trafik işaretlerinin (levhalarının) yüksek doğrulukla tespit edilmesi hedeflenmektedir.

---

## Proje Hakkında & Plan Program

Otonom bir aracın güvenli bir şekilde hareket edebilmesi için çevresindeki trafik levhalarını gerçek zamanlı olarak algılaması hayati önem taşır. Bu projede, nesne tespiti (object detection) dünyasının en güçlü ve hızlı algoritmalarından biri olan **YOLO (You Only Look Once)** mimarisi kullanılmıştır.

### **Yol Haritası (Plan & Program):**

1. **Veri Bulma & Hazırlama:** Trafik levhalarına ait veri setinin (dataset) temin edilmesi ve YOLO formatına uygun hale getirilmesi.
2. **Veriyi Yükleme:** Eğitim ve test verilerinin sisteme entegre edilmesi.
3. **Model Eğitimi (Training):** Ultralytics kütüphanesi ve PyTorch arka planı kullanılarak YOLO modelinin eğitilmesi.
4. **Test Süreci (Testing):** Eğitilen modelin hiç görmediği trafik görselleri ve videoları üzerinde test edilerek başarım metriklerinin analiz edilmesi.

---

## Kullanılan Teknolojiler & Kütüphaneler

Bu projede derin öğrenme tabanlı bilgisayarlı görü süreçleri için aşağıdaki teknolojiler kullanılmaktadır:

- **Python 3.12**
- **Ultralytics (YOLO)** - Nesne tespiti mimarisi ve eğitim süreçleri için.
- **PyTorch** - Arka plandaki derin öğrenme motoru.
- **OpenCV** - Görüntü işleme, görselleştirme ve video akış yönetimi için.

---

## Başlangıç

### 1. Sanal Ortamı Aktifleştirme

Projeyi çalıştırmadan önce yerel sanal ortamınızı (virtual environment) aktifleştirin:

```bash
.\venv\Scripts\Activate.ps1
```
