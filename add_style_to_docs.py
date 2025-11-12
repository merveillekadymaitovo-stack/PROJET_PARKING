import os

STYLE = """
<style>
body {
    font-family: 'Segoe UI', Arial, sans-serif;
    margin: 40px;
    background-color: #f4f7fb;
    color: #222;
}
h1, h2, h3 {
    color: #0056b3;
}
pre {
    background-color: #eef3f8;
    padding: 10px;
    border-radius: 8px;
    overflow-x: auto;
}
table {
    border-collapse: collapse;
    width: 100%;
    margin: 20px 0;
    background-color: white;
    border-radius: 8px;
    box-shadow: 0 2px 6px rgba(0,0,0,0.1);
}
th, td {
    border: 1px solid #d0d7de;
    text-align: left;
    padding: 10px;
}
th {
    background-color: #0078d4;
    color: white;
}
tr:nth-child(even) {
    background-color: #f2f2f2;
}
a {
    color: #0078d4;
    text-decoration: none;
}
a:hover {
    text-decoration: underline;
}
code {
    color: #d63384;
}
</style>
"""

for file in os.listdir():
    if file.startswith("model.") and file.endswith(".html"):
        with open(file, "r", encoding="utf-8") as f:
            content = f.read()
        if "<style>" not in content:
            content = content.replace("</head>", f"{STYLE}</head>")
            with open(file, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"✅ Style ajouté à {file}")
