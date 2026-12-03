#1'den 10'a kadar olan dayıların küp'ü (karesinde i**2 yazıp karesini alıyoruz küpde ise i**3 olarak a-yazıyoruz.)
for i in range(1,10):
    küpü = i**3
    print(f"{i}'nin karesi:{küpü}")
    #Çarpım tablosu
    sayi = 5
    for s in range(1,11):
        print(f"{sayi} x {s} = {sayi*s} ")
        #1- 100' e kadar olan sayıların 7'nin katları
        sayi=7
        for a in range(1,15):
            print(sayi * a, end=" ")
            #Girilen kelimede kaçtane "a" harfi vardır?
            kelime = input("Bir kelime giriniz:")
            sayac=0
            for harf in kelime:
                if harf == "a" or harf =="A":
                    sayac += 1
                    print(f"{kelime} kelimesinde {sayac} tane 'a'harfi var")
                    #ortalaması hesaplama
                    n =int(input("Kaç tane not gireceksiniz:"))
                    toplam=0
                    for i in range(1, n + 1 ):
                     notdegeri = float(input(f"{i}.notunuzu girin:"))
                     toplam  += notdegeri
                    ortalama = toplam / n
                    print(f"{n} notunuzun ortalaması:{ortalama}")

           