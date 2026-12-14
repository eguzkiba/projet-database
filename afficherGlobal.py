# Créé par Irox, le 09/12/2025 en Python 3.7
#!"C:\EduPython\App\python.exe"
import sqlite3 # permet a python de communiquer avec la base de données
import cgi # Permet de récupérer les paramètres envoyés dans l'URL donc tri et recherche

print("Content-type: text/html; charset=utf-8\n")

# Récupération des paramètres
form = cgi.FieldStorage() # On récupère tout ce qui a été envoyé dans l'URL
tri = form.getvalue("tri") # On récupère le paramètre "tri"
recherche = form.getvalue("recherche") # On récupère le texte de recherche

# Gestion du TRI
ordre_sql = "Pays.nomPays, Ligue.nomLigue, Equipe.nomEquipe" # Tri par défaut: pays puis ligue puis club
if tri == "club": # Si l'utilisateur a cliqué "Club" en haut
    ordre_sql = "Equipe.nomEquipe ASC" # On trie uniquement par nom de club
elif tri == "ligue": # Si clic sur "Ligue"
    ordre_sql = "Ligue.nomLigue ASC, Equipe.nomEquipe ASC" # D'abord par ligue puis par club
elif tri == "pays": # Si clic sur "Pays"
    ordre_sql = "Pays.nomPays ASC, Ligue.nomLigue ASC" # D'abord par pays puis par ligue

# Gestion de la RECHERCHE (Filtre)
sql_where = ""
params = ()
valeur_recherche = "" # Pour garder le texte dans la barre après validation

if recherche:
    # On prépare le filtre SQL
    sql_where = "WHERE Equipe.nomEquipe LIKE ?"
    # On ajoute les % pour dire "qui contient ce texte"
    params = (f"%{recherche}%",)
    valeur_recherche = recherche

print(f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Tableau Complet</title>
    <style>
        body {{
            font-family: sans-serif;
            background-image: url('images/image_bleu_fond_tableauglobal.jpg');
            background-size: cover;
            background-attachment: fixed;
            background-position: center;
            margin: 0;
            padding: 20px;
        }}

        h1 {{
            color: white;
            text-shadow: 2px 2px 4px #000;
            text-align: center;
        }}

        table {{
            width: 80%;
            margin: 20px auto;
            border-collapse: collapse;
            background-color: rgba(255, 255, 255, 0.9);
            box-shadow: 0px 0px 20px rgba(0,0,0,0.5);
        }}

        th, td {{ border: 1px solid #ddd; padding: 10px; text-align: center; }}
        th {{ background-color: #007BFF; color: white; }}
        tr:nth-child(even) {{ background-color: rgba(242, 242, 242, 0.7); }}
        tr:hover {{ background-color: #ddd; }}

        a {{ text-decoration: none; color: #007BFF; font-weight: bold; }}

        th a {{ color: white; text-decoration: none; display: block; width: 100%; height: 100%; }}
        th a:hover {{ text-decoration: underline; }}

        .search-container {{ width: 80%; margin: 20px auto; text-align: right; }}
        input[type=text] {{ padding: 6px; width: 200px; border-radius: 4px; border: 1px solid #ccc; }}
        input[type=submit] {{ padding: 6px 12px; background-color: #007BFF; color: white; border: none; cursor: pointer; border-radius: 4px; }}
        input[type=submit]:hover {{ background-color: #0056b3; }}
    </style>
</head>
<body>
    <h1 style='text-align:center'>Tableau Global du Football</h1>

    <div class="search-container">
        <form action="afficherGlobal.py" method="get">
            <input type="text" name="recherche" value="{valeur_recherche}" placeholder="Club...">
            <input type="submit" value="Rechercher">
        </form>
    </div>

    <table>
    <tr>
        <th><a href="afficherGlobal.py?tri=pays">Pays</a></th>
        <th><a href="afficherGlobal.py?tri=ligue">Ligue</a></th>
        <th><a href="afficherGlobal.py?tri=club">Club</a></th>
    </tr>
""")

try:
    conn = sqlite3.connect('football.db') # connexion à la base

    # Construction de la requête avec le filtre (WHERE) et le tri (ORDER BY)
    sql = f"""
    SELECT Pays.nomPays, Ligue.nomLigue, Equipe.nomEquipe
    FROM Equipe
    JOIN Ligue USING(idLigue)
    JOIN Pays USING(idPays)
    {sql_where}
    ORDER BY {ordre_sql}
    """

    # On exécute en passant les paramètres de recherche (sécurité)
    cur = conn.execute(sql, params)

    for row in cur:
        print("<tr>") # Nouvelle ligne de tableau
        print(f"<td><b>{row[0]}</b></td>") # Pays en gras
        print(f"<td>{row[1]}</td>") # Ligue
        print(f"<td>{row[2]}</td>") # Club
        print("</tr>")

    conn.close()
# Si il y a un problème
except Exception as e:
    print(f"<tr><td colspan='3' style='color:red'>Erreur : {e}</td></tr>")

print("""
    </table>
    <br><hr/>
    <p style='text-align:center'><a href='index.py'>Retour au menu</a></p>
</body>
</html>
""")