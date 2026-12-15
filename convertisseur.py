#Fonction dictionnaire valeur str vers int
def valeur(texte):
	valeurs ={"0":1,"1":1,"2":2,"3":3,"4":4,"5":5,"6":6,"7":7,"8":8,"9":9,"A":10,"B":11,"C":12,"D":13,"E":14,"F":15}
	return valeurs[texte]

#print (valeur("A")) #Doit repondre 10


#Fonction pour inverser la lecture d'un texte
def inverser(texte) :
	total = ""
	for bit in texte :
		total = bit + total
	return total

#print(inverser("AB")) #Doit repondre BA


#Fonction qui permert de calculer le poids en fonction de la cle 
def vers_decimal(texte,cle):
	total = 0
	texte = inverser(texte)
	poids = 1
	for bit in texte :
		total = total + valeur(bit) * poids
		poids = poids*cle
	return total

print(vers_decimal("1011",2)) #Doit repondre 11
print(vers_decimal("FF",16)) #Doit repondre 255
print(vers_decimal("777",8)) #Doit repondre 511
print (vers_decimal("17",8)) #15
