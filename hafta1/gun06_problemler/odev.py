#Kullanıcıdan N olıo 1'den n'ye kadar olan asal sayıları yan yana yazdırdığımız ve kaç tane olduğunu söylediğimiz program.
n = int(input("Sayı giriniz lütfen:"))
if n <= 1:
    print("Asal sayı değil")
else:
    sayac=0
    for i in range (2,n+1):
        asal=True
        for bolen in range(2,i):
            if i % bolen == 0:
                asal = False
                break
        if asal:
            print(i , end=" ")
            sayac += 1
    print("Toplam asal sayı",sayac)
    #Mükemmel sayı
    sayac = 0
    sayi=1
    while sayi <= 1000:
        toplam = 0
        for bolen in range(1,sayi):
            if sayi % bolen == 0:
                toplam += bolen
        if toplam == sayi:
            print(sayi,end=" ")
            sayac +=1
        sayi +=1
    print("Toplam mükemmel sayı:",sayac)