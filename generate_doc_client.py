import os
from datetime import datetime

SOURCE_FILE = "model/client.py"
OUTPUT_FILE = "model.client.html"

if not os.path.exists(SOURCE_FILE):
    raise FileNotFoundError(f" Le fichier {SOURCE_FILE} est introuvable !")

with open(SOURCE_FILE, "r", encoding="utf-8") as f:
    code_content = f.read()

spec_functionnelle = """
<h1>Projet DreamPark — Documentation du module <code>Client</code></h1>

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
du module <code>Client</code> du système de gestion du parking <strong>DreamPark</strong>.
</p>

<h2>Spécification fonctionnelle</h2>
<p>
Le module <strong>Client</strong> gère toutes les informations relatives aux utilisateurs du parking.
Il centralise la gestion des abonnements, des voitures et des services personnalisés. 
Ce module est une composante essentielle du système, car il fait le lien entre
le client et les autres modules (Abonnement, Voiture, Service).
</p>

<h3>Objectifs du module</h3>
<ul>
  <li>Permettre la création et la gestion d’un profil client.</li>
  <li>Associer des voitures au profil du client.</li>
  <li>Gérer les abonnements actifs et les services associés (livraison, maintenance, etc.).</li>
  <li>Conserver un historique pour la personnalisation des offres.</li>
</ul>

<h3>Cas d’utilisation liés</h3>
<ul>
  <li><strong>Se garer :</strong> le client abonné bénéficie d’un accès automatique et prioritaire.</li>
  <li><strong>Reprendre la voiture :</strong> un client peut demander la livraison via la borne.</li>
  <li><strong>Service client :</strong> un abonné peut demander un entretien ou une maintenance à distance.</li>
</ul>

<h3>Règles métier</h3>
<ul>
  <li>Un client peut enregistrer plusieurs véhicules, mais un seul abonnement actif à la fois.</li>
  <li>Le pack garanti permet de modifier les options à tout moment.</li>
  <li>Les données clients doivent être sauvegardées pour la fidélisation et les statistiques.</li>
</ul>

<h3>Flux d’informations</h3>
<ol>
  <li>Le client s’enregistre via la borne ou le portail DreamPark.</li>
  <li>Le module stocke ses informations (adresse, abonnements, véhicules).</li>
  <li>Lors d’une action (entrée, service, livraison), le module communique avec <code>Parking</code> et <code>Service</code>.</li>
</ol>

<h2>Spécification des tests unitaires</h2>
<p><strong>Objectif :</strong> Vérifier la gestion correcte des abonnements, des véhicules et des services clients.</p>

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
<tr><td>T9</td><td>test_ajout_voiture</td><td>Vérifie l’ajout d’une voiture au client.</td><td>Liste de voitures +1</td></tr>
<tr><td>T10</td><td>test_est_abonne_false</td><td>Vérifie le cas d’un client sans abonnement.</td><td>False</td></tr>
<tr><td>T11</td><td>test_est_abonne_true</td><td>Vérifie le cas d’un client avec abonnement actif.</td><td>True</td></tr>
<tr><td>T12</td><td>test_demander_service_livraison</td><td>Vérifie la demande d’un service de livraison.</td><td>Message/confirmation</td></tr>
</tbody>
</table>
"""

html_template = f"""<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>Documentation - Module Client | DreamPark</title>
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
