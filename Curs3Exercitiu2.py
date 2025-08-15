euro=4.97
usd=4.63

x=float(input('Introduceti suma = '))

y=input("Alegeti moneda : ")
if y =='euro':
    conversie_euro=x/euro
    print("Aveti suma de ",round(conversie_euro,3),"euro")

else:
    if y=='usd':
        conversie_usd=x/usd
        print("Aveti suma de ",round(conversie_usd,3),"usd")     
    else:
        print("Suma introdusa a fost ",x,'lei')




