import unittest
from paiements import CarteBancaire, PayPal, Crypto


class TestPaiements(unittest.TestCase):
    def test_carte_bancaire_valide(self):
        cb = CarteBancaire(100.0, "49927398716", "123")
        resultat = cb.payer()
        self.assertIn("100.00", resultat)
        self.assertIn("CarteBancaire", resultat)

    def test_paypal_valide(self):
        pp = PayPal(55.5, "client@mail.com", "token_abc123")
        resultat = pp.payer()
        self.assertIn("55.50", resultat)
        self.assertIn("PayPal", resultat)

    def test_crypto_valide(self):
        cr = Crypto(200.0, "0x71C7656EC7ab88b098defB751B7401B5f6d8976F", "ETH")
        resultat = cr.payer()
        self.assertIn("200.00", resultat)
        self.assertIn("Crypto", resultat)

    def test_validations_erreurs(self):
        with self.assertRaises(ValueError):
            PayPal(-10, "client@mail.com", "token_abc123")
        with self.assertRaises(ValueError):
            CarteBancaire(50, "1234567890123456", "123")  # Échec Luhn


if __name__ == "__main__":
    unittest.main()