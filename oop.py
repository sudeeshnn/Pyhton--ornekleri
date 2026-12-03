# =====================================================================
# 1. KARGO SINIFLARI (KALITIM VE ÇOK BİÇİMLİLİK - ADIM 4)
# =====================================================================
class Shipping:
    """Tüm kargo türleri için ana (base) sınıf."""
    def __init__(self, distance):
        if distance < 0:
            raise ValueError("Mesafe negatif olamaz!")
        self.distance = distance

    def calculate_fee(self):
        # Alt sınıflar bu metodu kendi kurallarına göre ezecek (override)
        return 0


class StandardShipping(Shipping):
    """Standart kargo ücretlendirme sınıfı."""
    def calculate_fee(self):
        if self.distance <= 50:
            return 40
        elif self.distance <= 200:
            return 100
        else:
            return 180


class ExpressShipping(Shipping):
    """Ekspres kargo ücretlendirme sınıfı."""
    def calculate_fee(self):
        if self.distance <= 50:
            return 80
        elif self.distance <= 200:
            return 180
        else:
            return 300


# =====================================================================
# 2. MÜŞTERİ SINIFI (KAPSÜLLEME - ADIM 2)
# =====================================================================
class Customer:
    def __init__(self, customer_id, full_name, city, phone):
        # Çift alt çizgi (__) ile dışarıdan doğrudan değiştirmeyi engelliyoruz
        self.__customer_id = customer_id
        self.full_name = full_name
        self.city = city
        self.phone = phone
        self.orders = []  # Müşteriye ait sipariş numaraları burada tutulacak

    @property
    def customer_id(self):
        """Müşteri ID'sinin sadece okunabilmesini sağlar (değiştirilemez)."""
        return self.__customer_id

    def add_order(self, order_id):
        self.orders.append(order_id)

    def show_info(self):
        print(f"Müşteri No: {self.__customer_id} | Ad Soyad: {self.full_name} | "
              f"Şehir: {self.city} | Tel: {self.phone} | Siparişler: {self.orders}")


# =====================================================================
# 3. SİPARİŞ SINIFI (VERİ DOĞRULAMA VE DURUM YÖNETİMİ - ADIM 3 & 6)
# =====================================================================
class Order:
    def __init__(self, order_id, customer_id, product_name, unit_price, quantity, distance, shipping_type):
        # Negatif değer kontrolleri
        if unit_price < 0:
            raise ValueError("Birim fiyat negatif olamaz!")
        if quantity <= 0:
            raise ValueError("Adet sıfır veya negatif olamaz!")
        if distance < 0:
            raise ValueError("Mesafe negatif olamaz!")

        self.__order_id = order_id
        self.customer_id = customer_id
        self.product_name = product_name
        self.unit_price = unit_price
        self.quantity = quantity
        self.distance = distance
        self.shipping_type = shipping_type.lower()
        self.status = "Hazırlanıyor"  # Varsayılan başlangıç durumu

        # Kargo türüne göre ilgili sınıfı seçip ücreti hesaplıyoruz (Polymorphism)
        if self.shipping_type == "standart":
            shipping_obj = StandardShipping(distance)
        elif self.shipping_type == "ekspres":
            shipping_obj = ExpressShipping(distance)
        else:
            raise ValueError("Geçersiz kargo türü! ('standart' veya 'ekspres' olmalı)")

        self.shipping_fee = shipping_obj.calculate_fee()

    @property
    def order_id(self):
        return self.__order_id

    def calculate_product_total(self):
        """Sadece ürünlerin toplam tutarını hesaplar."""
        return self.unit_price * self.quantity

    def calculate_grand_total(self):
        """Ürün tutarı + kargo ücretini hesaplar."""
        return self.calculate_product_total() + self.shipping_fee

    def update_status(self, new_status):
        """Adım 6'daki durum geçiş kurallarını uygular."""
        if self.status in ["Teslim Edildi", "İptal Edildi"]:
            print(f"Hata: '{self.status}' durumundaki bir sipariş güncellenemez!")
            return False

        # Kural: Hazırlanıyor -> Kargoya Verildi -> Teslim Edildi sırası bozulamaz
        if self.status == "Hazırlanıyor" and new_status == "Kargoya Verildi":
            self.status = new_status
            print(f"Sipariş {self.__order_id} durumu '{new_status}' olarak güncellendi.")
            return True
        elif self.status == "Kargoya Verildi" and new_status == "Teslim Edildi":
            self.status = new_status
            print(f"Sipariş {self.__order_id} durumu '{new_status}' olarak güncellendi.")
            return True
        else:
            print(f"Geçersiz durum geçişi! ({self.status} -> {new_status} yapılamaz)")
            return False

    def cancel_order(self):
        """Adım 8: Sadece 'Hazırlanıyor' durumundaki siparişler iptal edilebilir."""
        if self.status == "Hazırlanıyor":
            self.status = "İptal Edildi"
            print(f"Sipariş {self.__order_id} başarıyla iptal edildi.")
            return True
        else:
            print(f"İptal başarısız! Sipariş şu an '{self.status}' aşamasında.")
            return False

    def show_details(self):
        # Binlik ayırıcı olarak nokta kullanmak için formatlama yapıyoruz (Örn: 50.000)
        p_total = f"{self.calculate_product_total():,.0f}".replace(",", ".")
        s_fee = f"{self.shipping_fee:,.0f}".replace(",", ".")
        g_total = f"{self.calculate_grand_total():,.0f}".replace(",", ".")

        print(f"Sipariş No: {self.__order_id} | Müşteri No: {self.customer_id} | Ürün: {self.product_name} ({self.quantity} adet)")
        print(f"Ürün Tutarı: {p_total} TL | Kargo ({self.shipping_type}): {s_fee} TL | Toplam: {g_total} TL | Durum: {self.status}")
        print("-" * 75)


