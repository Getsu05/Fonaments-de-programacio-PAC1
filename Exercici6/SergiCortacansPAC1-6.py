#Exercici 6
#Fes un programa que compleixi les condicions següents, i sempre que sigui possible utilitzant operadors d’assignació:
#1. Desa en una variable base el valor 50.
#2. Llegeix per pantalla un altre número multiplicador, especifica que sigui entre 2 i 5.
#3. Multiplica la base per multiplicador i desa el resultat a la mateixa variable base.
#4. Concatena la frase "El resultat de l’operació és " amb un espai i el valor de base, i mostra tot el missatge per pantalla.

num = 50

while True:
    multiplicador = int(input("Introdueix un número entre 2 i 5: "))
    if 2 <= multiplicador <= 5:
        break 
    else:
        print("El número ha d'estar entre 2 i 5.")

num *= multiplicador

print("El resultat de l’operació és",num)