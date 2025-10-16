#Exercici 1
#Considerant les tres variables següents a = 5, b = 12, c = 5 , escriu les següents operacions lògiques i mostra el resultat per pantalla:
#1. a és igual a c i b més gran que a?
#2. a és diferent de b o b és més petit que c?
#3. a més c és més gran o igual que b?

a = 5
b = 12
c = 5

print("1. a és igual a c i b més gran que a?")
print(a == c and b > a)
print("2. a és diferent de b o b és més petit que c?")
print(a != b or b < c)
print("3. a més c és més gran o igual que b?")
print((a + c)>= b)