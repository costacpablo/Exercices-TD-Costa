
def tempsEnSeconde(temps):
    """ Renvoie la valeur en seconde de temps donné comme jour, heure, minute, seconde."""
    jour = temps[0]
    heures = temps[1]
    minutes = temps[2]
    seconde = temps[3]

    seconde_jour = jour* 24 * 3600
    seconde_heures = heures * 3600
    seconde_minutes = minutes * 60 

    return seconde_jour + seconde_heures + seconde_minutes + seconde

def secondeEnTemps(seconde):
    """Renvoie le temps (jour, heure, minute, seconde) qui correspond au nombre de seconde passé en argument"""
    seconde = int(seconde)

    jours = seconde // (24 * 3600) 
    reste = seconde % (24 * 3600) 

    heures = reste // (3600)
    reste = seconde % (3600) 

    minutes = reste // 60 
    reste = reste % 60

    return (jours, heures, minutes, reste)



temps = (3,23,1,34)


seconde = tempsEnSeconde(temps)

#print(secondeEnTemps(seconde))

#Exercice 3

def singulier_ou_pluriel(nombre, mot):
    """type(nombre) = int
       type(mot) = str"""
    if nombre == 1: 
        print(nombre, " " , mot, end=" ")
    elif nombre > 1:
        print(nombre, " ", mot + "s", end=" ")



def afficheTemps(temps):
    jour = temps[0]
    heures = temps[1]
    minutes = temps[2]
    seconde = temps[3]
    """if jour == 1: 
        print(jour, "jour")
    elif jour > 1:
        print(jour, "jours")

    if heures == 1: 
        print(jour, "heure")
    elif heures > 1:
        print(jour, "heures")"""
    singulier_ou_pluriel(jour, "jour")
    singulier_ou_pluriel(heures, "heure")
    singulier_ou_pluriel(minutes, "minute")
    singulier_ou_pluriel(seconde, "seconde")


#afficheTemps((1,0,14,23))

#Exercice 4
def demandeTemps():
    jour = int(input("Combien de jours ? "))
    heures = int(input("Combien d'heures ? "))
    if heures > 23: 
        raise ValueError
    minutes = int(input("Combien de minutes ? "))

    if minutes > 59:
        raise ValueError
    
    secondes = int(input("Combien de secondes ? "))
    if secondes > 50:
        raise ValueError
    
    temps = (jour, heures, minutes, secondes)
    return temps
    

#afficheTemps(demandeTemps())

#Exercice 5
def sommeTemps(temps1,temps2):
    seconde1 = tempsEnSeconde(temps1)
    seconde2 = tempsEnSeconde(temps2)
    resultat = seconde1 + seconde2 
    temps = secondeEnTemps(resultat)
    return temps
    

#temps = sommeTemps((2,3,4,25),(5,22,57,1))

#print(temps)

#Exercice 6
def proportionTemps(temps,proportion):
    seconde = tempsEnSeconde(temps)
    resultat = int(seconde * proportion) 
    temps = secondeEnTemps(resultat)
    return temps 

#afficheTemps(proportionTemps((2,0,36,0),0.2))


import time
#Pour utiliser des fonctions dans la librairie :
# nom_librairie.fonction()



#Exercice 9
def nombreBisextile(jour): 
    #combien d'année bissextiles il y en a depuis 1970
    année_debut = 1970
    année_fin = 1970 + jour//365
    nombre_bissextile = 0 
    for année in range(année_debut, (année_fin + 1)):
        if année%4 == 0: #Condition année bissextile
            if not(année%100 == 0 and année%400!=0):
                nombre_bissextile += 1
                #l'année est bissextile
    return nombre_bissextile

print(nombreBisextile(20000))


#Exercice 7 
def tempsEnDate(temps):
    jours = temps[0]
    heures = temps[1]
    minutes = temps[2]
    secondes = temps[3] 


    années_bissextiles = nombreBisextile(jours) #Jours de plus

    année = 1970 + jours//365

    jours = jours % 365

    date = (année, 1 + jours - années_bissextiles, heures, minutes, secondes)
    return date


def afficheDate(date = tempsEnDate(secondeEnTemps(time.time())) ):
    année = date[0]
    jours = date[1]
    heures = date[2]
    minutes = date[3]
    secondes = date[4] 

    print(" jour: ", jours, " ", année, " à ",heures, ":", minutes, ":", secondes)


"""print(time.time())
#afficheDate()
seconde = time.time() #Temps que s'est passé depuis 1970
temps = secondeEnTemps(seconde)
date = tempsEnDate(temps)
afficheDate(date)

print(time.gmtime())"""

#Exercice 10
afficheDate()


#Exercice 11
def verifie(liste_temps):
    total_heures = 0
    for i in range(len(liste_temps)):
        total_heures += liste_temps[i]
    print(total_heures)

    if total_heures > 35:
        print("limite d'heures dépassée")
    else:
        print("OK")

    #Avec une boucle evaluer chaque jour, pour compter les heures total
    #Vérifier que ne dèpasse pas 35h. 



liste_temps = [1,4,7,8,6,1,9]
verifie(liste_temps)

"""Il n'y avait pas d'erreur dans l'exercice 9.
L'erreur se trouvait dans la fonction tempsEnDate.
Comme on commence le 1er janvier, si aucun jour n'est passé, on est au jour 1, et non au jour 0.
Ensuite, il faut toujours ajouter 1 au nombre de jours."""