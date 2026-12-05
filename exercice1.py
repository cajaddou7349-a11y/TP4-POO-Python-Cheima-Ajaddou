class Animal:
    def parler(self):
        raise NotImplementedError("Cette méthode doit être redéfinie")


class Chien(Animal):
    def parler(self):
        return "Ouaf !"


class Chat(Animal):
    def parler(self):
        return "Miaou !"


class Vache(Animal):
    def parler(self):
        return "Meuh !"


class Robot:
    """Démonstration du Duck Typing : n'hérite pas d'Animal mais possède parler()."""
    def __init__(self, modele: str):
        self.modele = modele

    def parler(self):
        return f"Bip-bop ! Je suis le robot {self.modele}."


def faire_parler(entite):
    """Fonction polymorphe acceptant tout objet disposant d'une méthode parler()."""
    print(f"{entite.__class__.__name__} dit : {entite.parler()}")


if __name__ == "__main__":
    intervenants = [Chien(), Chat(), Vache(), Chien(), Robot("R2-D2")]
    for item in intervenants:
        faire_parler(item)