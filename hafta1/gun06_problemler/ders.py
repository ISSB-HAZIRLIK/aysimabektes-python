#Sayaç kalıbı belirli koşulu sağlayan elemanların kaç tane olduğunu saymak için kullanırız.
sayac = 1
for i in range(1,101):
    if i % 3 == 0:
        sayac += 1
    print(sayac, end=" ")
    #Girilen sayıyı değerler arasında en büyük olanı güncelleyerek saklar.
    enbuyuk =int(input("Sayi:"))
    for i in range(5):
        sayi = int(input("Sayı:"))
        if sayi > enbuyuk:
            enbuyuk = sayi
            print("En büyük:",enbuyuk)
            #Aranan kalıbı en az bir kez gerçekleşip gerçekleşmediğini kontrol eder.
            negatifvar = False
            for i in range(5):
                sayi = int(input("Sayı:"))
                if sayi < 0:
                    negatifvar=True
                if negatifvar:
                    print("Negatif sayı var.")
                else:
                    print("Negatif sayı yok.")
                   