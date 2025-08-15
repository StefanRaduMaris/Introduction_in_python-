

tva1=0.05
tva2=0.2

pret_apartament=int(input("pretul apartamentului este : "))

if pret_apartament<140000:
    print("Folosim TVA1")
    rezultat=pret_apartament*tva1+pret_apartament
    
else :
    print("Folosim TVA2")
    rezultat=pret_apartament*tva2+pret_apartament

print(f"Pretul apartamentului cu tva este : {rezultat}")

