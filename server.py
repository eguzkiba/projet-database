# Créé par Bailli-Ayrault, le 06/12/2025 en Python 3.7
#!/usr/bin/python3
import http.server #permet de créer le site
import os # manipuler les chemins et afficher le dossier courant
import cgitb # # pour afficher les erreurs
cgitb.enable() # Affiche les erreurs Python dans le navigateur directement

PORT = 8888
server_address = ("", PORT)

server = http.server.HTTPServer #créer le server
handler = http.server.CGIHTTPRequestHandler # permet d'exécuter les fichiers .py
handler.cgi_directories = ["/"] # les fichiers .py pourront être exécutés comme des pages web

print("Serveur actif sur le port :", PORT)
print("Racine du serveur :", os.getcwd())

httpd = server(server_address, handler)
httpd.serve_forever() # Boucle infinie qui fais tourner le server a l'infini

