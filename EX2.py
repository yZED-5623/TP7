import json
from datetime import datetime


class Serializable:
    def to_json(self):
        # On exclut l'attribut interne 'historique' (contenant des datetime) pour l'export JSON
        data = {k: v for k, v in self.__dict__.items() if k != "historique"}
        return json.dumps(data, ensure_ascii=False)

    @classmethod
    def from_json(cls, json_str: str):
        return cls(**json.loads(json_str))


class Historisable:
    def __init__(self):
        self.historique = []

    def enregistrer_etat(self):
        etat = {k: v for k, v in self.__dict__.items() if k != "historique"}
        self.historique.append((datetime.now(), etat.copy()))


class Journalisable:
    def journaliser(self, message: str):
        print(f"[Journal] {datetime.now()}: {message}")


class Contrat(Serializable, Historisable, Journalisable):
    def __init__(self, id: int, description: str):
        Historisable.__init__(self)
        self.id = id
        self.description = description

    def modifier(self, nouvelle_desc: str):
        self.journaliser(f"Modification du contrat {self.id}")
        self.enregistrer_etat()
        self.description = nouvelle_desc


if __name__ == "__main__":
    c = Contrat(1, "Initial")
    c.modifier("Révisé")
    print(c.to_json())
    print("Historique enregistré :", c.historique)