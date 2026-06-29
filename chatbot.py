from conversation_rules import reponse_conversation
from scenario_manager import detecter_intention
from scenario_engine import engine
from database import creer_ticket


def afficher_question():

    return f"""{engine.texte_question()}

Choix possibles :

- {"\n- ".join(engine.choix_question())}
"""


def traiter_message(message):

    message = message.strip()

    # -------------------------
    # Conversation naturelle
    # -------------------------

    reponse = reponse_conversation(message)

    if reponse:
        return reponse

    # -------------------------
    # Un scénario est déjà actif
    # -------------------------

    if engine.actif():

        engine.repondre(message)

        if engine.termine():

            resultat = engine.resultat()

            numero = creer_ticket(

                resultat["categorie"],
                resultat["priorite"],
                f"Incident {resultat['categorie']}"

            )

            texte = f"""✅ Diagnostic terminé

🎫 Ticket créé : {numero}

Type : {resultat["type"]}

Catégorie : {resultat["categorie"]}

Priorité : {resultat["priorite"]}

Solutions proposées :

"""

            for solution in resultat["solutions"]:
                texte += f"• {solution}\n"

            engine.reset()

            return texte

        return afficher_question()

    # -------------------------
    # Nouveau scénario
    # -------------------------

    intention = detecter_intention(message)

    if intention:

        if engine.charger(intention):

            return afficher_question()

    # -------------------------
    # Aucune correspondance
    # -------------------------

    return """🤔 Je n'ai pas compris votre demande.

Je peux vous aider pour :

🌐 Internet
📧 Outlook
🖨️ Imprimante
🔒 VPN
💻 Ordinateur
🔑 Mot de passe
📁 Dossier réseau
💾 Logiciel

Décrivez simplement votre problème."""