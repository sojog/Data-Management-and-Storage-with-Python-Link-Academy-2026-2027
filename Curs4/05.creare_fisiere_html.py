import requests

starter_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>
</head>
<body> 
</body>
</html>
"""

while next_logo := input("Alege urmatorul logo\n"):
    print("Trebuie cautat logo-ul pt:", next_logo)
    response = requests.get(f"https://logotypes.dev/{next_logo}?variant=glyph&version=color")
    print(response.request.url)
    if response.status_code == 404:
        print("Logo-ul nu exista in baza de date")
    else:
        print(response.text)
        with open(f"05.{next_logo}.html", "w") as file_writer:
            file_writer.write(response.text)


with open("05.logos.html", "w") as file_writer:
    file_writer.write(starter_html)