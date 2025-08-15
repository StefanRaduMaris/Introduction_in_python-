

comanda_valida = False #valoare booleana pt verificare daca comanda e valida


while comanda_valida ==False:

    for numar in range(10000):
        numar_produse = float(input("Introduceti numarul de produse "))             #introducem numarul de produse
        if numar_produse < 0 or numar_produse > 50 :                                #verificam daca numarul de produse este in intervalul corect 
            print(f"Eroare: Număr de produse invalid")
            continue
        else:                                                                       #verificam pana sa introducem o valoare corecta
            print(f'Numar produse = {numar_produse}')
            break

    for numar in range (10000):
        pret_comanda  = float(input("Introduceti pretul produselor "))              #introducem pretul comenzii
        if pret_comanda < 0 :                                                       #verificam daca pretul produselor este corect 
            print(f"Eroare: Prețul trebuie să fie mai mare decât 0.")  
            continue  
        else:                                                                       #verificam pana introducem un pret corect
            print(f"Pretul este {pret_comanda}")
            break

    for numar in range(100000):
        status_plata = input("Introduceti statusul platii (platit/neplatit/in asteptare)") #spunem daca am platit
        if status_plata == 'platit':                                                #verificam daca am platit
            print("comanda poate fi procesata")
            break
        elif status_plata == "neplatit" or status_plata == "in asteptare":          #Daca comanda este platita intrerupem bucla
            print("Comanda nu poate fi procesata")
            continue

    comanda_valida=True                                                             #daca toate valorile de mai sus au fost indeplinite validam comanda 
    
print(f'Numar produse {numar_produse} pret {pret_comanda} status comanda {status_plata}')       #printam comanda 