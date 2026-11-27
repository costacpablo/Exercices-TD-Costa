#Créer une liste:
L = [3, 5, 10] 
L.append(12)
L.append(17)
print(L) #[3, 5, 10, 12, 17] 
L[2] = -7 
print(L) #[3, 5, -7, 12, 17] 
L1 = L
#Exercice 5:
for i in range(len(L)):
    L[i] = L[i] *2
print(L) #[6, 10, -14, 24, 34]
#Exercice 6:
for i in range(len(L)):
    L[i] = L[i] + i
print(L) # [6, 11, -12, 27, 38]

print(L1) #[6, 11, -12, 27, 38]
# Exercice 8
import random
début = 3
fin = 5
n_al = random.randint(début, fin)
print(n_al)
L = []
for i in range(10):
    n_al = random.randint(10, 99)
    L.append(n_al)
print(max(L))
print(sum(L))
#Exercice 9
L_pair = []
L_impair = []
for i in range(len(L)):
    if L[i]%2 == 0:
        L_pair.append(L[i])
    else:
        L_impair.append(L[i])
print(L_impair)
print(L_pair)

#Exercice 10 
paquet = []
for i in range(52):
    paquet.append(i+1)
#Exercice 11
n_al = random.randint(0, 51)
paquet_1 = paquet[:n_al]
paquet_2 = paquet[n_al:]
print(n_al)
print(paquet_1, paquet_2)
print(paquet_2 + paquet_1)







max(L) #valeur plus grand de la liste
sum(L) #somme des éléments de la liste
#Sélectionner une section de la liste
#L[début: fin(pas inclus)]
L = [6, 11, -12, 27, 38]
print(L[1:4]) # [11, -12, 27]
print(L[:3]) # [6, 11,-12]
print(L[3:]) # [27, 38]
print(L[:]) # [6, 11, -12, 27, 38]