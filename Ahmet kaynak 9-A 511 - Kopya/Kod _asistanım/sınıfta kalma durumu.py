ortalama=int(input("ortalamanızı giriniz"))
devam=int(input("Devamsızlık sayısını giriniz"))

if ortalama>=50:
    if devam<10:
        print("Proglamlama Temelleri Dersinden geçtiniz")
    else:
        print("Devamsızlıktan kaldınız")    
else:
    print("Ortalamadan kaldınız")