n = 3

def syracuse(n):
    while n != 1:
        if n % 2 == 0 :
            n = n//2

        else:
            n = n * 3 + 1
        print(n)

    print(n == 1)


def testeConjecture(n_max):
    for i in range(n_max):
        syracuse(i+1)

    print("Pas de Fields Medal !")


def tempsVol(n):
    c = 0 
    while n != 1:
        if n % 2 == 0 :
            n = n//2

        else:
            n = n * 3 + 1

        c += 1

    return c

print(tempsVol(3))

def tempsVolListe(n_max):
    L = []
    for i in range(n_max):
        L.append(tempsVol(i+1))

    return L

tV = tempsVolListe(10000)

max_tV = max(tV)
max_n = tV.index(max_tV) +1

print(max_tV, max_n )


def trouve_altitude_maximale(n):
    altitude_maximale = 0 

    while n != 1:
        if n > altitude_maximale:
            altitude_maximale = n

        if n % 2 == 0 :
            n = n//2

        else:
            n = n * 3 + 1
    return altitude_maximale

def altitudeListe(n_max):
    L = []
    for i in range(n_max):
        L.append(trouve_altitude_maximale(i+1))

    return L

print(trouve_altitude_maximale(3))
    

tV = altitudeListe(10000)

max_tV = max(tV)
max_n = tV.index(max_tV) +1
print(max_tV, max_n )

#Ecrire code de altutude maximale de n 



