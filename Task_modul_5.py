

def numar_vocale(nume):                     # functia care verifica numarul de vocale
    vocalele = 'aeiouAEIOU'                 # lista cu vocalele
    numar= 0                                # contorul vocalelor
    for litera in nume:                     # folosim for pentru a trece prin toate literele din nume
        if litera in vocalele:              # folosim if pentru a verifica daca litera se afla in lista de vocale si daca da crestem contorul    
            numar = 1 + numar
    return numar                            #returnam numarul de vocale
        
while True :                                #folosim bucla while pentru a putea introduce nume pana cand gasim un nume fara vocale
    nume_folosit= input("Introduceti numele : ")        # introducem de la tastatura numele persoanelor
    if not numar_vocale(nume_folosit) == 0:             #folosim if pentru a determina cand vom opri programul folosind break
        print(f'Numele {nume_folosit} are {numar_vocale(nume_folosit)} vocale')
        continue
    else :
        print("Numele nu contine vocale")
        break
