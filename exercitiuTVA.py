

tva_produs=0.2
tva_aliment=0.09

pret_produs=float(input('Pretul produsului este ' ))

y=input("Produsul este alimentar sau nu ")

if y=='Nu':
    pret_total_produs=pret_produs*tva_produs+pret_produs
    print('Pretul total este ',pret_total_produs,'lei')
elif y=='Da':
    pret_total_aliment=pret_produs*tva_aliment+pret_produs
    print('Pretul total este ',pret_total_aliment,'lei')
else:
    print('Nu cunoastem produsul')
