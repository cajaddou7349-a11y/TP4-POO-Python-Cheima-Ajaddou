from abc import ABC, abstractmethod


class Paiement(ABC):
    def __init__(self, montant: float):
        if montant <= 0:
            raise ValueError("Le montant du paiement doit être strictement positif.")
        self._montant = float(montant)

    @property
    def montant(self) -> float:
        return self._montant

    @abstractmethod
    def payer(self) -> str:
        """Exécute le paiement et retourne une chaîne de confirmation."""
        pass


class CarteBancaire(Paiement):
    def __init__(self, montant: float, numero: str, cvv: str):
        super().__init__(montant)
        numero_nettoye = numero.replace(" ", "")
        if not self._verifier_luhn(numero_nettoye):
            raise ValueError("Numéro de carte bancaire invalide.")
        if not (cvv.isdigit() and len(cvv) in (3, 4)):
            raise ValueError("Le CVV doit contenir 3 ou 4 chiffres.")
        self._numero = numero_nettoye
        self._cvv = cvv

    @staticmethod
    def _verifier_luhn(numero: str) -> bool:
        """Validation simplifiée de Luhn pour vérifier le numéro de carte."""
        if not numero.isdigit() or len(numero) < 13:
            return False
        chiffres = [int(c) for c in numero]
        somme = 0
        parite = len(chiffres) % 2
        for i, chiffre in enumerate(chiffres):
            if i % 2 == parite:
                chiffre *= 2
                if chiffre > 9:
                    chiffre -= 9
            somme += chiffre
        return somme % 10 == 0

    def payer(self) -> str:
        masque = f"**** **** **** {self._numero[-4:]}"
        return f"[CarteBancaire] Paiement de {self._montant:.2f} € validé sur la carte {masque}."


class PayPal(Paiement):
    def __init__(self, montant: float, email: str, token: str):
        super().__init__(montant)
        if "@" not in email or "." not in email:
            raise ValueError("Adresse e-mail PayPal invalide.")
        if len(token.strip()) < 6:
            raise ValueError("Token d'API PayPal invalide.")
        self._email = email
        self._token = token

    def payer(self) -> str:
        return f"[PayPal] Paiement de {self._montant:.2f} € effectué via le compte {self._email}."


class Crypto(Paiement):
    RESEAUX_SUPPORTES = {"BTC", "ETH", "SOL", "USDT"}

    def __init__(self, montant: float, wallet_id: str, reseau: str):
        super().__init__(montant)
        reseau_upper = reseau.upper()
        if reseau_upper not in self.RESEAUX_SUPPORTES:
            raise ValueError(f"Réseau non supporté ({reseau}). Choix : {self.RESEAUX_SUPPORTES}")
        if len(wallet_id.strip()) < 8:
            raise ValueError("Identifiant de portefeuille trop court.")
        self._wallet_id = wallet_id
        self._reseau = reseau_upper

    def payer(self) -> str:
        wallet_court = f"{self._wallet_id[:6]}...{self._wallet_id[-4:]}"
        return f"[Crypto - {self._reseau}] Transfert de {self._montant:.2f} € vers le wallet {wallet_court}."


def traiter_paiements(liste_paiements: list[Paiement]):
    """Traite une collection hétérogène de paiements par polymorphisme pur."""
    for paiement in liste_paiements:
        print(paiement.payer())


if __name__ == "__main__":
    paiements = [
        CarteBancaire(120.50, "49927398716", "123"),
        CarteBancaire(45.00, "4532015112830366", "987"),
        PayPal(89.99, "alice@example.com", "tok_live_987654"),
        PayPal(15.00, "bob@example.com", "tok_test_123456"),
        Crypto(350.00, "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa", "BTC"),
        Crypto(75.25, "0x71C7656EC7ab88b098defB751B7401B5f6d8976F", "ETH"),
    ]

    traiter_paiements(paiements)