#1'den 30'a kadar olan sayıların 3'e bölümleri Fizz,5'e bölümleri Buzz her ikisine bölümleri FizzBuzz.
for i in range(1,31):
  if i % 3 == 0 and i % 5 == 0:
    print("FizzBuzz")
  elif i % 3 == 0:
    print("Fizz")
  elif i % 5 == 0:
    print("Buzz")
  else:
    print(i)
    #Faktöriel bulma
    f= int(input("Sayı giriniz:"))
    faktoriel = 1
    for i in range(1,f+1):
      faktoriel *=1
      print(f"{f}!={faktoriel}")
      #Basamak toplamı
      sayi = int(input("Basamak toplamı için sayı giriniz:"))
      toplam=0
      while sayi >0:
        basamak = sayi % 10
        toplam += basamak
        sayi //=10
        print("Basamak toplamı:",toplam)
       # Asal sayı
    asal= True
    sayi=int(input("Bir sayı giriniz:"))
    if sayi <=1:
      print("Asal sayı değil.")
    else:
      for i in range (2,sayi):
        if sayi % i == 0:
          asal =False
          if asal:
            print("Asal sayı.")
          else:
            print("Asal sayı değil.")
            #Kullanıcıdan 3 sayı alıp,en büyüğünü if ile yazdığım program.
            hakk =3
            while hakk > 0:
              for sayi in range(1,4):
                if sayi >= 5:
                  print("Sayı 5'den büyük")
                else:
                  print("Sayı 5'den küçük")
                  hakk -= 1
                  #Yıldız merdiveni
                  n =1
                  while n <=4:
                    print("*"*n)
                    n += 1
                    
      
