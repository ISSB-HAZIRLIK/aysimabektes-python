#Kaç kez döneceği belli olan for döngüsü
for i in range(1,11):
    print(i)
    #İsmi harflerine ayırma 
    for isim in "Aysima":
        print(isim)
        #Daha hızlı toplama işlemi
        toplam = 1
        for i in range(2,5):
            toplam += i
            print(toplam)
            #Yan yana yazmak için "end" kullanıyoruz(İsim yazarken)
            for i in "AYSİMA":
                print(i,end="")
                #Sayıları yan yana yazarken 
            for i in range(1,3):
                    print(i,end="")
                    #İç içe döngü
                    for i in range(2,5):
                         for a in range(2,6):
                              print(i,a)