#10' dan geriye sayma programı
sayi = 10
while sayi >= 1:
    print(sayi)
    sayi -= 1
    print("Kalkış!")
    #A sayısının toplamı
    A = int(input("Sayı yazınız: "))
    toplam = 0
    i = 1
    while i <= A:
        toplam += i
        i += 1
        print("Toplam:",toplam)
        break
   #Kullanıcının şifreyi doğru girmesi için verilen 3 hakkın programı.
    dogrusifre = "2026" 
    hakkınız = 3
    while hakkınız > 0:
        sifre = input("Şifrenizi girin lütfen:")
        if sifre == dogrusifre:
            print("Girişiniz başarılı:)")
            break
        else:
            hakkınız -= 1
            if hakkınız > 0:
                print(f"Hatalı giriş yapyınız! Kalan hakkınız: {hakkınız}")
            if hakkınız == 0:
                print("Hesabınız kilitlendi üzgünüz:(")
                #Kullanıcıdan 0 girene kadar 0 istediğim ve 0 verince tüm sayıları topladığım program
                toplam = 0
                while True:
                    sayi = int(input("Sayınızı girin: "))
                    if sayi == 0:
                        break
                    toplam += sayi
                print("Girilen sayıların tolamı:",toplam)
                #2'den 20' kadar olan çift sayıları yazdırma
                i = 2
                while i <= 20:
                    print(i)
                    i = i + 2