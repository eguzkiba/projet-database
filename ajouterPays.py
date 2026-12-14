# Créé par Bailli-Ayrault, le 06/12/2025 en Python 3.7
#!/usr/bin/python3
print("Content-type: text/html; charset=utf-8\n")

print("""
<html>
<body>
<h1>Ajouter un pays</h1> <!-- Grand titre -->

<form method='get' action='insertionPays.py'> <!-- envoie les données à insertionPays.py -->
Nom du pays :
<input type='text' name='nomPays'> <!-- là où l'utilisateur tape le nom du pays -->
<br><br>
<input type='submit' value='Ajouter'> <!-- Bouton pour valider -->
</form>

<a href='index.py'>Retour menu</a>
</body>
</html>
""")

