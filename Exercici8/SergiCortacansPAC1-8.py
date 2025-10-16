#Exercici 8
#Volem portar un registre de les pel·lícules que hem vist i la valoració que els donem, utilitzant un diccionari on:
#La clau serà el títol de la pel·lícula (substituint els espais per _ ).
#El valor serà la valoració numèrica del 0 al 10, amb un decimal.
#1. Quina variable faries servir com a clau i quina com a valor si volem accedir a la informació mitjançant el títol de la pel·lícula? 
# Crea un diccionari amb 5 pel·lícules i mostra’l per pantalla.
#2. Mostra només les claus (els títols de les pel·lícules) del diccionari.
#3. Ordena les pel·lícules segons la seva valoració de més a menys i mostra-les juntament amb la nota.

pelicules = {
    "Weapons": 8.5,
    "Tron:_Ares": 9.0,
    "Una_batalla_tras_otra": 8.2,
    "Downton_Abbey:_El_gran_final": 7.3,
    "Bala_perdida": 9.5
}

print("Diccionari de pel·lícules:")
print(pelicules)

print("Títols de les pel·lícules:")
for titol in pelicules.keys():
    print(titol)

print("Pel·lícules ordenades per la valoració:")
pelicules_ordenades = sorted(pelicules.items(), key=lambda item: item[1], reverse=True)
for titol, valoracio in pelicules_ordenades:
    print(titol, ":", valoracio)