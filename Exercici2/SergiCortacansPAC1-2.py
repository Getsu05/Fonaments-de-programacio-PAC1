from numpy import double
#Exercici 2
# Defineix la funció double(x) que rebi un número enter i retorni el doble del seu valor.
# Després, crea la funció sumaDobles(a, b) que:
# calculi el doble de a i b usant la funció anterior.
# retorni la suma d’ambdós.
# Prova la funció amb els nombres: 3 i 7.

a = 3
b = 7

def double(x):
    return x * 2
def sumaDobles(a, b):
    return double(a) + double(b)

print(sumaDobles(a,b))