import random
#10 kez zar atalım ve kaç kez 6 gelir.
iki = 0
for s in range(10):
    zar =random.randint(1,6)
    print("Atış",s + 1,":",zar)
    if zar == 6:
        iki += 1
        print("6 gelme ihtimali:", iki)
        #100 kere yazı tura
        yazi=0
        tura=0
        for i in range(101):
            if random.randint(0,1)==0:
                yazi += 1
            else:
                tura += 1
                print("Yazı:", yazi,"Tura:",tura)
                #6 haneli doğrulama kodu
                kod =random.randint(100,99)
                print("Doğrulama kodu:",kod)