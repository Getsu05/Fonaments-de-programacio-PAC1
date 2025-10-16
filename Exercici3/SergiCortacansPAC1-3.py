#Exercici 3
#Crea una funció ocultar_vocals(text) que rebi una cadena i en retorni una altra on totes les vocals (a, e, i, o , u) es substitueixin 
# per un guió baix _ .
#Important:
#Les vocals amb accent o amb dièresi (à, á, è, é, í, ï, ò, ó, ú, ü) també s’han de considerar vocals i substituir-se per _ .
#La funció ha de mantenir la resta de caràcters (consonants, números, signes de puntuació, espais, etc.) sense canvis.

def ocultar_vocals(text):
    vocals = "aeiouàáèéíïòóúüAEIOUÀÁÈÉÍÏÒÓÚÜ"
    resultat = ""
    for caracter in text:
        if caracter in vocals:
            resultat += "_"
        else:
            resultat += caracter
    return resultat

print(ocultar_vocals("Python és un llenguatge de programació"))