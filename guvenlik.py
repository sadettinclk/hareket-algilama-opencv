import cv2
import datetime

kamera = cv2.VideoCapture(0)

kontrol1, kare1 = kamera.read()
kontrol2, kare2 = kamera.read()

while kamera.isOpened():
    fark = cv2.absdiff(kare1, kare2)
    gri = cv2.cvtColor(fark, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gri, (5, 5), 0)
    _, esik = cv2.threshold(blur, 20, 255, cv2.THRESH_BINARY)

    
    konturlar, _ = cv2.findContours(esik, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    for kontur in konturlar:
        # Veriyi filtrele: Alanı 700 pikselden küçükse yoksay ve döngüye devam et
        if cv2.contourArea(kontur) < 700:
            continue
        
        # Eğer hareket büyükse, bu beyazlığın etrafını saracak dikdörtgenin koordinatlarını al (x, y, genişlik, yükseklik)
        (x, y, w, h) = cv2.boundingRect(kontur)
        
        # Orijinal renkli görüntünün (kare1) üzerine yeşil bir dikdörtgen çiz
        cv2.rectangle(kare1, (x, y), (x + w, y + h), (0, 255, 0), 2)
        
        # Ekrana kırmızı renkte uyarı yazısı ekle
        cv2.putText(kare1, "HAREKET ALGILANDI", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)
    
# Ekrana o anın tarih ve saatini yazdır
    zaman = datetime.datetime.now().strftime("%A %d %B %Y %I:%M:%S%p")
    cv2.putText(kare1, zaman, (10, kare1.shape[0] - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)
    cv2.imshow("Guvenlik Kamerasi", kare1)
    
    kare1 = kare2
    kontrol, kare2 = kamera.read()

    # Çıkmak için pencereye tıklayıp klavyeden 'f' tuşuna bas
    if cv2.waitKey(1) & 0xFF == ord('f'):
        break

kamera.release()
cv2.destroyAllWindows()