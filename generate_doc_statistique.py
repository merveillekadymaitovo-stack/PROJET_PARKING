import os
from datetime import datetime

SOURCE_FILE = "model/statistique.py"
OUTPUT_FILE = "model.statistique.html"

if not os.path.exists(SOURCE_FILE):
    raise FileNotFoundError(f" Le fichier {SOURCE_FILE} est introuvable !")

with open(SOURCE_FILE, "r", encoding="utf-8") as f:
    code_content = f.read()

spec_functionnelle = """
<h1>Projet DreamPark — Documentation du module <code>Statistique</code></h1>

<section>
<h2>Auteurs</h2>
<p>
 <strong>annie claudia GACUTI</strong><br>
 <strong>kady merveille MAITOVO</strong><br>
<small>Licence 3 MIASHS — Parcours Informatique et SHS — Université Toulouse Jean-Jaurès</small>
</p>
</section>

<p>
Ce document présente la <strong>spécification fonctionnelle</strong> et les <strong>tests unitaires</strong>
du module <code>Statistique</code> du système <strong>DreamPark</strong>.
</p>

<h2>Spécification fonctionnelle</h2>
<p>
Le module <strong>Statistique</strong> fournit des indicateurs de performance sur le
fonctionnement du parking DreamPark.  
Il permet d’analyser les tendances d’utilisation et d’aider à la fidélisation des clients.
</p>

<h3>Objectifs du module</h3>
<ul>
  <li>Analyser les données issues de l’historique du parking.</li>
  <li>Produire des indicateurs de gestion (taux d’occupation, fréquentation, etc.).</li>
  <li>Identifier les services les plus demandés.</li>
  <li>Générer un rapport automatique pour la direction.</li>
</ul>

<h3>Cas d’utilisation liés</h3>
<ul>
  <li><strong>Édition des statistiques :</strong> l’administrateur génère un rapport complet.</li>
  <li><strong>Fidélisation :</strong> analyse des clients réguliers pour proposer des abonnements.</li>
  <li><strong>Réaménagement :</strong> étude du taux d’occupation pour planifier de nouvelles places.</li>
</ul>

<h3>Règles métier</h3>
<ul>
  <li>Les statistiques sont calculées uniquement à partir des données valides de l’historique.</li>
  <li>Chaque événement doit contenir au minimum une date et une immatriculation.</li>
  <li>Les rapports sont mis à jour automatiquement à chaque nouvelle session.</li>
</ul>

<h2>Spécification des tests unitaires</h2>
<p><strong>Objectif :</strong> Vérifier la cohérence et la précision des calculs statistiques.</p>

<table class="test-table">
<thead>
<tr>
<th>ID</th>
<th>Nom du test</th>
<th>Description</th>
<th>Résultat attendu</th>
</tr>
</thead>
<tbody>
<tr><td>T33</td><td>test_taux_occupation</td><td>Vérifie le calcul du taux d’occupation du parking.</td><td>Valeur en %</td></tr>
<tr><td>T34</td><td>test_nb_vehicules_jour</td><td>Vérifie le comptage correct des véhicules par jour.</td><td>Nombre entier</td></tr>
<tr><td>T35</td><td>test_services_populaires</td><td>Vérifie l’identification des services les plus utilisés.</td><td>Dictionnaire valide</td></tr>
<tr><td>T36</td><td>test_generer_rapport</td><td>Vérifie la génération du rapport texte complet.</td><td>Chaîne de caractères</td></tr>
</tbody>
</table>
"""

html_template = f"""<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>Documentation - Module Statistique | DreamPark</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
{spec_functionnelle}
<h2>Code source du module</h2>
<pre><code>{code_content}</code></pre>
<footer>
    <p> Projet DreamPark — Partie 0 : Spécification fonctionnelle et tests unitaires.<br>
    Généré le {datetime.now().strftime("%d/%m/%Y à %H:%M")}.</p>
</footer>
</body>
</html>
"""

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write(html_template)

print(f" Documentation générée : {OUTPUT_FILE}")
print(" Ouvre le fichier dans ton navigateur pour visualiser le rendu.")
