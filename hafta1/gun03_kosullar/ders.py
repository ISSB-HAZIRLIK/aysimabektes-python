#Girilen puana göre geçip kalmayı kontrol eden program
puan= int(input("Puanın:"))
if puan >= 50:
    print("Geçtin")
else:
    print("Kaldın")
 #Girilen yaşa göre çıktı
    yas=int(input("Yaşın:"))
    if yas < 13:
        print("Çocuk")
    elif yas < 18:
        print("Genç")
    else:
        print("Yetişkin")
        #İki  sayının eşit olup olmadığını ve büyük olanı kontrol eden program
        a =int(input("Birinci sayı:"))
        b =int(input("İkinci sayı:"))
        if a == b:
            print("İki sayı eşit")
        elif a > b :
            print("Birinci sayı daha büyük")
        else:
            print("İkinci sayı daha büyük")
            #Hem yaş bakiye  koşulunun  birlikte sağlanmasını kontrol eden program
            yas= int(input("Yaşın:"))
            bakiye= int(input("Bakiyen:"))
            if yas >= 18 and bakiye >= 100:
                print("Giriş yapılabilir")
            else:
                print("Koşullar sağlanmadı")