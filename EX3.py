import copy
from datetime import datetime

class ValidationMixin:
    # TODO: vérifier que le titre (self.titre) est non vide et renseigné
    pass

class HistoriqueMixin:
    # TODO: initialiser une liste d'historique et créer une méthode pour
    # sauvegarder une copie (copy.copy / copy.deepcopy) de l'ancienne description
    pass

class JournalisationMixin:
    # TODO: afficher un message horodaté avec datetime.now()
    pass

class Tache(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    def __init__(self, titre: str, description: str):
        # TODO: initialiser les mixins, les attributs (titre, description, date_creation),
        # valider le titre et journaliser la création
        pass

    def mettre_a_jour(self, description: str):
        # TODO: enregistrer l'ancienne description dans l'historique,
        # mettre à jour self.description et journaliser la modification
        pass

    def afficher_historique(self):
        # TODO: parcourir et afficher les versions enregistrées
        pass