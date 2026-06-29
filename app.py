from flask import Flask, render_template, request, jsonify

from chatbot import traiter_message
from database import initialiser_database, recuperer_tickets

app = Flask(__name__)

# -----------------------------
# Base de données
# -----------------------------

initialiser_database()

# -----------------------------
# Accueil
# -----------------------------

@app.route("/")
def accueil():

    return render_template("index.html")


# -----------------------------
# Liste des tickets
# -----------------------------

@app.route("/tickets")
def tickets():

    return render_template(

        "tickets.html",

        tickets=recuperer_tickets()

    )


# -----------------------------
# Chatbot
# -----------------------------

@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    message = data.get("message", "")

    reponse = traiter_message(message)

    return jsonify({

        "response": reponse

    })


# -----------------------------
# Lancement
# -----------------------------

if __name__ == "__main__":

    app.run(debug=True)