# Créé par Bailli-Ayrault, le 06/12/2025 en Python 3.7
#!/usr/bin/python3
import cgi # permet de récupérer les informations envoyées par la page précédente (ici ajouterLigue)
import sqlite3 # permet a python de communiquer avec la base de données

form = cgi.FieldStorage() # objet qui contient les réponses de l’utilisateur

nom = form.getvalue("nomLigue") #on récupère la ligue
idPays = form.getvalue("idPays")

conn = sqlite3.connect("football.db") # connection avec la base de donnée

cur = conn.execute("SELECT MAX(idLigue) FROM Ligue") # pour savoir le plus grand idLigue de la table Ligue
max_id = cur.fetchone()[0] or 0 # On récupère la réponse
new_id = max_id + 1 # on ajoute 1 a l'id max

conn.execute("INSERT INTO Ligue(idLigue, nomLigue, idPays) VALUES (?, ?, ?)", # On ajoute une nouvelle ligne dans la table Ligue
             (new_id, nom, idPays))

conn.commit() #enregistre la ligue dans la base de donnée
conn.close() # ferme la connexion à la base de données

import afficherLigues

