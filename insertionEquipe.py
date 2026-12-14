#!/usr/bin/python
import sqlite3 # permet a python de communiquer avec la base de données
import cgi # permet de récupérer les informations envoyées par la page précédente (ici ajouterEquipe.py)

print("Content-type: text/html; charset=utf-8\n") # on dit au navigateur qu'on va envoyer du HTML

form = cgi.FieldStorage() # objet qui contient les réponses de l’utilisateur

nom_equipe = form.getvalue("nomEquipe") # on récupère le nom du club
id_ligue_existante = form.getvalue("idLigueExistante") # on récupère l'ID de la ligue
nom_nouvelle_ligue = form.getvalue("nouvelleLigue") # on récupère le nom si l'utilisateur veut créer une nouvelle ligue
id_pays_pour_ligue = form.getvalue("idPaysPourLigue") # on récupère l'ID du pays

# On va déterminer quelle ligue utiliser
id_ligue_finale = None

try:
    conn = sqlite3.connect('football.db') # on se connecte a la base de donnée

    # Cas 1 : Création d'une nouvelle ligue
    if nom_nouvelle_ligue and nom_nouvelle_ligue != "" and id_pays_pour_ligue: # nouvelle ligue et un pays
        cur = conn.execute("SELECT MAX(idLigue) FROM Ligue") # on cherche le plus grand idLigue qui existe
        max_id = cur.fetchone()[0] # on récupère la valeur
        nouvel_id_ligue = (max_id or 0) + 1 # on rajoute 1 au max

        # on ajoute la nouvelle ligue dans la table
        conn.execute("INSERT INTO Ligue (idLigue, nomLigue, idPays) VALUES (?, ?, ?)",
                     (nouvel_id_ligue, nom_nouvelle_ligue, id_pays_pour_ligue))
        conn.commit() # on enregistre la nouvelle ligue dans la base

        id_ligue_finale = nouvel_id_ligue

    # Cas 2 : Utilisation d'une ligue existante
    elif id_ligue_existante and id_ligue_existante != "0": # l'utilisateur choisi une ligue déjà existante
        id_ligue_finale = int(id_ligue_existante)

    # Si on a un club et une ligue valide on l'ajoute
    if nom_equipe and id_ligue_finale is not None:
        cur = conn.execute("SELECT MAX(idEquipe) FROM Equipe") # on cherche le plus grand idEquipe qui existe
        max_id = cur.fetchone()[0] # on récupère la valeur
        nouvel_id_equipe = (max_id or 0) + 1 # on rajoute 1 au max

        conn.execute("INSERT INTO Equipe (idEquipe, nomEquipe, idLigue) VALUES (?, ?, ?)", # on ajoute le club dans la table Equipe
                     (nouvel_id_equipe, nom_equipe, id_ligue_finale))
        conn.commit() # on enregistre le club dans la base

    conn.close()

# si il y a une erreur ca l'affiche dans le server
except Exception as e:
    print(f"<h2 style='color:red;'>Erreur : {e}</h2>")
    print("<a href='ajouterEquipe.py'>Retour</a></body></html>")
    exit()

# Redirection vers le tableau complet
print("Location: afficherGlobal.py\n") # redirige l'utilisateur vers le tableau générale