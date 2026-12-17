import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "manuka_check.py"


def run(text):
    r = subprocess.run([sys.executable, str(SCRIPT), "-"], input=text, capture_output=True, text=True)
    return r.returncode, r.stdout


class ManukaCheckTest(unittest.TestCase):
    def test_clean_text_passes(self):
        code, out = run(
            "Grüezi Anna\n\nIhr Glas 265+ stammt von Jeff Lukey auf D'Urville Island. "
            "Roh, unerhitzt, per Schiff, nicht per Flugzeug. Gratisversand ab CHF 70.\n"
        )
        self.assertEqual(code, 0, out)

    def test_health_claims_fail(self):
        for bad in ("Stärkt das Immunsystem im Winter.", "Hilft bei Halsweh.",
                    "Wirkt antibakteriell.", "Der Honig heilt.", "Ideal bei Erkältung."):
            code, out = run(bad)
            self.assertEqual(code, 1, bad)

    def test_brand_rules_fail(self):
        for bad in ("Nachhaltig produziert.", "Nur bei uns erhältlich.", "Jede Charge geprüft.",
                    "Grosse Grüße", "Der 400+ ist unser Bestseller.", "MGO 829+ für mehr Wirkung.",
                    "Gegen Akne."):
            code, out = run(bad)
            self.assertEqual(code, 1, bad)

    def test_pflanzenheiltechniker_allowed(self):
        code, out = run("Mark ist Pflanzenheiltechniker und Fachberater für Bienenprodukte.")
        self.assertEqual(code, 0, out)

    def test_informal_warns_only(self):
        code, out = run("Hast du schon probiert?")
        self.assertEqual(code, 0, out)
        self.assertIn("WARN", out)


if __name__ == "__main__":
    unittest.main()
