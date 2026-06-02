from création_de_donnee import creation_individu
import random
import numpy as np
# import matplotlib.pyplot as plt
# import networkx as nx
from neo4j import GraphDatabase


URI = "bolt://localhost:7687"
USER = "neo4j"
PASSWORD = "2546elyse?+46"

driver = GraphDatabase.driver(URI, auth=(USER, PASSWORD))

ids = creation_individu()


#prendre tout les ids
"""def piquer_tout_les_id():
    
        variable: ids <- liste vide
        pour chaque p dans personne:
            ajouter p.id_etudiant à ids
        retourner ids

    
    ids = []
    for p in personne:
        ids.append(p.id_etudiant)
    return ids
"""

def création_des_relations(ids):
    """
    Relation <- dictionnaire vide

    pour chaque S dans Personne:
        Relation[S] <- liste vide
        pour chaque V dans Personne:
            P <- nombre aleatoire entre 0 à 1
            Si P < P_max alors
                Ajouter V dans Relation[S]
            FinSi
        FinPour
    FinPour

    pour chaque P dans Personne faire
        trouvé ← faux
        pour chaque S dans Relation faire
            si P est dans Relation[S] alors
            trouvé ← vrai
        FinSi
        FinPour
        si trouvé = faux alors
            S ← sommet aléatoire dans Personne
            Ajouter P dans Relation[S]
        FinSi
    FinPour

    retourne Relation

    """
    Relation = {}
    for S in ids:
        Relation[S] = []
        for V in ids:
            P = np.random.rand()
            if P < 0.05 :
                Relation[S].append(V)
    
    for id in ids:
        trouve = False
        for S in Relation:
            if id in Relation[S]:
                trouve = True
        
        if trouve == False:
            S = random.choice(ids)
            Relation[S].append(id)

    return Relation

def mise_a_jour(relation):
    """
    NouvelleRelation <- dictionnaire vide
      
    sommets <- ensemble contenant les clés de Relation

    Pour chaque S dans Relation faire
        Pour chaque V dans Relation[S] faire
            Ajouter V dans sommets
        FinPour
    FinPour

    Pour chaque S dans sommets faire
        NouvelleRelation[S] <- liste vide
    FinPour

    Pour chaque S dans Relation faire
        Pour chaque V dans Relation[S] faire
            Si S != V alors

                Si V n'est pas dans NouvelleRelation[S] alors
                    Ajouter V dans NouvelleRelation[S]
                FinSi
                Si S n'est pas dans NouvelleRelation[V] alors
                    Ajouter S dans NouvelleRelation[V]
                FinSi
            FinSi
        FinPour
    FinPour

    retourne NouvelleRelation
    """
    NouvelleRelation = {}

    sommets = set(relation.keys())
    for S in relation:
        for V in relation[S]:
            sommets.add(V)

    for S in sommets:
        NouvelleRelation[S] = []

    for S in relation:
        for V in relation[S]:
            if S != V:

                if V not in NouvelleRelation[S]:
                    NouvelleRelation[S].append(V)

                if S not in NouvelleRelation[V]:
                    NouvelleRelation[V].append(S)

    return NouvelleRelation

relation=création_des_relations(ids)
NouvelleRelation = mise_a_jour(relation)


# G1 = nx.DiGraph()
# G2 = nx.DiGraph()

# for S in relation:
#     for V in relation[S]:
#         G1.add_edge(S, V)

# for S in NouvelleRelation:
#     for V in NouvelleRelation[S]:
#         G2.add_edge(S, V)

# pos = nx.spring_layout(G1, k=2, seed=1)

# plt.figure(figsize=(12, 6))

# plt.subplot(121)
# nx.draw(G1, pos, with_labels=True, node_color="lightblue")
# plt.title("G")

# plt.subplot(122)
# nx.draw(G2, pos, with_labels=True, node_color="lightgreen")
# plt.title("G'")

# plt.show()

def inserer_neo4j(driver, NouvelleRelation):

    def suppression(tx):
        tx.run("MATCH (n) DETACH DELETE n")

    def query(tx, S, V):
        tx.run("""
        MERGE (a:Person {name: $S})
        MERGE (b:Person {name: $V})
        MERGE (a)-[:CONNECTED]->(b)
        """, S=S, V=V)

    with driver.session() as session:

        session.execute_write(suppression)

        for S in NouvelleRelation:
            for V in NouvelleRelation[S]:
                session.execute_write(query, S, V)
    
inserer_neo4j(driver, NouvelleRelation)