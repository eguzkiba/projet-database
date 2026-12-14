#!python
import cgi

print("Content-type: text/html; charset=utf-8\n")
print("""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Gestion Football</title>
    <style>
        body {
            font-family: sans-serif;
            text-align: center;
            margin: 0;
            padding-top: 50px;
            /* Configuration du fond */
            background-image: url('images/fond.jpg.jpg'); /* Image de fond */
            background-size: cover; /* Couvre toute la page */
            background-attachment: fixed; /* le fond est fixe quand on scroll */
            background-position: center; /* Centré */
        }

        h1 {
            color: white;
            text-shadow: 2px 2px 8px #000000; /* Ombre portée pour que le titre ressorte */
            margin-bottom: 50px;
        }

        .btn-main {
            text-decoration: none;
            color: white;
            background-color: #007BFF;
            padding: 15px 25px;
            border-radius: 5px;
            font-size: 18px;
            display: inline-block;
            margin: 10px;
            box-shadow: 2px 2px 10px rgba(0,0,0,0.5); /* Ombre */
            width: 250px; /* Même largeur pour les deux boutons */
        }

        .btn-main:hover {
            background-color: #0056b3; /* Plus foncé quand on passe dessus */
            transform: scale(1.05); /* Petit effet de zoom quand on passe dessus */
            transition: 0.2s; /* Animation fluide */
        }
    </style>
</head>
<body>
    <br>
    <br>
    <h1>Gestion de Base de Donnees Football</h1>
    <br>
    <br>
    <br>
    <a class='btn-main' href='ajouterEquipe.py'>1. Ajouter un Club</a>
    <br>
    <br>
    <a class='btn-main' href='afficherGlobal.py'>2. Voir le Tableau Complet</a>

</body>
</html>
""")