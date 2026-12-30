# --- 1. FONKSİYON: Dosyadan log kayıtlarını okuma ---
def loglari_oku():
    kayitlar = []
    # giris_log.txt dosyasını okuma ("r") modunda açıyoruz
    dosya = open("giris_log.txt", "r", encoding="utf-8")
    satirlar = dosya.readlines()
    dosya.close()

    # Her satırı tek tek inceliyoruz
    for satir in satirlar:
        parcalar = satir.strip().split()
        # Eğer satırda 5 bilgi varsa (tarih, saat, kullanıcı, IP, durum) listeye ekle
        if len(parcalar) == 5:
            kayitlar.append(parcalar)

    return kayitlar


# --- 2. FONKSİYON: Kullanıcıdan geçerli eşik değeri alma ---
def esik_degeri_al():
    while True:
        giris = input("Şüpheli IP için başarısız deneme eşiği girin (ör. 3): ")
        # Girilen değer sadece rakamlardan oluşuyorsa ve 0'dan büyükse kabul et
        if giris.isdigit():
            sayi = int(giris)
            if sayi >= 1:
                return sayi
        print("Hatalı giriş! Lütfen 1 veya daha büyük bir tam sayı girin.")


# --- 3. FONKSİYON: Logları analiz etme ve rapor.txt dosyasına yazma ---
def analiz_yap(kayitlar, esik):
    toplam = 0
    basarili = 0
    basarisiz = 0

    kullanicilar = []
    kullanici_hata = []

    ipler = []
    ip_hata = []

    gece_girisleri = []

    for kayit in kayitlar:
        tarih = kayit[0]
        saat = kayit[1]
        kullanici = kayit[2]
        ip = kayit[3]
        durum = kayit[4]

        toplam = toplam + 1

        # EKLENTİ 1: Gece girişi kontrolü (00:00 - 06:00)
        saat_sayisi = int(saat.split(":")[0])
        if saat_sayisi >= 0 and saat_sayisi < 6:
            gece_girisleri.append(tarih + " " + saat + " " + kullanici + " " + ip + " " + durum)
        elif saat == "06:00":
            gece_girisleri.append(tarih + " " + saat + " " + kullanici + " " + ip + " " + durum)

        # Başarılı ve başarısız girişleri sayma
        if durum == "BAŞARILI":
            basarili = basarili + 1
        elif durum == "BAŞARISIZ":
            basarisiz = basarisiz + 1

            # Kullanıcı bazında başarısız sayma
            if kullanici in kullanicilar:
                sira = kullanicilar.index(kullanici)
                kullanici_hata[sira] = kullanici_hata[sira] + 1
            else:
                kullanicilar.append(kullanici)
                kullanici_hata.append(1)

            # IP bazında başarısız sayma
            if ip in ipler:
                sira = ipler.index(ip)
                ip_hata[sira] = ip_hata[sira] + 1
            else:
                ipler.append(ip)
                ip_hata.append(1)

    # Başarısız oranı hesaplama
    if toplam > 0:
        oran = (basarisiz / toplam) * 100
    else:
        oran = 0

    # Ekrana yazdırma
    print("\n--- GÜVENLİK LOG ANALİZ RAPORU ---")
    print("Toplam Kayıt:", toplam)
    print("Başarılı Giriş:", basarili)
    print("Başarısız Giriş:", basarisiz)
    print("Başarısız Oranı: %", round(oran, 2))
    print("Eşik Değeri:", esik)

    print("\n--- ŞÜPHELİ IP ADRESLERİ ---")
    supheli_var_mi = False
    for i in range(len(ipler)):
        if ip_hata[i] >= esik:
            print("ŞÜPHELİ IP:", ipler[i], "-", ip_hata[i], "başarısız deneme")
            supheli_var_mi = True
    if supheli_var_mi == False:
        print("Eşik değerini aşan şüpheli IP bulunamadı.")

    print("\n--- KULLANICI BAZINDA BAŞARISIZ DENEMELER ---")
    for i in range(len(kullanicilar)):
        print(kullanicilar[i], ":", kullanici_hata[i], "hata")

    print("\n--- GECE GİRİŞLERİ (00:00 - 06:00) ---")
    for gece in gece_girisleri:
        print("[GECE]", gece)

    # rapor.txt dosyasına yazma ("w" modu)
    rapor = open("rapor.txt", "w", encoding="utf-8")
    rapor.write("--- GÜVENLİK LOG ANALİZ RAPORU ---\n")
    rapor.write("Toplam Kayıt: " + str(toplam) + "\n")
    rapor.write("Başarılı Giriş: " + str(basarili) + "\n")
    rapor.write("Başarısız Giriş: " + str(basarisiz) + "\n")
    rapor.write("Başarısız Oranı: %" + str(round(oran, 2)) + "\n")
    rapor.write("Eşik Değeri: " + str(esik) + "\n\n")

    rapor.write("--- ŞÜPHELİ IP ADRESLERİ ---\n")
    for i in range(len(ipler)):
        if ip_hata[i] >= esik:
            rapor.write("ŞÜPHELİ IP: " + ipler[i] + " - " + str(ip_hata[i]) + " başarısız deneme\n")

    rapor.write("\n--- GECE GİRİŞLERİ (00:00 - 06:00) ---\n")
    for gece in gece_girisleri:
        rapor.write("[GECE] " + gece + "\n")

    rapor.close()
    print("\nSonuçlar rapor.txt dosyasına kaydedildi!\n")


# --- 4. ANA PROGRAM VE MENÜ ---
print("Güvenlik Log Analizcisi Programına Hoş Geldiniz!")
tum_kayitlar = loglari_oku()

while True:
    print("====== ANA MENÜ ======")
    print("1 - Log Analizi Yap ve Rapor Oluştur")
    print("2 - Sadece Gece Girişlerini Göster")
    print("3 - Çıkış")

    secim = input("Seçiminiz (1-3): ")

    if secim == "1":
        esik = esik_degeri_al()
        analiz_yap(tum_kayitlar, esik)
    elif secim == "2":
        print("\n--- GECE GİRİŞLERİ (00:00 - 06:00) ---")
        for kayit in tum_kayitlar:
            saat = kayit[1]
            saat_sayisi = int(saat.split(":")[0])
            if (saat_sayisi >= 0 and saat_sayisi < 6) or saat == "06:00":
                print("[GECE]", kayit[0], kayit[1], kayit[2], kayit[3], kayit[4])
        print()
    elif secim == "3":
        print("Programdan çıkılıyor. İyi günler!")
        break
    else:
        print("Hatalı seçim! Lütfen 1, 2 veya 3 girin.\n")