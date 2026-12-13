import json
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# liste initiale de dictionnaires (slide 6)
persons = [
    {"nom": "nom1", "prenom": "prenom1", "points": 5},
    {"nom": "nom2", "prenom": "prenom2", "points": 10},
    {"nom": "nom3", "prenom": "prenom3", "points": 15}
]

# page d'accueil : afficher le tableau
@app.route('/')
def index():
    # calculer le nombre de lignes et le total des points
    lignes = len(persons)
    points = 0
    for p in persons:
        points += p["points"]
    return render_template('index.html', persons=persons, lignes=lignes, points=points)

# afficher le formulaire d'ajout
@app.route('/formAdd')
def formAdd():
    return render_template('formAdd.html')

# ajouter une personne dans la liste
@app.route('/addPerson', methods=["POST"])
def addPerson():
    nom = request.form['nom']
    prenom = request.form['prenom']
    points = int(request.form['points'])

    persons.append({"nom": nom, "prenom": prenom, "points": points})
    return redirect('/')

# afficher le formulaire de suppression
@app.route('/formDelete')
def formDelete():
    return render_template('formDelete.html')

# supprimer une personne selon son numéro (1, 2, 3...)
@app.route('/deletePerson', methods=["POST"])
def deletePerson():
    idx = int(request.form['id']) - 1
    if 0 <= idx < len(persons):
        persons.pop(idx)
    return redirect('/')

# afficher le JSON du tableau
@app.route('/dataJson')
def dataJson():
    lignes = len(persons)
    points = 0
    for p in persons:
        points += p["points"]

    resultat = json.dumps({"data": persons, "lignes": lignes, "points": points}, indent=4)
    return render_template('dataJson.html', resultat=resultat)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
