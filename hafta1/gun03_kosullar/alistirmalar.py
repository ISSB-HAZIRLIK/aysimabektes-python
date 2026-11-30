#a)Sayının pozitif mi negatif mi ya da sıfırmı olduğunu kontrol eden program
sayi=int(input("Bir sayı girin:"))
if sayi > 0 :
 print("Pozitif")
elif sayi < 0:
 print("Negatif")
else:
 print("Sıfır")
#b)Sayını tek mi çiftmi anladığımız program
 sayitc=int(input("Tek ya da Çift olup olmadığını kontrol etmek için sayı giriniz:"))
 if sayitc % 2 == 0:
  print("Çift")
 else:
  print("Tek")
  #c)Girişin başarılı olduğu bir kullanıcı adı ve şifre programı yazalım
  kullanici=input("Kullanıcı adı:")
  sifre=input("Şifre:")
  if kullanici == "admin" and sifre =="12345":
   print("Giriş başarılı")
  else:
   print("Hatalı")
   #d)Haftasonu olduğunu belirten bir program
   gun=input("gün girin:")
   if gun == "Cumartesi" or gun == "Pazar":
    print("Hafta sonu")
   else:
    print("Hafta içi")
    #e)Artık yıl kontrol programı
    yil = int(input("Yıl girin:"))
    if (yil % 4 == 0 and yil % 100 != 0) or (yil % 400 == 0):
     print("Artık yıl")
    else:
     print("Artık yıl değil")