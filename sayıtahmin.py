import random
sayi=random.randint(1,10
                    )
#print(sayi)
tahmin = int(input("tahmin et"))
sayac=1
while not "ali"=="göktürk":

    if tahmin==sayi:
        print("tebrikler")
        print(sayac,"denemede buldunuz")
        break


    elif tahmin<sayi:
        print("büyült")

    else:
        print("azalt")

    tahmin = int(input("tahmin et"))
    sayac += 1

