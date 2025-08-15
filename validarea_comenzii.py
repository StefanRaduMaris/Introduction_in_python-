# Introducerea numarului de produse
while True:
    numar_produse = int(input("Introduceti numarul de produse: "))
    
    if numar_produse > 0 and numar_produse <= 50:
        print(f"Numarul de produse este: {numar_produse}")
        break

    print("Eroare: Număr de produse invalid.")

# Introducerea pretului comenzii
while True:
    pretul_comenzii = pretul_comenzii = float(input("Introduceti pretul comenzii: "))
    
    if pretul_comenzii > 0:
         print(f"Pretul comenzii este: {pretul_comenzii}.")
         break

    print("Eroare: Prețul trebuie să fie mai mare decât 0.")

# Introducerea statusului comenzii
while True:
    status_plata = input("Introduceti statusul platii: ")

    if status_plata == "platit":
        print("Comanda poate fi procesata")
        break
    else status_plata == "neplatit" or status_plata == "in asteptare":
        print("Comanda nu este plătită, nu poate fi procesată")
        continue

    print("Eroare: Status de plată necunoscut")

    
print(f"Număr de produse: {numar_produse}, preț: {pretul_comenzii}, status plată: plătit.")
    


        

    
    
