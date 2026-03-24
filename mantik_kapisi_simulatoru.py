# =============================================================
# PROJE: Dijital Mantık Kapısı Simülatörü
# GELİŞTİREN: Arzu Güngör
# AÇIKLAMA: AND, OR ve NOT kapılarının temel mantığını 
#           simüle eden etkileşimli bir program.
# =============================================================

def and_kapisi(a, b):
    return int(a and b)

def or_kapisi(a, b):
    return int(a or b)

def not_kapisi(a):
    return int(not a)

def giris_al(prompt):
    while True:
        try:
            deger = int(input(prompt))
            if deger == 0 or deger == 1:
                return deger
            else:
                print("HATA: Lütfen sadece 0 veya 1 giriniz!")
        except ValueError:
            print("HATA: Geçersiz karakter! Lütfen 0 veya 1 giriniz.")

print("=== Mantık Kapısı Simülatörüne Hoş Geldiniz ===")
print("Ders: Dijital Mantık (Eskişehir Teknik Üniversitesi)\n")

while True:
    print("\n--- Bir Kapı Seçiniz ---")
    print("1. AND (VE) Kapısı")
    print("2. OR (VEYA) Kapısı")
    print("3. NOT (DEĞİL) Kapısı")
    print("4. Çıkış")

    secim = input("Seçiminiz (1-4): ")

    if secim == '4':
        print("Görüşmek üzere!")
        break

    if secim == '1':
        print("\n[AND Kapısı Seçildi]")
        g1 = giris_al("Birinci giriş (A): ")
        g2 = giris_al("İkinci giriş (B): ")
        print(f"ÇIKTI (A AND B): {and_kapisi(g1, g2)}")

    elif secim == '2':
        print("\n[OR Kapısı Seçildi]")
        g1 = giris_al("Birinci giriş (A): ")
        g2 = giris_al("İkinci giriş (B): ")
        print(f"ÇIKTI (A OR B): {or_kapisi(g1, g2)}")

    elif secim == '3':
        print("\n[NOT Kapısı Seçildi]")
        g1 = giris_al("Giriş (A): ")
        print(f"ÇIKTI (NOT A): {not_kapisi(g1)}")

    else:
        print("HATA: Geçersiz seçim, lütfen tekrar deneyiniz.")
