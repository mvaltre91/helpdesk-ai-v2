import random

# ==========================
# Réponses naturelles
# ==========================

SALUTATIONS = [
    "bonjour",
    "salut",
    "hello",
    "hey",
    "yo",
    "bonsoir",
    "coucou"
]

REMERCIEMENTS = [
    "merci",
    "merci beaucoup",
    "thanks",
    "thx"
]

AU_REVOIR = [
    "au revoir",
    "bye",
    "à bientôt",
    "bonne journée",
    "bonne soirée"
]

CA_VA = [
    "ça va",
    "ca va",
    "comment vas-tu",
    "tu vas bien"
]

QUI_ES_TU = [
    "qui es-tu",
    "qui es tu",
    "tu es qui"
]

CAPACITES = [
    "que peux-tu faire",
    "que peux tu faire",
    "aide",
    "help"
]


def reponse_conversation(message):

    texte = message.lower().strip()

    # -------------------------
    # Bonjour
    # -------------------------

    if any(mot in texte for mot in SALUTATIONS):

        return random.choice([

            "👋 Bonjour ! Je suis votre assistant HelpDesk.\n\nQuel est votre problème informatique ?",

            "😊 Bonjour ! Je peux vous aider à diagnostiquer un incident informatique.\n\nExpliquez-moi votre problème.",

            "👋 Salut ! Décrivez votre problème et nous allons le résoudre ensemble."

        ])

    # -------------------------
    # Merci
    # -------------------------

    if any(mot in texte for mot in REMERCIEMENTS):

        return random.choice([

            "😊 Avec plaisir !",

            "👍 Je vous en prie.",

            "😁 Ravi d'avoir pu vous aider."

        ])

    # -------------------------
    # Au revoir
    # -------------------------

    if any(mot in texte for mot in AU_REVOIR):

        return random.choice([

            "👋 À bientôt !",

            "Bonne journée !",

            "Au revoir, n'hésitez pas à revenir si vous avez un autre problème."

        ])

    # -------------------------
    # Ça va ?
    # -------------------------

    if any(mot in texte for mot in CA_VA):

        return "😄 Très bien, merci ! Je suis prêt à vous aider. Quel est votre problème informatique ?"

    # -------------------------
    # Qui es-tu ?
    # -------------------------

    if any(mot in texte for mot in QUI_ES_TU):

        return (
            "🤖 Je suis HelpDesk Assistant.\n\n"
            "Mon rôle est de diagnostiquer les incidents informatiques, "
            "proposer des solutions et créer un ticket si nécessaire."
        )

    # -------------------------
    # Aide
    # -------------------------

    if any(mot in texte for mot in CAPACITES):

        return (
            "💡 Je peux vous aider pour :\n\n"
            "• 🌐 Internet\n"
            "• 🔒 VPN\n"
            "• 📧 Outlook\n"
            "• 🖨️ Imprimante\n"
            "• 💻 Ordinateur lent\n"
            "• 🔑 Mot de passe\n"
            "• 📁 Accès à un dossier\n"
            "• 💾 Logiciel\n\n"
            "Décrivez simplement votre problème."
        )

    # -------------------------
    # Hors sujet
    # -------------------------

    hors_sujet = [
        "pizza",
        "football",
        "météo",
        "film",
        "anime",
        "naruto",
        "one piece",
        "dragon ball",
        "chatgpt"
    ]

    if any(mot in texte for mot in hors_sujet):

        return (
            "😅 Je suis spécialisé dans le support informatique.\n\n"
            "Revenons à votre problème informatique afin que je puisse vous aider."
        )

    return None