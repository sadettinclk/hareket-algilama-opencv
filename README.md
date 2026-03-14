# Gerçek Zamanlı Hareket Algılama ve Güvenlik Sistemi

Bu proje, bilgisayar kamerası üzerinden alınan gerçek zamanlı video akışını işleyerek ortamdaki anlık hareketleri tespit eden bir güvenlik sistemi prototipidir. OpenCV kullanılarak geliştirilmiş olup, gereksiz donanım maliyetleri olmadan yazılımsal olarak "Frame Differencing" (Kare Farkı) mantığıyla çalışmaktadır.

##  Proje Amacı ve Çözülen Problem
Standart kameraları akıllı güvenlik sistemlerine dönüştürmek amacıyla geliştirilmiştir. Sistem, sadece bir hareket algılandığında uyarı vererek sürekli video kaydı izleme zorunluluğunu ortadan kaldırır.

##  Teknik Altyapı ve İstatistiksel Yaklaşım
Projenin arka planında, görüntü verilerinin (matrislerin) manipülasyonu ve gürültü filtreleme yatmaktadır:
* **Frame Differencing:** Ardışık iki kare arasındaki mutlak piksel farkı (`cv2.absdiff`) alınarak hareketin matematiksel olarak tespiti sağlandı.
* **Gürültü Optimizasyonu:** Kameradaki anlamsız ışık titremelerini hareket sanmaması için `cv2.GaussianBlur` ile görüntüler yumuşatıldı.
* **Tip 1 Hata (False Positive) Minimizasyonu:** `cv2.contourArea` üzerinde eşik değerleri (threshold) belirlenerek, belirli bir varyansın/büyüklüğün altındaki anlamsız piksel değişimleri filtrelendi. Böylece sistemin yanlış alarm vermesi engellendi.

## 🛠️ Kullanılan Teknolojiler
* **Python 3.x**
* **OpenCV (`cv2`):** Görüntü işleme ve matris hesaplamaları.
* **Datetime:** Olay anının loglanması ve ekrana zaman damgası (timestamp) basılması.

## 💻 Nasıl Çalıştırılır?
1. Repoyu bilgisayarınıza klonlayın.
2. Gerekli kütüphaneleri kurun:
   ```bash
   pip install opencv-python