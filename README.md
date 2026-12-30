# Güvenlik Log Analizcisi

Programlama Temelleri ve Algoritma dersi final projesi kapsamında geliştirilen, giriş kayıtlarını analiz eden Python uygulamasıdır. (Seçenek C: Bilişim Güvenliği)

## Özellikler
- `giris_log.txt` dosyasından 30 satırlık giriş kayıtlarını okur ve `split()` ile ayrıştırır.
- Toplam kayıt, başarılı/başarısız giriş sayısı ve başarısız giriş oranını hesaplar.
- Kullanıcı ve IP adresine göre başarısız deneme sayılarını listeler.
- Kullanıcının belirlediği eşik değerini aşan IP adreslerini **Şüpheli IP** olarak işaretler.
- **Eklenti 1:** Gece saatlerinde (`00:00 - 06:00`) yapılan girişleri `[GECE]` etiketiyle tespit eder.
- Analiz sonuçlarını ekrana yazdırır ve `rapor.txt` dosyasına kaydeder.

## Dosya Yapısı
- `log_analizcisi.py`: Ana Python kaynak kodu
- `giris_log.txt`: Örnek giriş kayıtları (belge amaçlı IP adresleri)
- `sozde_kod.txt`: Algoritmanın numaralı sözde kodu
- `akis_semasi.png`: Standart sembollerle çizilmiş akış şeması
- `rapor.txt`: Program çalıştığında oluşan analiz raporu

## Nasıl Çalıştırılır?
Terminal veya komut satırında proje klasörüne gidip aşağıdaki komutu çalıştırabilirsiniz:
```bash
py log_analizcisi.py
```
