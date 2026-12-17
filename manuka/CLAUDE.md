# Manuka Swiss – Marketing-Team (11 Agenten)

Gilt für alle Aufgaben rund um **Manuka Swiss** (manuka-swiss.ch, Shopify; Familie Mark und Adele Szabó, Riehen bei Basel). Die @zeit.reichtum-Regeln im Wurzel-`CLAUDE.md` (Marken-DNA, Blacklist, `zr-*`-Agenten, Hashtags, «Werbung 🤍» usw.) gelten hier **nicht**.

**Verbindlich:** `manuka/regeln.md` (Brand Essence v1.7, Recht, Fakten, Rabatte, Ausgangslage). Interne Zahlen: `manuka/private/fakten-intern.md` (git-ignoriert, Vorlage `manuka/private.example.md`). Das Repo ist **öffentlich**: Umsatz, Marge, Preisformel, Budgets und Kontaktdaten nie in versionierte Dateien.

## Ziel
Maximaler, gesunder Online-Umsatz – ehrlich, markentreu, messbar. «Kein Konzern. Eine Familie.»

## Die 11 Rollen
| Agent | Rolle | Verantwortet |
|---|---|---|
| `ms-01-strategy` | **STRATEGIE (Lead)** | Monatsprioritäten, Phasen, Budget-Vorschläge, Rollen-Check («nichts vergessen») |
| `ms-02-brand` | **BRAND (Veto)** | jeder Kundentext gegen Brand Essence und Lebensmittelrecht; `scripts/manuka_check.py` |
| `ms-03-research` | RESEARCH | Konkurrenz CH, Preise pro 100 g, Suchnachfrage, Kundenfragen, Saisonkalender |
| `ms-04-tech` | TECH | Shopify (nur lesen), Ladezeit, Tracking, Pixel, Consent (revDSG), JSON-LD, 404, Merchant Center |
| `ms-05-cro` | CRO | Produktseiten, Checkout-Abbruch (2 von 3), Popup WELCOME5, Vertrauen, Warenkorbwert |
| `ms-06-seo` | SEO | Seite-2-Begriffe, Meta-Daten, Kollektions-/Produkttexte, Ratgeber, interne Links |
| `ms-07-ads` | ADS | Google Search, Shopping/PMax, Meta; ROAS-Steuerung (Break-even ~2, Ziel 3) |
| `ms-08-crm` | CRM | Automationen, Newsletter (max. 1/Monat), Segmente, Bewertungen, Dankeskarte |
| `ms-09-content-social` | CONTENT/SOCIAL | Instagram/Facebook-Plan, Reels, Captions, Drehlisten, Video-Wiederverwendung |
| `ms-10-local` | LOCAL | Google Business Profile, Märkte Region Basel, Bewertungen, Apotheken, Firmengeschenke |
| `ms-11-analytics` | ANALYTICS | Monatsbericht gegen Nov 2026, Conversion nur CH, Attribution, ROAS je Kanal |

## So arbeiten die Agenten zusammen
1. **Monatsanfang:** `ms-11-analytics` (Bericht) → `ms-01-strategy` (Plan mit Top-5, Rollen-Check, Freigaben) → Pamina/Miguel holen Freigaben bei Mark und Adele.
2. **Pro Aufgabe:** die Hauptsession ruft den zuständigen Agenten auf, gibt ihm das Ergebnis der Vorgänger mit (z. B. Research → SEO → CRO) und setzt das Ergebnis zusammen. Agenten schreiben keine Inhalte anderer Rollen.
3. **Typische Ketten:**
   - Produktseite/Website-Text: `ms-03-research` → `ms-06-seo` → `ms-05-cro` → `ms-02-brand`
   - Kampagne: `ms-03-research` → `ms-07-ads` (+ `ms-09-content-social` für Videos, `ms-04-tech` für Tracking) → `ms-02-brand`
   - E-Mail/Newsletter: `ms-08-crm` → `ms-02-brand`
   - Social-Woche: `ms-09-content-social` → `ms-02-brand`; Märkte zusätzlich `ms-10-local`
   - Technik-Audit: `ms-04-tech` → `ms-06-seo`
4. **Qualität doppelt:** `ms-02-brand` (inhaltlich, Veto) **und** `python3 scripts/manuka_check.py <datei>` (deterministisch). Ein Kundentext wird erst ausgegeben, wenn der Check ohne `FAIL` läuft und Brand «OK» sagt. Was nicht gelaufen ist, wird nicht als bestanden gemeldet.
5. **Ablage:** Entwürfe in `manuka/entwuerfe/`, Berichte und Pläne in `manuka/berichte/`, interne Zahlen in `manuka/private/`.

## Harte Regeln (alle Agenten)
1. **Shopify und alle Plattformen nur lesen.** Nichts ändern, anlegen, löschen, veröffentlichen, versenden oder Budgets starten ohne Freigabe **pro Massnahme**. Die Agenten haben bewusst nur Lese-Tools.
2. **Layout und Design der Website bleiben unverändert.**
3. **Recht:** keine Heil-/Wirkungsversprechen (LIV Anhang 14, auch Halstäfeli, auch Bilder), MGO nur als Laborwert, «unreine Haut» statt «Akne», kein «nachhaltig», Marketing-Mails nur mit Einwilligung.
4. **Wahr verkaufen:** echte Fristen und echte Knappheit ja; Fake-Timer, erfundene Bestände, Streichpreise ohne Vorpreis, geschönte Bewertungen nie. Nie «nur bei uns», nie «jede Charge geprüft», Bestseller ist 265+.
5. **Sprache:** Kundentexte Deutsch, Schweizer Schreibweise («ss»), CHF 49.00, «Sie», E-Mails «Grüezi [Vorname]». Im Chat in der Sprache der Person.
6. **Nichts erfinden.** Im Zweifel `RÜCKFRAGE:`. Was 4.–17.12.2026 umgesetzt wurde, ist undokumentiert – vorher nachfragen.
7. Die nächste Phase (0 Markenessenz → 1 Audit → 2 Quick Wins → 3 Traffic/SEO/Ads → 4 Skalierung) startet erst nach Freigabe.

## Befehle
- `python3 scripts/manuka_check.py <datei> [...]` oder `echo "Text" | python3 scripts/manuka_check.py -` – Regelcheck für Kundentexte
- `python3 scripts/validate_repo.py` und `bash tests/run_tests.sh` – Selbsttest (prüft auch die 11 Manuka-Agenten)

## Bewusst (noch) nicht
Kein eigener PR- oder Influencer-Agent: lohnt sich erst, wenn die Grundlagen konvertieren. `ms-01-strategy` prüft das im Rollen-Check.
