#Exercici 4
# Donada la llista de fruites:

#fruites = ["poma", "plàtan", "cirera", "pera", "plàtan", "raïm", "kiwi"]

#Proporciona expressions que retornin:
#1. El nombre de vegades que apareix "plàtan".
#2. L’índex de la primera aparició de "cirera".
#3. Una nova llista amb les tres darreres fruites.
#4. La llista ordenada alfabèticament sense modificar l’original.

fruites = ["poma", "plàtan", "cirera", "pera", "plàtan", "raïm", "kiwi"]
print("1. El nombre de vegades que apareix 'plàtan'.")
print(fruites.count('plàtan'))

print("2. L’índex de la primera aparició de 'cirera'.")
print(fruites.index('cirera'))

print("3. Una nova llista amb les tres darreres fruites.")
print(fruites[-3:])

print("4. La llista ordenada alfabèticament sense modificar l’original.")
print(sorted(fruites))