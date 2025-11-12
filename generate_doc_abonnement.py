import os
from datetime import datetime

SOURCE_FILE = "model/abonnement.py"
OUTPUT_FILE = "model.abonnement.html"

if not os.path.exists(SOURCE_FILE):
    raise FileNotFoundError(f" Le fichier {SOURCE_FILE} est introuvable !")

with open(SOURCE_FILE, "r", encoding="utf-8") as f:
    code_content = f.read()

spec_functionnelle = """
<h1>Projet DreamPark — Documentation du module <code>Abonnement</code></h1>

<section>
<h2>Auteurs</h2>
<p>
<strong>Réalisé par :</strong><br>
 <strong>annie claudia GACUTI</strong><br>
 <strong>kady merveille MAITOVO</strong><br>
<small>Licence 3 MIASHS — Parcours Informatique et SHS — Université Toulouse Jean-Jaurès</small>
</p>
</section>

<p>
Ce document présente la <strong>spécification fonctionnelle</strong> et les <strong>tests unitaires</strong>
du module <code>Abonnement</code> du système de gestion de parking <strong>DreamPark</strong>,
développé dans le cadre de la <em>Licence MIASHS, parcours Informatique et SHS (3e année)</em>.
</p>

<h2>Spécification fonctionnelle</h2>
<p>
Le module <strong>Abonnement</strong> gère la souscription des clients au service <em>DreamPark</em>,
la durée de validité et les avantages associés selon le type d’abonnement choisi.
Ce module est au cœur du système de fidélisation et d’automatisation du parking.
</p>

<h3>Objectifs du module</h3>
<ul>
    <li>Permettre à un client de souscrire à un abonnement : <em>Standard</em>, <em>Premium</em> ou <em>Garanti</em>.</li>
    <li>Activer ou désactiver un abonnement selon sa période de validité.</li>
    <li>Assurer la liaison entre le client et les services disponibles (livraison, maintenance, réservation automatique).</li>
    <li>Garantir la persistance des données liées à l’abonnement.</li>
</ul>

<h3>Cas d’utilisation liés</h3>
<ul>
    <li><strong>Se garer :</strong> l’abonnement Premium ou Garanti permet de réserver une place automatiquement.</li>
    <li><strong>Reprendre la voiture :</strong> un abonné Premium bénéficie d’un service de livraison prioritaire.</li>
    <li><strong>Entretien et maintenance :</strong> un abonné Garanti peut planifier des services de maintenance via le système.</li>
</ul>

<h3>Règles métier</h3>
<ul>
    <li>Un client peut détenir plusieurs abonnements, mais un seul peut être actif à la fois.</li>
    <li>Un abonnement expiré devient automatiquement inactif et doit être renouvelé.</li>
    <li>Le pack <em>Garanti</em> offre tous les avantages Premium plus la réservation automatique de place.</li>
</ul>

<h3>Flux d’informations</h3>
<ol>
    <li>Le client choisit son type d’abonnement à la borne ou sur l’application DreamPark.</li>
    <li>Les informations sont enregistrées dans la base de données (fichier JSON).</li>
    <li>Le module <code>Parking</code> utilise ces informations pour accorder des privilèges (ex : priorité d’accès).</li>
</ol>

<h2>Spécification des tests unitaires</h2>
<p><strong>Objectif :</strong> Vérifier la création, l’activation et la validité des abonnements.</p>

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
<tr><td>T25</td><td>test_abonnement_creation</td><td>Vérifie la création correcte d’un abonnement.</td><td>OK</td></tr>
<tr><td>T26</td><td>test_abonnement_inactif</td><td>Vérifie la désactivation d’un abonnement expiré.</td><td>False</td></tr>
<tr><td>T27</td><td>test_abonnement_avantages</td><td>Vérifie la récupération de la liste d’avantages.</td><td>Liste valide</td></tr>
<tr><td>T28</td><td>test_abonnement_pack_garanti</td><td>Vérifie la reconnaissance du pack garanti.</td><td>True</td></tr>
</tbody>
</table>
"""

html_template = f"""<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>Documentation - Module Abonnement | DreamPark</title>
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
