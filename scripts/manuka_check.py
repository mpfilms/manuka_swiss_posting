#!/usr/bin/env python3
"""Deterministische Prüfung von Manuka-Swiss-Kundentexten (Regeln: manuka/regeln.md).

Aufruf:
  python3 scripts/manuka_check.py manuka/entwuerfe/crm-willkommen.md [weitere Dateien]
  echo "Text" | python3 scripts/manuka_check.py -

FAIL = Regelverstoss (Exit-Code 1), WARN = von Hand prüfen.
Der Check ersetzt nicht die inhaltliche Prüfung durch ms-02-brand.
"""
import re
import sys
from pathlib import Path

# (Muster, Meldung) – Gross-/Kleinschreibung egal
FAIL_RULES = [
    (r"ß", "«ß» – Schweizer Schreibweise verlangt «ss»"),
    (r"nachhaltig", "«nachhaltig» verboten – konkrete wahre Aussage verwenden (z. B. «per Schiff, nicht per Flugzeug»)"),
    (r"plastikfrei|klimafreundlich|klimaneutral|umweltfreundlich|schont die natur", "Umwelt-Pauschalaussage verboten"),
    (r"immunsystem|\bimmun|abwehrkr[äa]ft|abwehr st[äa]rk", "Gesundheitsbezug (Immunsystem/Abwehr) verboten (LIV Anhang 14)"),
    (r"antibakteriell|antibiotisch|antiviral|antimikrobiell|keimt[öo]tend", "Wirkungsaussage verboten (LIV)"),
    (r"erk[äa]ltung|grippe|husten|halsschmerz|halsweh|entz[üu]ndung|wundheilung", "Krankheitsbezug verboten (LIV)"),
    (r"\bheil(t|en|end|ende|ender|endes|ung|wirkung|kraft|kr[äa]fte|mittel)\b", "Heilversprechen verboten (LIV)"),
    (r"\bakne\b", "Kosmetik: «unreine Haut» statt «Akne»"),
    (r"nur bei uns|exklusiv nur hier|sonst nirgends", "Falsch: Apotheken führen den Honig auch – «Als einziger Importeur von Master Beekeeper …»"),
    (r"jede charge (ist |wird )?(labor)?gepr[üu]ft|alle chargen (sind )?gepr[üu]ft", "Falsch: Laborberichte nur zu ausgewählten Chargen"),
    (r"pflanzenheilpraktiker", "Falsch: Marks Diplom heisst «Pflanzenheiltechniker»"),
    (r"vitamin\s*c", "Halstäfeli enthalten kein Vitamin C"),
    (r"st[äa]rkt (die|das|den|ihre|ihr)|hilft (bei|gegen)|wirkt (gegen|bei)|gut f[üu]r (die|das|den|ihre|ihr) (gesundheit|immun|hals|darm|magen|haut)", "Wirkungsaussage verboten (LIV)"),
    (r"medizinisch|therapeutisch|klinisch (getestet|gepr[üu]ft|bewiesen)", "Medizinischer Anspruch verboten"),
    (r"magie|magisch|wundermittel|superfood", "Übertreibung/esoterisch – passt nicht zur Marke"),
]

WARN_RULES = [
    (r"naturrein|\brein\b", "«rein/naturrein» nicht als Slogan verwenden"),
    (r"€|\beur\b|\bfr\.\s?\d", "Währung: CHF-Format verwenden (CHF 49.00)"),
    (r"\bdu\b|\bdir\b|\bdich\b|\bdein(e|en|em|er|es)?\b", "Kunden werden mit «Sie» angesprochen"),
    (r"vor weihnachten|zu weihnachten (geliefert|da|bei ihnen)|unter den (christ|weihnachts)?baum|rechtzeitig (zu|bis) weihnachten", "Lieferversprechen Weihnachten: nach dem Bestellschluss nur mit Bestätigung von Mark/Adele"),
    (r"nur noch heute|letzte chance|nur noch \d+ (gl[äa]ser|st[üu]ck)|solange vorrat", "Knappheit/Countdown nur, wenn echt und belegt"),
    (r"\bstatt\s+chf|\bvorher\s+chf|durchgestrichen", "Streichpreis nur mit echtem Vorpreis"),
    (r"\bmgo\b", "MGO nur sachlich als Laborwert, ohne Wirkung"),
    (r"\bumf\b", "UMF nur sachlich, ohne Wirkung"),
    (r"besser|st[äa]rker", "Stufen: höher = kräftiger im Geschmack, nicht besser"),
]

CROSS_RULES = [
    # (Muster A, Muster B, Meldung) – beide im selben Satz/Zeile => FAIL
    (r"\bmgo\b|\bumf\b|methylglyoxal", r"wirk|gesund|schutz|abwehr|k[öo]rper", "MGO/UMF mit Wirkung verknüpft"),
    (r"400\s?\+", r"bestseller|meistverkauft|beliebteste", "Bestseller ist 265+, nicht 400+"),
    (r"pflanzenheiltechniker", r"wirk|gesund|honig hilft|empfiehlt", "Marks Diplom nie mit Produktwirkung verknüpfen"),
]


def check(text: str, label: str) -> int:
    fails = 0
    lines = text.splitlines()
    for no, line in enumerate(lines, 1):
        low = line.lower()
        for pat, msg in FAIL_RULES:
            for m in re.finditer(pat, low):
                print(f"FAIL {label}:{no}: {msg} → «{line.strip()[:120]}»")
                fails += 1
                break
        for a, b, msg in CROSS_RULES:
            for sentence in re.split(r"(?<=[.!?])\s+", low):
                if re.search(a, sentence) and re.search(b, sentence):
                    print(f"FAIL {label}:{no}: {msg} → «{line.strip()[:120]}»")
                    fails += 1
                    break
        for pat, msg in WARN_RULES:
            if re.search(pat, low):
                print(f"WARN {label}:{no}: {msg} → «{line.strip()[:120]}»")
    return fails


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    total = 0
    for arg in argv:
        if arg == "-":
            total += check(sys.stdin.read(), "stdin")
        else:
            p = Path(arg)
            if not p.exists():
                print(f"FAIL {arg}: Datei nicht gefunden")
                total += 1
                continue
            total += check(p.read_text(encoding="utf-8"), arg)
    print(f"{'FAIL' if total else 'OK'}: {total} Regelverstoss/-verstösse")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
