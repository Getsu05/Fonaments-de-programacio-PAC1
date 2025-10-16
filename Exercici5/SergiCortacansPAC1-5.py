#Exercici 5
#El codi que es presenta a continuació no funciona. Corregeix els errors i explica, amb les teves pròpies paraules, per què passen.
#dades = "Alan Mathison Turing"
#nom, cognom = dades.split()
#print(nom)
#print(cognom)

dades = "Alan Mathison Turing"
nom, cognom, cognom2 = dades.split()
print(nom)
print(cognom)
print(cognom2)
#El problema d'aquest error es es que al fer dades.split() aconseguim una llista amb 3 elements, però nosaltres l'hi estem donant 2 
# variables, per tant el que podem fer es o bé fer que nomes tingui 1 nom i 1 cognom o crear una nova variable que sigui el segon cognom.