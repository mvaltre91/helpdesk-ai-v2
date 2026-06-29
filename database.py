import sqlite3
from datetime import datetime

DB_NAME = "tickets.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def initialiser_database():

    connexion = get_connection()

    curseur = connexion.cursor()

    curseur.execute("""
        CREATE TABLE IF NOT EXISTS tickets(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            numero TEXT,

            utilisateur TEXT,

            type TEXT,

            categorie TEXT,

            priorite TEXT,

            statut TEXT,

            description TEXT,

            date_creation TEXT

        )
    """)

    connexion.commit()
    connexion.close()


def recuperer_tickets():

    connexion = get_connection()

    curseur = connexion.cursor()

    curseur.execute("""
        SELECT
            numero,
            categorie,
            priorite,
            statut,
            date_creation
        FROM tickets
        ORDER BY id DESC
    """)

    tickets = curseur.fetchall()

    connexion.close()

    return tickets


def creer_ticket(categorie, priorite, description):

    connexion = get_connection()

    curseur = connexion.cursor()

    numero = "INC" + datetime.now().strftime("%Y%m%d%H%M%S")

    date_creation = datetime.now().strftime("%d/%m/%Y %H:%M")

    curseur.execute("""
        INSERT INTO tickets(
            numero,
            utilisateur,
            type,
            categorie,
            priorite,
            statut,
            description,
            date_creation
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        numero,
        "Utilisateur",
        "Incident",
        categorie,
        priorite,
        "Ouvert",
        description,
        date_creation
    ))

    connexion.commit()
    connexion.close()

    return numero