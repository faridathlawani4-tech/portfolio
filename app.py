from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/parcours")
def parcours():
    return render_template("parcours.html")

@app.route("/competences")
def competences():
    return render_template("competences.html")


@app.route("/alternance")
def alternance():
    return render_template("alternance.html")

@app.route("/projects")
def projects():
    return render_template("projects.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

if __name__ == "__main__":
    app.run(debug=True)

@app.route("/parcours")
def parcours():
    return render_template("parcours.html")
