# ==========================
# Détection des intentions
# ==========================

INTENTS = {

    "internet": [
        "internet",
        "wifi",
        "wi-fi",
        "connexion",
        "reseau",
        "réseau",
        "ethernet",
        "box"
    ],

    "vpn": [
        "vpn",
        "accès distant",
        "acces distant",
        "forticlient",
        "pulse secure"
    ],

    "outlook": [
        "outlook",
        "mail",
        "email",
        "messagerie",
        "courriel"
    ],

    "imprimante": [
        "imprimante",
        "imprimer",
        "impression",
        "scanner"
    ],

    "motdepasse": [
        "mot de passe",
        "password",
        "mdp",
        "compte bloqué",
        "compte bloque"
    ],

    "ordinateur": [
        "ordinateur",
        "pc",
        "lent",
        "bloqué",
        "bloque",
        "écran",
        "ecran"
    ],

    "logiciel": [
        "logiciel",
        "application",
        "programme",
        "excel",
        "word",
        "teams"
    ],

    "dossier": [
        "dossier",
        "partage",
        "lecteur réseau",
        "lecteur reseau",
        "fichier"
    ],

    "autre": [
        "autre"
    ]

}


def detecter_intention(message):

    texte = message.lower()

    for intention, mots in INTENTS.items():

        for mot in mots:

            if mot in texte:
                return intention

    return None