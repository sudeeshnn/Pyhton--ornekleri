
# AKILLI ETKİNLİK BİLET SATIŞ SİSTEMİ

# 1. ETKİNLİK BİLGİLERİ

etkinlikler = [
    "Rock Konseri",
    "Tiyatro Gösterisi",
    "Teknoloji Zirvesi"
]

fiyatlar = [850, 450, 600]
kontenjanlar = [40, 25, 60]
yas_sinirlari = [18, 12, 15]

vip_katsayilari = (1.8,)

# 2. KULLANICI BİLGİLERİ

print("===== BİLET SATIŞ SİSTEMİ =====")

ad = input("Adınız ve soyadınız: ")
yas = int(input("Yaşınız: "))
ogrenci_cevap = input("Öğrenci misiniz? (evet/hayır): ")
butce = float(input("Bütçeniz (TL): "))

ogrenci_cevap = ogrenci_cevap.lower()

ogrenci_mi = ogrenci_cevap == "evet"

# 3. KULLANICI BİLGİLERİNİ KONTROL ET

if yas <= 0:
    print("HATA: Geçersiz yaş bilgisi!")

elif butce < 0:
    print("HATA: Bütçe negatif olamaz!")

elif ogrenci_cevap != "evet" and ogrenci_cevap != "hayır":
    print("HATA: Öğrenci bilgisi evet veya hayır olmalı!")

else:

    # 4. ETKİNLİK SEÇİMİ

    print("\n===== ETKİNLİKLER =====")

    print("1 -", etkinlikler[0], "-", fiyatlar[0], "TL")
    print("2 -", etkinlikler[1], "-", fiyatlar[1], "TL")
    print("3 -", etkinlikler[2], "-", fiyatlar[2], "TL")

    secim = int(input("Etkinlik numarası: "))

    if secim < 1 or secim > 3:
        print("HATA: Geçersiz etkinlik seçimi!")

    else:

        indeks = secim - 1

        etkinlik_adi = etkinlikler[indeks]
        temel_fiyat = fiyatlar[indeks]
        kontenjan = kontenjanlar[indeks]
        minimum_yas = yas_sinirlari[indeks]

        print("\nSeçilen etkinlik:", etkinlik_adi)
        print("Kontenjan:", kontenjan)
        print("Yaş sınırı:", minimum_yas)

        # 5. YAŞ KONTROLÜ

        if yas < minimum_yas:
            print("HATA: Bu etkinliğe katılmak için")
            print("en az", minimum_yas, "yaşında olmalısınız.")

        else:

            # 6. BİLET TÜRÜ

            print("\n===== BİLET TÜRLERİ =====")

            print("1 - Standart:", temel_fiyat, "TL")
            print("2 - VIP:", temel_fiyat * vip_katsayilari[0], "TL")

            tur_secimi = int(input("Bilet türü seçiniz: "))

            if tur_secimi != 1 and tur_secimi != 2:
                print("HATA: Geçersiz bilet türü!")

            else:

                if tur_secimi == 1:
                    bilet_turu = "Standart"
                    birim_fiyat = temel_fiyat
                else:
                    bilet_turu = "VIP"
                    birim_fiyat = temel_fiyat * vip_katsayilari[0]

                # 7. BİLET ADEDİ

                adet = int(input("Kaç bilet almak istiyorsunuz? "))

                if adet < 1:
                    print("HATA: En az 1 bilet almalısınız!")

                elif adet > 4:
                    print("HATA: En fazla 4 bilet alabilirsiniz!")

                elif adet > kontenjan:
                    print("HATA: Yeterli kontenjan yok!")
                    print("Mevcut kontenjan:", kontenjan)

                else:

                    # 8. ARA TOPLAM

                    ara_toplam = birim_fiyat * adet

                    # 9. ÖĞRENCİ İNDİRİMİ

                    if ogrenci_mi and bilet_turu == "Standart":
                        ogrenci_indirimi = ara_toplam * 0.15
                    else:
                        ogrenci_indirimi = 0

                    indirim_sonrasi = ara_toplam - ogrenci_indirimi

                    # 10. EK ALIŞVERİŞ İNDİRİMİ

                    if indirim_sonrasi >= 2000:
                        ek_indirim_orani = 0.10

                    elif indirim_sonrasi >= 1000:
                        ek_indirim_orani = 0.05

                    else:
                        ek_indirim_orani = 0

                    ek_indirim = indirim_sonrasi * ek_indirim_orani

                    toplam_tutar = indirim_sonrasi - ek_indirim

                    print("\n===== ÖDEME BİLGİLERİ =====")
                    print("Ara toplam:", ara_toplam, "TL")
                    print("Öğrenci indirimi:", ogrenci_indirimi, "TL")
                    print("Ek indirim:", ek_indirim, "TL")
                    print("Ödenecek tutar:", toplam_tutar, "TL")

                    # 11. BÜTÇE KONTROLÜ

                    if butce < toplam_tutar:
                        print("\nÖDEME BAŞARISIZ!")
                        print("Bütçeniz:", butce, "TL")
                        print("Eksik tutar:", toplam_tutar - butce, "TL")

                    else:

                        kalan_butce = butce - toplam_tutar
                        kalan_kontenjan = kontenjan - adet

                        kontenjanlar[indeks] = kalan_kontenjan

                        if butce == toplam_tutar:
                            print("\nBütçenizin tamamını kullandınız.")
                        else:
                            print("\nÖdeme başarılı!")
                            print("Kalan bütçe:", kalan_butce, "TL")

                        # 12. SİPARİŞ SÖZLÜĞÜ

                        siparis = {
                            "musteri": ad,
                            "etkinlik": etkinlik_adi,
                            "bilet_turu": bilet_turu,
                            "adet": adet,
                            "ara_toplam": ara_toplam,
                            "ogrenci_indirimi": ogrenci_indirimi,
                            "ek_indirim": ek_indirim,
                            "toplam": toplam_tutar,
                            "kalan_butce": kalan_butce,
                            "kalan_kontenjan": kalan_kontenjan
                        }

                        # 13. SİPARİŞ FİŞİ

                        print("\n========== BİLET FİŞİ ==========")

                        print("Müşteri:", siparis["musteri"])
                        print("Etkinlik:", siparis["etkinlik"])
                        print("Bilet Türü:", siparis["bilet_turu"])
                        print("Bilet Adedi:", siparis["adet"])

                        print("--------------------------------")

                        print("Ara Toplam:",
                              "%.2f" % siparis["ara_toplam"], "TL")

                        print("Öğrenci İndirimi:",
                              "%.2f" % siparis["ogrenci_indirimi"], "TL")

                        print("Ek İndirim:",
                              "%.2f" % siparis["ek_indirim"], "TL")

                        print("--------------------------------")

                        print("TOPLAM:",
                              "%.2f" % siparis["toplam"], "TL")

                        print("Kalan Bütçe:",
                              "%.2f" % siparis["kalan_butce"], "TL")

                        print("Kalan Kontenjan:",
                              siparis["kalan_kontenjan"])

                        print("\nSipariş başarıyla tamamlandı!")
                        print("================================")
