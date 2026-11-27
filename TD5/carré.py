carre_mag = [[4, 14, 15, 1], 
             [9, 7, 6, 12],
             [5, 11, 10, 8],
             [16, 2, 3, 13]]

carre_pas_mag = [[4, 14, 15, 1], 
             [9, 7, 6, 12],
             [5, 11, 10, 8],
             [16, 2, 7, 13]]

#print(carre_mag)

#print(len(carre_mag))

def afficheCarre(carre):
    for i in range(len(carre)):
        print(carre[i])



def  testLignesEgales(carre):
    constante = sum(carre[0])
    for i in range(1, len(carre)):
        somme_ligne = sum(carre[i])
        if somme_ligne != constante:
            somme_ligne = -1
            break

    return somme_ligne

def testeColonnesEgales(carre):
    somme_colonne_1 = 0
    for i in range(len(carre)):
        somme_colonne_1 += carre[i][0]

    for j in range(1, len(carre)):
        somme_colonne = 0
        for i in range(len(carre)):
            element_colonne = carre[i][j]
            somme_colonne += element_colonne

        if somme_colonne != somme_colonne_1:
            somme_colonne = -1
            break

    return somme_colonne


def TesteDiagonalesEgales(carre):
    diagonal_1 = 0 
    for i in range(len(carre)):
        element = carre[i][i]
        diagonal_1 += element

    diagonal_2 = 0 
    for i in range(len(carre)):
        element = carre[i][len(carre) -1 -i]
        diagonal_2 += element

    if diagonal_1 == diagonal_2:
        return diagonal_1

    else:
        return -1
    


#for i in range(len)
#afficheCarre(carre_mag)
#print(testLignesEgales(carre_mag))

#print(testeColonnesEgales(carre_pas_mag))

#print(TesteDiagonalesEgales(carre_pas_mag))

def estCarreMagique(carre):
    v_colonne = testeColonnesEgales(carre)
    v_ligne = testLignesEgales(carre)
    v_diagonal = TesteDiagonalesEgales(carre)
    if v_colonne == v_ligne and v_ligne == v_diagonal:
        return True
    else:
        return False

#print(estCarreMagique(carre_pas_mag))

#print(1 not in [1,2 ,3, 3,4,5])

def estNormal(carre):
    liste_nombres = []
    for i in range(len(carre)):
        for j in range(len(carre)):
            liste_nombres.append(carre[i][j])

    for nombre in range(len(carre)**2):
        if nombre+1 not in liste_nombres:
            print(nombre + 1 )
            return False
    return True


print(estNormal(carre_mag))