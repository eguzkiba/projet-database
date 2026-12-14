#!/usr/bin/python3
import sqlite3 # permet a python de communiquer avec la base de données

print("Content-type: text/html; charset=utf-8\n")

print("""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Ajouter un Club</title>
    <style>
        body {
            font-family: sans-serif;
            text-align: center;
            background-image: url('images/image_bleu_fond_insertion.jpg'); /* Image de fond */
            background-size: cover; /* Couvre toute la page */
            background-attachment: fixed; /* le fond est fixe quand on scroll */
            background-position: center; /* Centré */
            margin: 0; /* Pas de marge */
            padding: 20px;  /* Un peu d'espace */
            min-height: 100vh;
            /* Un léger foncé par-dessus l'image pour que les blocs bleus ressortent mieux */
            background-color: rgba(0, 0, 50, 0.3); /* Un léger foncé par-dessus l'image pour que les blocs bleus ressortent mieux */
        }

        h1 {
            color: white;
            text-shadow: 2px 2px 6px black; /* Ombre noire */
        }

        .box {
            border: 1px solid #ccc;
            padding: 15px;
            margin: 10px auto;
            width: 60%;
            background-color: #00AAFF;   /* blocs bleus */
            border-radius: 8px;
            color: white;
        }

        .box:first-of-type {
            background-color: #00EAFF;   /* bloc bleu clair */
        }

        h3 {
            margin-top: 0;
            color: white;
        }

        input[type=text], select {
            padding: 8px;
            width: 70%;
            max-width: 300px;
            border-radius: 4px;
            border: none;
        }

        input[type=submit] {
            padding: 10px 20px;
            font-size: 16px;
            background-color: #007BFF;
            color: white;
            border: none;
            border-radius: 5px;
            cursor: pointer;
        }

        input[type=submit]:hover {
            background-color: #0056b3;
        }

        a {
            color: #00EEFF;
            text-decoration: none;
        }
    </style>
</head>
<body>
    <h1>Ajouter un nouveau Club</h1>

    <form method='GET' action='insertionEquipe.py'>

        <div class="box" style="background-color: #00EAFF;">
            <h3>Le Club</h3>
            Nom du Club : <input type='text' name='nomEquipe' required placeholder="Ex: Chelsea"/>
        </div>

        <div class="box">
            <h3>Choisir une ligue existante</h3>
            <select name='idLigueExistante'>
                <option value="0"> Choisissez une ligue </option>
""")

try:
    conn = sqlite3.connect('football.db') # On ouvre la connexion à la base
    cur = conn.execute("SELECT idLigue, nomLigue FROM Ligue ORDER BY nomLigue") # On récupère toutes les ligues triées par nom
    for ligue in cur:
        print(f"                <option value='{ligue[0]}'>{ligue[1]}</option>") # On ajoute une option avec l'ID et le nom
except:
    print("                <option>Erreur chargement ligues</option>") # Message d'erreur si il y a un problème

print("""
            </select>
        </div>

        <h2 style="color: #aaa;"> OU </h2>

        <div class="box">
            <h3>Creer une nouvelle ligue</h3>
            <p><em>(Remplissez SEULEMENT si la ligue n'existe pas deja)</em></p>
            Nom de la nouvelle ligue : <input type='text' name='nouvelleLigue' placeholder="Ex: Bundesliga"/><br><br>
            Pays de cette ligue :
            <select name='idPaysPourLigue'>
""")

try:
    cur = conn.execute("SELECT idPays, nomPays FROM Pays ORDER BY nomPays") # On récupère tous les pays triés
    for pays in cur:
        print(f"                <option value='{pays[0]}'>{pays[1]}</option>") # On ajoute chaque pays comme option
    conn.close()
except:
    print("                <option>Erreur chargement pays</option>") # Message d'erreur si il y a un problème

print("""
            </select>
        </div>

        <br>
        <input type='submit' value='Ajouter le Club'/>
    </form>

    <br><hr style="border-color: #aaa;"/>
    <a href='index.py'>Retour au menu</a>
</body>
</html>
""")