import random
# from faker import Faker
# import re
"""
fake = Faker()

#regarde si ils existe déjà
telephones_utilises = set()
inscriptions_utilisees = set()
noms_utilises = set()


class Individue:
    def __init__(self, nom, age, niveau, numeros_Tel, id_etudiant):
        self.nom = nom
        self.age = age
        self.niveau = niveau
        self.numeros_Tel = numeros_Tel
        self.id_etudiant = id_etudiant

# nom unique
def nom_unique():
    while True:
        nom = fake.name()

        

        if nom not in noms_utilises:
            noms_utilises.add(nom)
            return nom


def creation_de_numero_telephone():
    while True:
        n1 = f'0{random.randint(32, 34)}'
        n2 = str(random.randint(0, 99)).zfill(2)
        n3 = str(random.randint(0, 999)).zfill(3)
        n4 = str(random.randint(0, 99)).zfill(2)

        numero = f"{n1}.{n2}.{n3}.{n4}"

        if numero not in telephones_utilises:
            telephones_utilises.add(numero)
            return numero


def faux_numeros_dInscription():
    while True:
        n = str(random.randint(0, 99999)).zfill(5)
        numero = f"UA{n}{random.choice(['FS', 'FL'])}2024"

        if numero not in inscriptions_utilisees:
            inscriptions_utilisees.add(numero)
            return numero
"""

# création des personnes
def creation_individu():
    personnes = []
    nombre_individue = 10

    print("Entrer le nombre d'individus à créer:")
    nombre_individue = int(input())

    
    for i in range(0, nombre_individue):
        personnes.append(i+1)  
    return personnes
    
    """
        numero_insc = faux_numeros_dInscription()
        personne = Individue(
            nom=nom_unique(),
            age=random.randint(18, 25),
            niveau=random.choice(['L1', 'L2', 'L3', 'M1', 'M2']),
            numeros_Tel=creation_de_numero_telephone(),
            id_etudiant=numero_insc
        )
    """              
