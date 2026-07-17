import glob
import os
import cv2
from ultralytics import YOLO

# 1. Modeli ve En Başarılı Ağırlıkları Yükle
model = YOLO("runs/detect/traffic-sign-model/weights/best.pt")

# 2. Test Klasöründeki Tüm .jpg Resimlerini Bul
# (Roboflow veri setindeki test/images klasörünü hedefliyoruz)
image_list = glob.glob("traffic-sign-detection/test/images/*.jpg")

# Sonuçları kaydetmek için temiz bir klasör oluşturalım
output_dir = "test_results"
os.makedirs(output_dir, exist_ok=True)

print(f"🔄 Toplam {len(image_list)} adet test görseli bulundu. İşlem ve karar mekanizması başlatılıyor...\n")

# 3. Toplu Veri İşleme Döngüsü (Batch Inference)
for img_path in image_list:
    image = cv2.imread(img_path)
    filename = os.path.basename(img_path)
    
    # Model tahmini
    results = model(img_path)[0]
    
    print(f"--- 📸 Dosya: {filename} ---")
    
    # Görselde tespit edilen her bir nesne için döngü
    for box in results.boxes:
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        cls_id = int(box.cls[0])
        confidence = float(box.conf[0])
        class_name = model.names[cls_id]
        
        # Karar etiketini hazırla (Görselin üzerine yazmak için)
        label = f"{class_name} {confidence:.2f}"
        
        # 💡 Yazı Taşma Kontrolü: 
        # y1 koordinatı resmin çok tepesindeyse yazıyı kutunun içine (y1 + 20) al, değilse üstünde tut
        text_y = y1 - 10 if y1 - 10 > 10 else y1 + 20
        
        # OpenCV ile kutulama ve etiketleme (Geliştirici görselleştirmesi)
        cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)
        cv2.putText(image, label, (x1, text_y), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        
        # ------------------------------------------------------------------
        # KARAR MEKANİZMASI (Otonom Araç Kontrol Mantığı)
        # ------------------------------------------------------------------
        
        # Modelin doğruluğundan %60'ın üzerinde emin olduğumuz durumları ciddiye alıyoruz
        if confidence >= 0.60:
            if class_name == "stop":
                print(f"🛑 [KARAR]: Dur tabelası algılandı! (%{confidence*100:.1f}) -> Fren sistemini tetikle, aracı DURDUR.")
                
            elif class_name == "speed limit 40":
                print(f"⚠️ [KARAR]: Hız sınırı 40 tabelası! (%{confidence*100:.1f}) -> Motor gücünü sınırla, hızı maks 40 km/h yap.")
                
            elif class_name == "no entry":
                print(f"❌ [KARAR]: Girilmez tabelası! (%{confidence*100:.1f}) -> Rotayı hemen güncelle, bu sokağa GİRME.")
                
            elif class_name == "no overtaking":
                print(f"🚫 [KARAR]: Geçme yasağı tabelası! (%{confidence*100:.1f}) -> Şerit değiştirmeyi kilitle, sollamayı ENGELLE.")
                
            elif class_name == "roadwork":
                print(f"🚧 [KARAR]: Yol çalışması! (%{confidence*100:.1f}) -> Dikkatli sürüş moduna geç, çevredeki engelleri tara.")
                
            else:
                print(f"ℹ️ [KARAR]: '{class_name}' tabelası algılandı (%{confidence*100:.1f}) -> Bilgi ekranında göster, sürüşe devam et.")
        else:
            print(f"❓ [KARAR]: Bir tabela görüyorum ama güven oranı çok düşük (%{confidence*100:.1f}). Sürüşe aynen devam et.")
        # ------------------------------------------------------------------
        
    print("-" * 40 + "\n")
    
    # İşlenen her resmi yeni klasöre kaydet
    cv2.imwrite(os.path.join(output_dir, f"predicted_{filename}"), image)

print(f"✅ Tüm görseller başarıyla işlendi! Sonuç fotoğrafları '{output_dir}' klasörüne kaydedildi.\n")


# ------------------------------------------------------------------
# BİLGİSAYARIN OTOMATİK DOĞRULUK RAPORU (Metrik Hesaplama)
# ------------------------------------------------------------------

print("🔍 Bilgisayarın otomatik başarı raporu hesaplanıyor (Cevap anahtarı ile karşılaştırılıyor)...")
metrics = model.val(split="test") # Test veri kümesini otomatik değerlendir

print("\n📊 --- BİLGİSAYARIN OTOMATİK BAŞARI RAPORU ---")
print(f"Genel Doğruluk Oranı (mAP50): {metrics.results_dict['metrics/mAP50(B)']:.4f}")
print(f"Precision (İsabetlilik): {metrics.results_dict['metrics/precision(B)']:.4f}")
print(f"Recall (Duyarlılık): {metrics.results_dict['metrics/recall(B)']:.4f}")
print("-" * 46)