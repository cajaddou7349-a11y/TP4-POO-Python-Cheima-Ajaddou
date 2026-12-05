# TP 4 : Polymorphisme, Classes Abstraites et Duck Typing en Python

Ce dépôt contient les exercices du **TP 4** de Programmation Orientée Objet en Python portant sur le polymorphisme dynamique, le *duck typing*, les classes abstraites (`abc.ABC`) et les mixins.

## Prérequis
- **Python 3.8** ou supérieur

## Structure du projet

| Exercice | Fichier(s) | Concepts abordés |
| :--- | :--- | :--- |
| **Exercice 1** — Animaux & Duck Typing | `exercice1.py` | Interface commune `parler()`, sous-classes (`Chien`, `Chat`, `Vache`) et *duck typing* (`Robot`) |
| **Exercice 2** — Formes géométriques | `exercice2.py` | Classe abstraite `Forme(ABC)`, `@abstractmethod`, spécialisation `Carre` et `ColorMixin` |
| **Exercice 3** — Système de paiements | `paiements.py`, `test_paiements.py` | Abstraction `Paiement(ABC)`, attributs protégés, validation Luhn et tests unitaires (`unittest`) |

## Exécution

```bash
python exercice1.py
python exercice2.py
python paiements.py
python -m unittest test_paiements.py
