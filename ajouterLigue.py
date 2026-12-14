# Créé par Bailli-Ayrault, le 06/12/2025 en Python 3.7
#!/usr/bin/python3
import sqlite3 # communication avec la base de donnée

print("Content-type: text/html; charset=utf-8\n")

def select_pays(): # fonction qui va créer le menu déroulant
    html = "<select name='idPays'>"
    conn = sqlite3.connect('football.db') # connexion à la base de données
    cur = conn.execute("SELECT idPays, nomPays FROM Pays ORDER BY nomPays") # tous les pays triés par ordre alphabétique
    for p in cur:
        html += f"<option value='{p[0]}'>{p[1]}</option>" # value = l'ID du pays et texte affiché = le nom du pays
    html += "</select>" # ferme le menu déroulant
    conn.close()
    return html

print("""
<html>
<body>
<h1>Ajouter une ligue</h1> <!-- Grand titre -->

<form method='get' action='insertionLigue.py'> <!-- envoie les données à insertionLigue.py -->
Nom de la ligue :
<input type='text' name='nomLigue'><br><br> <!-- où l'utilisateur tape le nom de la ligue -->

Pays :
""")

print(select_pays()) # la fonction pour afficher le menu déroulant rempli avec les pays de la base de donnée

print("""
<br><br>
<input type='submit' value='Ajouter'>
</form>

<a href='index.py'>Retour menu</a>
</body>
</html>
""")

