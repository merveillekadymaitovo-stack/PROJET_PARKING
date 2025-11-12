import os
from datetime import datetime

SOURCE_FILE = "model/service.py"
OUTPUT_FILE = "model.service.html"

if not os.path.exists(SOURCE_FILE):
    raise FileNotFoundError(f" Le fichier {SOURCE_FILE} est introuvable !")

with open(SOURCE_FILE, "r", encoding="utf-8") as f:
    code_content = f.read()

spec_functionnelle = """
<h1>Projet DreamPark — Documentation du module <code>Service</code></h1>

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
du module <code>Service</code> du système <strong>DreamPark</strong>.
</p>

<h2>Spécification fonctionnelle</h2>
<p>
Le module <strong>Service</strong> permet de gérer les services complémentaires offerts
aux clients abonnés du parking DreamPark.  
Chaque service possède un cycle de vie (activation, exécution, désactivation)
et un rapport final une fois terminé.
</p>

<h3>Objectifs du module</h3>
<ul>
  <li>Assurer la gestion du cycle de vie des services (création → activation → désactivation).</li>
  <li>Permettre la génération d’un rapport de prestation (entretien, livraison, etc.).</li>
  <li>Associer chaque service à un client ou véhicule précis.</li>
</ul>

<h3>Cas d’utilisation liés</h3>
<ul>
  <li><strong>Livraison :</strong> un voiturier téléporte le véhicule à l’adresse du client.</li>
  <li><strong>Entretien :</strong> la voiture est prise en charge pour nettoyage ou maintenance.</li>
  <li><strong>Maintenance :</strong> intervention technique sur le véhicule avant restitution.</li>
</ul>

<h3>Règles métier</h3>
<ul>
  <li>Un service actif doit être désactivé une fois terminé.</li>
  <li>Chaque service doit comporter un rapport après exécution.</li>
  <li>Seuls les clients abonnés peuvent accéder à certains services premium.</li>
</ul>

<h2>Spécification des tests unitaires</h2>
<p><strong>Objectif :</strong> Vérifier la gestion correcte du cycle de vie et des rapports de services.</p>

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
<tr><td>T29</td><td>test_service_creation</td><td>Vérifie la création correcte d’un service.</td><td>Objet Service valide</td></tr>
<tr><td>T30</td><td>test_service_activation</td><td>Vérifie que le service passe à l’état actif.</td><td>True</td></tr>
<tr><td>T31</td><td>test_service_desactivation</td><td>Vérifie la désactivation d’un service actif.</td><td>False</td></tr>
<tr><td>T32</td><td>test_service_rapport</td><td>Vérifie la génération correcte du rapport de service.</td><td>Texte généré</td></tr>
</tbody>
</table>
"""

html_template = f"""<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>Documentation - Module Service | DreamPark</title>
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
