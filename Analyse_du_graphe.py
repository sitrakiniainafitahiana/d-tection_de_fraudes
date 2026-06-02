from création_relation import NouvelleRelation
import random
from collections import deque

depart = random.choice(list(NouvelleRelation.keys()))

def parcours_BFS(NouvelleRelation, depart):
    """
    encours <- file vide
    dejavu <- ensemble vide
    total_sommet <- 0
    ordre_parcours <-liste vide

    Ajouter Depart dans dejavu
    Enfiler Depart dans encours

    tant que encours n'est pas vide:

        S <- Défiler(encours)
        traiter S
        Ajouter S dans ordre_parcours
        archive_sommet += 1
        pour chaque V dans NouvelleRelation[S]:
        si V n'est pas dans dejavu alors
            Ajouter V dans dejavu
            Enfiler V dans encours
        FinSi
        FinPour
    """

    encours=deque([depart])
    dejavu={depart}
    ordre_de_parcours=[]
    total_sommet = 0

    while encours:
        S = encours.popleft()
        ordre_de_parcours.append(S)
        for V in NouvelleRelation[S]:
            if V not in dejavu:
                dejavu.add(V)
                encours.append(V)

    total_sommet = len(dejavu)
    return ordre_de_parcours, total_sommet, dejavu


def degre_max(OD, NouvelleRelation):
    """
    max_degre <- 0
    sommet_max_degre <- vide

    pour S dans OD faire  
        degre <- longueur du NouvelleRelation[S]
        si degre > degre_max alors
            max_degre <- degre
            sommet_max_degre <- S
        FinSi
    FinPour
    """
    max_degre = 0
    Sommet_max_degre = None
    for S in OD:
        degre = len(NouvelleRelation[S])
        if degre > max_degre:
            max_degre = degre
            Sommet_max_degre = S
    return Sommet_max_degre


#total sommet (TS)
#sommmet (S)
#ordre de parcours (ODP)
#liste de sommet dans le graphe (LS)
#sommet de degré maximum (SM)

def est_clique(groupe, NouvelleRelation):
    """
    pour chaque a dans groupe faire
        pour chaque b dans groupe faire
            si a != b alors
                si b n'est pas dans NouvelleRelation[a] alors
                    retourner Faux
                FinSi
            FinSi
        FinPour
    FinPour
    retourner Vrai
    """
    arr = list(groupe)
    for a in range(len(arr)):
        for b in range(a + 1, len(arr)):
            if arr[b] not in NouvelleRelation[arr[a]]:
                return False
    return True


def Analyse_du_graphe(clique_suspect, voisin, exclu, NouvelleRelation, cliques):
    """
    clique_suspect <- ensemble courant (clique en construction)
    voisin <- ensemble des candidats (voisins communs pouvant étendre R)
    exclu <- ensemble des exclus (sommets déjà traités)

    Si voisin est vide ET exclu est vide alors
        clique_suspect est une clique maximale — l'ajouter aux résultats
        retourner
    FinSi

    choisir un pivot U dans voisin ∪ exclu (celui de degré max pour optimiser)

    pour chaque V dans voisin - NouvelleRelation[U] faire
        Anayse_du_graphe(clique_suspect ∪ {V}, voisin ∩ NouvelleRelation[V], exclu ∩ NouvelleRelation[V])
        voisin <- voisin \\ {V}
        exclu <- exclu ∪ {V}
    FinPour
    """
    if not voisin and not exclu:
        if len(clique_suspect) >= 3:
            cliques.append(sorted(clique_suspect))
        return

    pivot = max(voisin | exclu, key=lambda u: len(set(NouvelleRelation[u]) & voisin))

    for V in list(voisin - set(NouvelleRelation[pivot])):
        voisins_V = set(NouvelleRelation[V])
        Analyse_du_graphe(
            clique_suspect | {V},
            voisin & voisins_V,
            exclu & voisins_V,
            NouvelleRelation,
            cliques
        )
        voisin.remove(V)
        exclu.add(V)


def trouver_toutes_cliques(NouvelleRelation):
    """
    cliques <- liste vide
    sommets <- ensemble de tous les sommets du graphe

    pour chaque S dans sommets faire
        Analyse_du_graphe({S}, voisins(S) ∩ sommets_restants, sommets_traités ∩ voisins(S))
    FinPour

    retourner cliques
    """
    cliques = []
    sommets = list(NouvelleRelation.keys())

    Analyse_du_graphe(
        set(),
        set(sommets),
        set(),
        NouvelleRelation,
        cliques
    )

    return cliques


OD, TS, LS = parcours_BFS(NouvelleRelation, depart)
SM = degre_max(OD, NouvelleRelation)

nb_sommets = TS
nb_aretes = sum(len(v) for v in NouvelleRelation.values()) // 2

cliques = trouver_toutes_cliques(NouvelleRelation)

for i, c in enumerate(sorted(cliques, key=lambda x: -len(x))):
    print(f"clique {i+1}: {c}")