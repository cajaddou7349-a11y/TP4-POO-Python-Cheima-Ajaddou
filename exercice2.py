from abc import ABC, abstractmethod
import math


class ColorMixin:
    """Mixin permettant d'ajouter une couleur à n'importe quelle forme."""
    def __init__(self, couleur: str = "Aucune", *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.couleur = couleur

    def info_couleur(self) -> str:
        return f" [Couleur : {self.couleur}]" if self.couleur != "Aucune" else ""


class Forme(ABC):
    @abstractmethod
    def aire(self) -> float:
        pass

    def __str__(self):
        return f"{self.__class__.__name__} – aire : {self.aire():.2f}"


class Cercle(ColorMixin, Forme):
    def __init__(self, rayon: float, couleur: str = "Aucune"):
        if rayon <= 0:
            raise ValueError("Le rayon doit être strictement positif.")
        super().__init__(couleur=couleur)
        self.rayon = rayon

    def aire(self) -> float:
        return math.pi * self.rayon ** 2

    def __str__(self):
        return super().__str__() + self.info_couleur()


class Rectangle(ColorMixin, Forme):
    def __init__(self, largeur: float, hauteur: float, couleur: str = "Aucune"):
        if largeur <= 0 or hauteur <= 0:
            raise ValueError("Les dimensions doivent être strictement positives.")
        super().__init__(couleur=couleur)
        self.largeur = largeur
        self.hauteur = hauteur

    def aire(self) -> float:
        return self.largeur * self.hauteur

    def __str__(self):
        return super().__str__() + self.info_couleur()


class Carre(Rectangle):
    def __init__(self, cote: float, couleur: str = "Aucune"):
        super().__init__(largeur=cote, hauteur=cote, couleur=couleur)


class Triangle(ColorMixin, Forme):
    def __init__(self, base: float, hauteur: float, couleur: str = "Aucune"):
        if base <= 0 or hauteur <= 0:
            raise ValueError("La base et la hauteur doivent être strictement positives.")
        super().__init__(couleur=couleur)
        self.base = base
        self.hauteur = hauteur

    def aire(self) -> float:
        return 0.5 * self.base * self.hauteur

    def __str__(self):
        return super().__str__() + self.info_couleur()


if __name__ == "__main__":
    formes = [
        Cercle(3, couleur="Rouge"),
        Rectangle(4, 5, couleur="Bleu"),
        Triangle(6, 2),
        Carre(4, couleur="Vert")
    ]

    for f in formes:
        print(f)