# =====================================================================
# 4. YÖNETİM VE RAPORLAMA SİSTEMİ (ADIM 5, 7, 8, 9)
# =====================================================================
class CargoManagementSystem:
    def __init__(self):
        self.customers = {}  # {101: Customer_Nesnesi} şeklinde hızlı arama için sözlük
        self.orders = {}     # {1001: Order_Nesnesi}
        self.next_customer_id = 101
        self.next_order_id = 1001

    def create_customer(self):
        print("\n--- Yeni Müşteri Oluştur ---")
        name = input("Ad soyad: ").strip()
        city = input("Şehir: ").strip()
        phone = input("Telefon: ").strip()

        if not name or not city or not phone:
            print("Hata: Tüm alanlar doldurulmalıdır!")
            return

        new_customer = Customer(self.next_customer_id, name, city, phone)
        self.customers[self.next_customer_id] = new_customer
        print(f"Müşteri başarıyla oluşturuldu! Müşteri Numaranız: {self.next_customer_id}")
        self.next_customer_id += 1

    def create_order(self):
        print("\n--- Yeni Sipariş Oluştur ---")
        try:
            cust_id = int(input("Müşteri numarası: "))
            if cust_id not in self.customers:
                print("Hata: Bu numaraya kayıtlı bir müşteri bulunamadı!")
                return

            product_name = input("Ürün adı: ").strip()
            unit_price = float(input("Birim fiyat: "))
            quantity = int(input("Adet: "))
            distance = float(input("Mesafe (km): "))
            shipping_type = input("Kargo türü (standart/ekspres): ").strip().lower()

            new_order = Order(
                self.next_order_id, cust_id, product_name,
                unit_price, quantity, distance, shipping_type
            )

            # Siparişi sisteme ve müşterinin kendi listesine kaydet
            self.orders[self.next_order_id] = new_order
            self.customers[cust_id].add_order(self.next_order_id)

            print("\nSipariş başarıyla oluşturuldu!\n")
            p_total = f"{new_order.calculate_product_total():,.0f}".replace(",", ".")
            s_fee = f"{new_order.shipping_fee:,.0f}".replace(",", ".")
            g_total = f"{new_order.calculate_grand_total():,.0f}".replace(",", ".")

            print(f"Sipariş No: {self.next_order_id}")
            print(f"Ürün tutarı: {p_total} TL")
            print(f"Kargo ücreti: {s_fee} TL")
            print(f"Toplam: {g_total} TL")
            print(f"Durum: {new_order.status}")

            self.next_order_id += 1

        except ValueError as e:
            print(f"Giriş Hatası: {e}")

    def list_orders(self):
        print("\n--- Tüm Siparişler ---")
        if not self.orders:
            print("Sistemde henüz kayıtlı sipariş bulunmuyor.")
            return
        for order in self.orders.values():
            order.show_details()

    def update_order_status(self):
        print("\n--- Sipariş Durumu Güncelle ---")
        try:
            order_id = int(input("Sipariş numarası: "))
            if order_id not in self.orders:
                print("Hata: Sipariş bulunamadı!")
                return

            order = self.orders[order_id]
            print(f"Mevcut Durum: {order.status}")
            print("Yeni durum seçin: 1. Kargoya Verildi | 2. Teslim Edildi")
            choice = input("Seçim (1/2): ").strip()

            if choice == "1":
                order.update_status("Kargoya Verildi")
            elif choice == "2":
                order.update_status("Teslim Edildi")
            else:
                print("Geçersiz seçim!")
        except ValueError:
            print("Hata: Lütfen geçerli bir sipariş numarası girin.")

    def search_order(self):
        print("\n--- Sipariş Ara ---")
        try:
            order_id = int(input("Aranacak sipariş numarası: "))
            if order_id in self.orders:
                self.orders[order_id].show_details()
            else:
                print("Bu numaraya ait sipariş bulunamadı.")
        except ValueError:
            print("Hata: Sayısal bir değer girmelisiniz.")

    def cancel_order(self):
        print("\n--- Sipariş İptal Et ---")
        try:
            order_id = int(input("İptal edilecek sipariş numarası: "))
            if order_id in self.orders:
                self.orders[order_id].cancel_order()
            else:
                print("Sipariş bulunamadı.")
        except ValueError:
            print("Hata: Sayısal bir değer girmelisiniz.")

    def calculate_shipping_only(self):
        print("\n--- Kargo Ücreti Hesapla ---")
        try:
            distance = float(input("Mesafe (km): "))
            s_type = input("Kargo türü (standart/ekspres): ").strip().lower()

            if s_type == "standart":
                fee = StandardShipping(distance).calculate_fee()
            elif s_type == "ekspres":
                fee = ExpressShipping(distance).calculate_fee()
            else:
                print("Hata: Kargo türü 'standart' veya 'ekspres' olmalıdır.")
                return

            print(f"Hesaplanan Kargo Ücreti: {fee} TL")
        except ValueError as e:
            print(f"Hata: {e}")

    def customer_order_history(self):
        print("\n--- Müşteri Sipariş Geçmişi ---")
        try:
            cust_id = int(input("Müşteri numarası: "))
            if cust_id not in self.customers:
                print("Müşteri bulunamadı.")
                return

            customer = self.customers[cust_id]
            customer.show_info()
            if not customer.orders:
                print("Bu müşterinin henüz siparişi yok.")
                return

            print("\nSipariş Detayları:")
            for o_id in customer.orders:
                self.orders[o_id].show_details()
        except ValueError:
            print("Hata: Sayısal bir müşteri numarası girin.")

    def show_statistics(self):
        """Adım 9: Sistem istatistiklerini ve raporunu hesaplar."""
        print("\n===== SİSTEM İSTATİSTİKLERİ =====")
        total_customers = len(self.customers)
        total_orders = len(self.orders)

        active_orders = 0
        delivered_orders = 0
        cancelled_orders = 0
        total_revenue = 0.0
        non_cancelled_totals = []

        for order in self.orders.values():
            if order.status in ["Hazırlanıyor", "Kargoya Verildi"]:
                active_orders += 1
            elif order.status == "Teslim Edildi":
                delivered_orders += 1
                total_revenue += order.calculate_grand_total()
            elif order.status == "İptal Edildi":
                cancelled_orders += 1

            # İptal olmayan siparişlerin tutarlarını ortalama ve en yüksek hesaplaması için topluyoruz
            if order.status != "İptal Edildi":
                non_cancelled_totals.append(order.calculate_grand_total())

        # Sıfıra bölünme (ZeroDivisionError) hatasını önlemek için kontrol
        avg_order = (sum(non_cancelled_totals) / len(non_cancelled_totals)) if non_cancelled_totals else 0
        max_order = max(non_cancelled_totals) if non_cancelled_totals else 0

        print(f"Toplam Müşteri        : {total_customers}")
        print(f"Toplam Sipariş        : {total_orders}")
        print(f"Aktif Sipariş         : {active_orders}")
        print(f"Teslim Edilen Sipariş : {delivered_orders}")
        print(f"İptal Edilen Sipariş  : {cancelled_orders}")
        print(f"Toplam Ciro           : {total_revenue:,.2f} TL")
        print(f"Ortalama Sipariş Tutarı: {avg_order:,.2f} TL")
        print(f"En Yüksek Sipariş     : {max_order:,.2f} TL")
        print("=" * 33)


