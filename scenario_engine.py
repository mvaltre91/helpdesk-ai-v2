import json
import os


class ScenarioEngine:

    def __init__(self):

        self.scenario = None
        self.nom = None
        self.index = 0
        self.reponses = []

    def charger(self, nom):

        chemin = os.path.join("data", f"{nom}.json")

        if not os.path.exists(chemin):
            return False

        with open(chemin, "r", encoding="utf-8") as fichier:
            self.scenario = json.load(fichier)

        self.nom = nom
        self.index = 0
        self.reponses = []

        return True

    def actif(self):

        return self.scenario is not None

    def question(self):

        if not self.actif():
            return None

        if self.index >= len(self.scenario["questions"]):
            return None

        return self.scenario["questions"][self.index]

    def texte_question(self):

        question = self.question()

        if question is None:
            return None

        return question["texte"]

    def choix_question(self):

        question = self.question()

        if question is None:
            return []

        return question["choix"]

    def repondre(self, texte):

        self.reponses.append(texte)

        self.index += 1

    def termine(self):

        if not self.actif():
            return False

        return self.index >= len(self.scenario["questions"])

    def resultat(self):

        return {

            "categorie": self.scenario["categorie"],
            "priorite": self.scenario["priorite"],
            "type": self.scenario["type"],
            "solutions": self.scenario["solutions"]

        }

    def reset(self):

        self.scenario = None
        self.nom = None
        self.index = 0
        self.reponses = []


engine = ScenarioEngine()