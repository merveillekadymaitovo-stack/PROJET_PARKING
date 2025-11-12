import os
from datetime import datetime

SOURCE_FILE = "model/voiture.py"
OUTPUT_FILE = "model.voiture.html"

if not os.path.exists(SOURCE_FILE):
    raise FileNotFoundError(f" Le fichier {SOURCE_FILE} est introuvable !")

with open(SOURCE_FILE, "r", encoding="utf-8") as f:
    code_content = f.read()

spec_functionnelle = """
<h1>Projet DreamPark — Documentation du module <code>Voiture</code></h1>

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
du module <code>Voiture</code> du système <strong>DreamPark</strong>.
</p>

<h2>Spécification fonctionnelle</h2>
<p>
Le module <strong>Voiture</strong> décrit les véhicules entrant dans le parking.
Il fournit les informations nécessaires à l’attribution automatique d’une place
et à la gestion du service client associé (livraison, entretien, maintenance).
</p>

<h3>Objectifs du module</h3>
<ul>
  <li>Enregistrer les caractéristiques des véhicules (taille, hauteur, immatriculation).</li>
  <li>Vérifier la compatibilité du véhicule avec les places disponibles.</li>
  <li>Lier chaque voiture à son propriétaire (<code>Client</code>).</li>
  <li>Permettre le suivi de l’état de stationnement.</li>
</ul>

<h3>Cas d’utilisation liés</h3>
<ul>
  <li><strong>Entrée du parking :</strong> La caméra détecte la plaque et les dimensions du véhicule.</li>
  <li><strong>Attribution de place :</strong> Le système trouve une place compatible.</li>
  <li><strong>Sortie du parking :</strong> Le véhicule est téléporté vers la borne choisie.</li>
</ul>

<h3>Règles métier</h3>
<ul>
  <li>Une voiture ne peut être garée que si elle respecte les dimensions maximales d’une place.</li>
  <li>Chaque véhicule est lié à un seul client à la fois.</li>
  <li>Les voitures d’abonnés Premium ont priorité sur les non-abonnés.</li>
</ul>

<h3>Flux d’informations</h3>
<ol>
  <li>La caméra capture les informations du véhicule.</li>
  <li>Le module <code>Parking</code> interroge le module <code>Voiture</code> pour les dimensions.</li>
  <li>Une place est attribuée ou refusée selon la compatibilité.</li>
</ol>

<h2>Spécification des tests unitaires</h2>
<p><strong>Objectif :</strong> Vérifier la gestion des données véhicule et le lien avec le client.</p>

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
<tr><td>T13</td><td>test_creation_voiture</td><td>Vérifie la création d’un véhicule avec ses dimensions.</td><td>OK</td></tr>
<tr><td>T14</td><td>test_afficher_infos</td><td>Vérifie l’affichage formaté des informations du véhicule.</td><td>Chaîne lisible</td></tr>
<tr><td>T15</td><td>test_est_abonne_false</td><td>Vérifie le cas d’un propriétaire non abonné.</td><td>False</td></tr>
<tr><td>T16</td><td>test_est_abonne_true</td><td>Vérifie le cas d’un propriétaire abonné.</td><td>True</td></tr>
</tbody>
</table>
"""

html_template = f"""<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>Documentation - Module Voiture | DreamPark</title>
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
