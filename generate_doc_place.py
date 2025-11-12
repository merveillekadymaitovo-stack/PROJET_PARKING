import os
from datetime import datetime

SOURCE_FILE = "model/place.py"
OUTPUT_FILE = "model.place.html"

if not os.path.exists(SOURCE_FILE):
    raise FileNotFoundError(f" Le fichier {SOURCE_FILE} est introuvable !")

with open(SOURCE_FILE, "r", encoding="utf-8") as f:
    code_content = f.read()

spec_functionnelle = """
<h1>Projet DreamPark — Documentation du module <code>Place</code></h1>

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
du module <code>Place</code> du système <strong>DreamPark</strong>.
</p>

<h2>Spécification fonctionnelle</h2>
<p>
Le module <strong>Place</strong> gère les emplacements physiques du parking.  
Chaque place est identifiée par un code unique et possède des dimensions maximales
autorisées. Le module permet de contrôler et de modifier l’état d’occupation
des emplacements.
</p>

<h3>Objectifs du module</h3>
<ul>
  <li>Assurer la gestion précise de l’état (libre/occupé) de chaque place.</li>
  <li>Garantir la compatibilité entre les dimensions de la voiture et celles de la place.</li>
  <li>Permettre la libération automatique lors de la sortie d’un véhicule.</li>
</ul>

<h3>Cas d’utilisation liés</h3>
<ul>
  <li><strong>Se garer :</strong> attribuer une place libre au véhicule.</li>
  <li><strong>Reprendre la voiture :</strong> libérer la place occupée.</li>
  <li><strong>Statistiques :</strong> mesurer le taux d’occupation du parking.</li>
</ul>

<h3>Règles métier</h3>
<ul>
  <li>Une place ne peut être occupée que par un seul véhicule à la fois.</li>
  <li>Une place libre doit répondre aux critères de dimensions du véhicule.</li>
  <li>Les changements d’état doivent être immédiatement répercutés dans le système.</li>
</ul>

<h2>Spécification des tests unitaires</h2>
<p><strong>Objectif :</strong> Vérifier la cohérence du comportement des méthodes de gestion des places.</p>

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
<tr><td>T21</td><td>test_place_creation</td><td>Vérifie la création correcte d’une place.</td><td>Objet Place valide</td></tr>
<tr><td>T22</td><td>test_place_occupation</td><td>Vérifie que la place devient occupée après appel de <code>occuper()</code>.</td><td>True</td></tr>
<tr><td>T23</td><td>test_place_liberation</td><td>Vérifie que la place redevient disponible après <code>liberer()</code>.</td><td>False</td></tr>
<tr><td>T24</td><td>test_place_disponibilite</td><td>Teste le bon fonctionnement de <code>est_disponible()</code>.</td><td>Valeur correcte</td></tr>
</tbody>
</table>
"""

html_template = f"""<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>Documentation - Module Place | DreamPark</title>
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
