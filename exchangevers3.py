euro=4.97
usd=4.63
pounds=5.99

x=float(input('Introduceti suma = '))

y=input("Alegeti moneda : ")
if y =='euro':
    conversie_euro=x/euro
    print("Aveti suma de ",round(conversie_euro,3),"euro")

elif y=='usd':
        conversie_usd=x/usd
        print("Aveti suma de ",round(conversie_usd,3),"usd")     
elif y=='pi':
    conversie_pi=x/pounds
    print("Aveti suma de ",round(conversie_pi,3),'pounds')
else:
    print("Suma introdusa a fost ", x,'lei')
    
