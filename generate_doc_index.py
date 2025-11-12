import os

html_files = [f for f in os.listdir() if f.startswith("model.") and f.endswith(".html")]

with open("index.html", "w", encoding="utf-8") as f:
    f.write("<html><head><title>Documentation DreamPark</title>")
    f.write("<style>body{font-family:Segoe UI,Arial;margin:40px;background:#f8fbff;}h1{color:#0056b3;}ul{line-height:1.8;}a{color:#0078d4;text-decoration:none;font-size:18px;}a:hover{text-decoration:underline;}</style>")
    f.write("</head><body>")
    f.write("<h1> Documentation du projet DreamPark</h1>")
    f.write("<p>Partie 0 – Spécification fonctionnelle et tests</p><hr>")
    f.write("<ul>")
    for html in html_files:
        name = html.replace("model.", "").replace(".html", "").capitalize()
        f.write(f"<li><a href='{html}' target='_blank'>{name}</a></li>")
    f.write("</ul>")
    f.write("</body></html>")

print("✅ Fichier index.html généré avec succès.")