# =====================================================================
# 5. ANA PROGRAM DÖNGÜSÜ (ADIM 1)
# =====================================================================
def main():
    system = CargoManagementSystem()

    while True:
        print("\n===== KARGO YÖNETİM SİSTEMİ =====")
        print("1. Müşteri oluştur")
        print("2. Yeni sipariş oluştur")
        print("3. Siparişleri listele")
        print("4. Sipariş durumunu güncelle")
        print("5. Sipariş ara")
        print("6. Sipariş iptal et")
        print("7. Kargo ücreti hesapla")
        print("8. Müşteri sipariş geçmişi")
        print("9. Sistem istatistikleri")
        print("10. Çıkış (veya 0)")

        choice = input("Seçiminiz: ").strip()

        if choice == "1":
            system.create_customer()
        elif choice == "2":
            system.create_order()
        elif choice == "3":
            system.list_orders()
        elif choice == "4":
            system.update_order_status()
        elif choice == "5":
            system.search_order()
        elif choice == "6":
            system.cancel_order()
        elif choice == "7":
            system.calculate_shipping_only()
        elif choice == "8":
            system.customer_order_history()
        elif choice == "9":
            system.show_statistics()
        elif choice in ["10", "0"]:
            print("Sistemden çıkılıyor. İyi günler!")
            break
        else:
            print("Uyarı: Geçersiz bir seçenek girdiniz! Lütfen 1-10 arası bir değer girin.")


if __name__ == "__main__":
    main()