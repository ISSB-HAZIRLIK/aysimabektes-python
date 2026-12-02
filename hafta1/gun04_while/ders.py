#6'şar sayma
i = 1
while i <= 2:
    print(i)
    i = i + 1
    #Doğrulama kodu kontrol
    dogrulamakodu = input("Doğrulama kodunuzu girin:")
    while dogrulamakodu != "12345789":
        print("Yanlış,tekrar deneyiniz.")
        dogrulamakodu = input("Doğrulama kodu:")
        print("Doğrulama kodu doğru hoş geldiniz!")
  #Döngü bitirme
    while True:
      cevap = input("Çıkmak için q yazınız:")
      if cevap == "q":
           print("Döngü bitti.")
           break
#Toplam biriktirme
toplam = 5
i = 15
while i <= 20:
 toplam += i
 i += 15
print(toplam)
