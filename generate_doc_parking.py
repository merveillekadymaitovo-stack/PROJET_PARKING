import os
from datetime import datetime

SOURCE_FILE = "model/parking.py"
OUTPUT_FILE = "model.parking.html"

if not os.path.exists(SOURCE_FILE):
    raise FileNotFoundError(f" Le fichier {SOURCE_FILE} est introuvable !")

with open(SOURCE_FILE, "r", encoding="utf-8") as f:
    code_content = f.read()

spec_functionnelle = """
<h1>Projet DreamPark — Documentation du module <code>Parking</code></h1>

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
du module <code>Parking</code> du système <strong>DreamPark</strong>.
</p>

<h2>Spécification fonctionnelle</h2>
<p>
Le module <strong>Parking</strong> constitue le cœur du système DreamPark.  
Il gère l’ensemble des opérations liées à la gestion du stationnement :
l’attribution des places, les entrées/sorties de véhicules, la mise à jour des
données et la sauvegarde de l’état du parking.
</p>

<h3>Objectifs du module</h3>
<ul>
  <li>Assurer la gestion centralisée du parking et de ses composants.</li>
  <li>Attribuer automatiquement une place compatible à chaque voiture entrante.</li>
  <li>Gérer les sorties et libérer les places correspondantes.</li>
  <li>Maintenir un historique complet des opérations pour les statistiques.</li>
  <li>Synchroniser les données du parking grâce à la persistance (fichier JSON).</li>
</ul>

<h3>Cas d’utilisation liés</h3>
<ul>
  <li><strong>Se garer :</strong> attribution automatique d’une place libre adaptée à la voiture.</li>
  <li><strong>Reprendre la voiture :</strong> libération de la place et mise à jour du nombre de places disponibles.</li>
  <li><strong>Statistiques :</strong> enregistrement des mouvements pour analyser la fréquentation.</li>
</ul>

<h3>Règles métier</h3>
<ul>
  <li>Une place ne peut être attribuée qu’à un seul véhicule à la fois.</li>
  <li>Si le parking est plein, une valeur particulière est retournée (aucune place disponible).</li>
  <li>Chaque entrée ou sortie doit être enregistrée dans l’historique.</li>
  <li>Les abonnés Premium et Garanti ont priorité lors de l’attribution de place.</li>
</ul>

<h3>Flux d’informations</h3>
<ol>
  <li>La caméra détecte le véhicule et envoie ses caractéristiques au système.</li>
  <li>Le module <code>Parking</code> attribue une place compatible et met à jour l’affichage.</li>
  <li>Lors de la sortie, la place est libérée et enregistrée dans l’historique.</li>
  <li>Les données sont sauvegardées automatiquement dans un fichier JSON.</li>
</ol>

<h2>Spécification des tests unitaires</h2>
<p><strong>Objectif :</strong> Vérifier la gestion complète du stationnement (attribution, libération, disponibilité, persistance).</p>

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
<tr><td>T17</td><td>test_assigner_place</td><td>Vérifie l’attribution correcte d’une place libre à une voiture.</td><td>Place occupée</td></tr>
<tr><td>T18</td><td>test_liberer_place</td><td>Vérifie la libération correcte d’une place.</td><td>Place disponible</td></tr>
<tr><td>T19</td><td>test_places_disponibles</td><td>Vérifie le calcul du nombre de places libres.</td><td>Nombre exact</td></tr>
<tr><td>T20</td><td>test_sauvegarde_chargement</td><td>Vérifie la sauvegarde et le rechargement des données du parking.</td><td>Données cohérentes</td></tr>
</tbody>
</table>
"""

html_template = f"""<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>Documentation - Module Parking | DreamPark</title>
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
