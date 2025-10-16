#Exercici Opcional
#Crea un programa que simuli l’inventari d’un supermercat.
#1. El programa ha de guardar 5 productes en un diccionari, on la clau sigui el nom del producte i el valor la quantitat disponible 
# en estoc.
#2. Mostrar en pantalla l’inventari inicial.
#3. Demanar a l’usuari un producte i la quantitat que desitja comprar.
#4. Verificar si hi ha suficient estoc i, en cas afirmatiu, descomptar la quantitat de l’inventari.
#5. Mostrar l’inventari actualitzat.

inventari = {
    "Poma": 5,
    "Plàtan": 9,
    "Pera": 8,
    "Cirera": 7,
    "Patata": 9
}

print("Inventari actual: ")
print(inventari)

producte_compra = input("Que desitja comprar: ")
quantitat_compra = int(input("Quant vols comprar: "))

if producte_compra in inventari:
    if quantitat_compra <= inventari[producte_compra]:
        inventari[producte_compra] -= quantitat_compra
        print("Compra realitzada")
    else:
        print("No hi ha prou estoc de", producte_compra)
else:
    print("El producte", producte_compra , "no existeix a l'inventari.")

print("Inventari actualitzat:")
for producte, quantitat in inventari.items():
    print(producte, ":", quantitat)
