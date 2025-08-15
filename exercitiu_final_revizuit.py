

def verificare_nume():    #facem o functie pentru verificare nume
    while True:
        numele = input("Introduceti numele si prenumele : ")    #vrem ca numele sa aiba minim numele de familie si prenumele
        lista_nume = numele.split()     # am creat o lista in care o valoare va fii numele si una prenumele
        nume = []                       
        prenume = []
        if  1 < len(lista_nume) <= 3 :  #se poate scrie == 2 dar am facut overthinking si am ales varianta in care pe utilizator 
            nume = lista_nume[0]        #il cheama Marin Costel Matei 
            prenume = lista_nume[1]     # pana la urma din lista mea aleg doar numele si un prenume
            print(nume)
            print(prenume)
            break
        else:
            print("Nume gresit, mai incercati!")
    return nume,prenume                 #functia returneaza nume si prenume
    

def suma_achizitii():    # facem o functie care primeste numarul de achizitii si face suma si verificam daca valoarea e peste 10000
    while True :
        numartotalachizitii = int(input("Numarul total de achizitii este : "))# numarul de achizitii nu poate fii negativ
        lista_achizitii = []                                                    #sau egal cu 0
        while 0 < numartotalachizitii and numartotalachizitii != len(lista_achizitii) :
            x = float(input("introduceti suma :"))          # vom introduce valorile corecte intr-o lista                          
            while x > 0 :
                lista_achizitii.append(x)
                print(lista_achizitii)   
                break
            else :
                break
        else:
            if numartotalachizitii <= 0:
                print("Trebuie alta valoare ")
            else:
                break
            
    suma = sum(lista_achizitii) #calculam suma 
    print(suma)
    achizie_mare = 0
    for numar in lista_achizitii:
        if numar > 10000:
            achizie_mare +=1
    print(f'Numarul de achizitii peste 10000 este :{achizie_mare}')
    return lista_achizitii,suma,achizie_mare    # luam 3 parametrii care ne intereseaza

def statut_client(lista,suma): #verificam statusul clientului dupa necesitati

    tip_client = ''

    if len(lista) > 10 and suma > 100_000 :
        print("Client VIP")
        tip_client='VIP'
        reducere = 0.1
        print("Reducere 10%")
    else:
        print("Client STANDARD")
        tip_client='STANDARD'
        reducere = 0.05
        print("Reducere 5%")
    return tip_client,reducere


nume , prenume = verificare_nume()  #apelam functiile si folosim variabilele necesare
lista, suma , achizitie  = suma_achizitii()
status, reducere= statut_client(lista,suma)
print(f'''Stimate {prenume} ati cheltuit {suma} dintre care {achizitie} au fost peste 10 000.\
           Utilizatorul {prenume} {nume} are statusul {status}''') 

if status == 'STANDARD':
    valoare_achizitie_acum = float(input(f"Stimate {prenume}, introduceţi preţul articolului pe care doriţi să-l cumpăraţi: ")) 
    valoare_achizitie_acum = valoare_achizitie_acum - valoare_achizitie_acum * reducere
    print(f'Preţul articolului cu reducere este: {valoare_achizitie_acum} lei.')
else:
    valoare_achizitie_acum = float(input(f"Stimate {prenume}, introduceţi preţul articolului pe care doriţi să-l cumpăraţi: ")) 
    valoare_achizitie_acum = valoare_achizitie_acum - valoare_achizitie_acum * reducere
    print(f'Preţul articolului cu reducere este: {valoare_achizitie_acum} lei.')