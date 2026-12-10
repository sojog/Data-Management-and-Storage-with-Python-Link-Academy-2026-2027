import requests


url = "https://catfact.ninja/fact"


facts = []


while len(facts) < 3:
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()


    fact = data["fact"]


    if fact not in facts:
        facts.append(fact)


html = f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Cat Facts</title>
</head>
<body>


    <h1>{facts[0]}</h1>
    <h2>{facts[1]}</h2>
    <h3>{facts[2]}</h3>


</body>
</html>
"""


with open("06_cat_facts.html", "w", encoding="utf-8") as file:
    file.write(html)


print("Fisierul 'Cat facts HTML' a fost creat cu succes!")