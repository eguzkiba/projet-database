# Créé par Bailli-Ayrault, le 06/12/2025 en Python 3.7
#!/usr/bin/python3
import cgi
import sqlite3 #communication avec la base de donnée

form = cgi.FieldStorage()

nom = form.getvalue("nomPays") #on récupère le pays

conn = sqlite3.connect("football.db") #connection avec la base de donnée

cur = conn.execute("SELECT MAX(idPays) FROM Pays") #stoke le résulat de la requête SQL
max_id = cur.fetchone()[0] or 0
new_id = max_id + 1

# On ajoute une nouvelle ligne dans la table Pays
conn.execute("INSERT INTO Pays(idPays, nomPays) VALUES (?, ?)", (new_id, nom))
conn.commit()
conn.close()

import afficherPays