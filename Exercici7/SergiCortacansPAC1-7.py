#Exercici 7
#Crea un programa que calculi la despesa total i la despesa amb descompte en transport d’una persona en un mes.
#Demana pel teclat:
#Nom de la persona
#Nombre de viatges que fa al mes
#Preu d’un bitllet senzill

#Notes:
#1. La despesa total es calcula multiplicant el nombre de viatges pel preu del bitllet senzill.
#2. La despesa amb abonament es calcula aplicant un 25 % de descompte sobre la despesa total.
#3. Els valors monetaris s’han de mostrar amb un sol decimal.

persona = input("Introdueix el teu nom: ")
viatges = int(input("Introdueix quants viatges fas (número): "))
bitllet = float(input("Introdueix quant costa un bitllet senzill (número): "))

despesa_total = viatges * bitllet
print("Despesa total: ", despesa_total, "€")

despesa_abonament = despesa_total * 0.75
print("Despesa abonament:", despesa_abonament, "€")