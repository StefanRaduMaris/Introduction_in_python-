

prag=140000

pret_apartament=int(input("pretul apartamentului este : "))

rezultat = pret_apartament * 1.05 if pret_apartament<prag else pret_apartament * 1.2


print(f"Pretul este apartamentului cu tva este : {rezultat}")