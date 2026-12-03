
kitaplar = [
    {
        "ad": "Kürk Mantolu Madonna",
        "yazar": "Sabahattin Ali",
        "toplam_stok": 4,
        "mevcut_stok": 4
    },
    {
        "ad": "1984",
        "yazar": "George Orwell",
        "toplam_stok": 3,
        "mevcut_stok": 3
    },
    {
        "ad": "Simyacı",
        "yazar": "Paulo Coelho",
        "toplam_stok": 5,
        "mevcut_stok": 5
    },
    {
        "ad": "Suç ve Ceza",
        "yazar": "Dostoyevski",
        "toplam_stok": 2,
        "mevcut_stok": 2
    },
    {
        "ad": "Sefiller",
        "yazar": "Victor Hugo",
        "toplam_stok": 3,
        "mevcut_stok": 3
    }
]


def menu_goster():
    print("\n===== KÜTÜPHANE YÖNETİM SİSTEMİ =====")
    print("1. Tüm kitapları listele")
    print("2. Kitap ara")
    print("3. Kitap ödünç al")
    print("4. Kitap iade et")
    print("5. Kütüphane istatistikleri")
    print("6. Çıkış")


def kitaplari_listele():
    print("\n--- KİTAP LİSTESİ ---")

    for i in range(len(kitaplar)):
        kitap = kitaplar[i]

        print("\nKitap No:", i + 1)
        print("Adı:", kitap["ad"])
        print("Yazar:", kitap["yazar"])
        print("Mevcut Stok:", kitap["mevcut_stok"])

        if kitap["mevcut_stok"] == 0:
            print("Durum: Stokta yok")
        else:
            print("Durum: Mevcut")


def kitap_ara():
    aranan = input("Aranacak kitap adı: ").lower()
    bulundu = False

    for kitap in kitaplar:
        if aranan in kitap["ad"].lower():
            print("\nKitap:", kitap["ad"])
            print("Yazar:", kitap["yazar"])
            print("Stok:", kitap["mevcut_stok"])
            bulundu = True

    if bulundu == False:
        print("Aradığınız kitap bulunamadı.")


def kitap_odunc_al():
    kitaplari_listele()

    secim = input("\nAlmak istediğiniz kitap numarası: ")

    if secim.isdigit() == False:
        print("Geçerli bir numara giriniz.")
        return

    numara = int(secim)

    if numara < 1 or numara > len(kitaplar):
        print("Geçersiz kitap numarası.")
        return

    kitap = kitaplar[numara - 1]

    if kitap["mevcut_stok"] > 0:
        kitap["mevcut_stok"] -= 1

        print("Kitap başarıyla ödünç alındı.")
        print("Kitap:", kitap["ad"])
        print("Kalan stok:", kitap["mevcut_stok"])
    else:
        print("Bu kitap şu anda stokta yok.")


def kitap_iade_et():
    kitaplari_listele()

    secim = input("\nİade edilecek kitap numarası: ")

    if secim.isdigit() == False:
        print("Geçerli bir numara giriniz.")
        return

    numara = int(secim)

    if numara < 1 or numara > len(kitaplar):
        print("Geçersiz kitap numarası.")
        return

    kitap = kitaplar[numara - 1]

    if kitap["mevcut_stok"] < kitap["toplam_stok"]:
        kitap["mevcut_stok"] += 1

        print("Kitap başarıyla iade edildi.")
        print("Kitap:", kitap["ad"])
        print("Güncel stok:", kitap["mevcut_stok"])
    else:
        print("Bu kitabın tüm kopyaları zaten kütüphanede.")


def istatistik_goster():
    toplam_kitap = 0
    mevcut_kitap = 0
    stogu_biten = 0

    for kitap in kitaplar:
        toplam_kitap += kitap["toplam_stok"]
        mevcut_kitap += kitap["mevcut_stok"]

        if kitap["mevcut_stok"] == 0:
            stogu_biten += 1

    odunc_verilen = toplam_kitap - mevcut_kitap

    print("\n--- KÜTÜPHANE İSTATİSTİKLERİ ---")
    print("Farklı kitap sayısı:", len(kitaplar))
    print("Toplam kitap:", toplam_kitap)
    print("Mevcut kitap:", mevcut_kitap)
    print("Ödünç verilen:", odunc_verilen)
    print("Stokta olmayan kitap türü:", stogu_biten)


def main():
    while True:
        menu_goster()

        secim = input("\nSeçiminiz (1-6): ")

        if secim == "1":
            kitaplari_listele()

        elif secim == "2":
            kitap_ara()

        elif secim == "3":
            kitap_odunc_al()

        elif secim == "4":
            kitap_iade_et()

        elif secim == "5":
            istatistik_goster()

        elif secim == "6":
            print("Program kapatılıyor...")
            break

        else:
            print("Geçersiz seçim! Tekrar deneyiniz.")


main()
