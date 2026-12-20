# AV/EDR Detection Test – EICAR

## Beskrivning
Ett Pythonbaserat test för att undersöka hur en lokal antivirus- eller EDR-lösning reagerar på EICAR-teststrängen.

Skriptet skapar en ofarlig testfil, väntar på antivirusets respons och kontrollerar därefter om filen fortfarande finns kvar och går att läsa.

Syftet är att demonstrera och utvärdera grundläggande endpoint-skydd.

## Funktioner

- Skapar en EICAR-testfil på användarens skrivbord.
- Väntar på antivirusets eller EDR-lösningens respons.
- Kontrollerar om filen finns kvar.
- Kontrollerar om filens innehåll har förändrats.
- Hanterar olika fel, exempelvis nekad åtkomst eller borttagen fil.
- Visar en länk till VirusTotal för hashbaserad kontroll.

## Tekniker

- Python 3
- `pathlib` – hantering av filsökvägar.
- `time` – väntetid för AV/EDR-respons.
- `hashlib` – SHA-256-hashning.
- `VirusTotal` – extern kontroll av filhash.

## Testförfarande

1. Skriptet skapar filen `AV-TEST-NOT-DANGEROUS.txt`.
2. EICAR-teststrängen skrivs till filen.
3. Skriptet väntar tre sekunder.
4. Filen öppnas och kontrolleras.
5. Resultatet presenteras i terminalen.

## Tolkning av resultat

| Resultat | Möjlig innebörd |
|---|---|
| Filen finns kvar | AV/EDR har inte blockerat eller tagit bort filen under testet. |
| Filen saknas | AV/EDR kan ha tagit bort eller satt filen i karantän. |
| Åtkomst nekad | AV/EDR kan ha blockerat åtkomsten. |
| Innehållet har förändrats | Filen har modifierats eller skrivits felaktigt. |

## Säkerhet och begränsningar

EICAR är en standardiserad teststräng som används för att kontrollera antivirusfunktioner. Den är inte ett verkligt virus.

Testet ger en indikation på hur endpoint-skyddet reagerar, men bevisar inte att en AV/EDR-lösning är fullt fungerande.

Resultatet påverkas bland annat av antivirusets konfiguration, realtidsskydd och hur snabbt det reagerar.

## Projektets syfte

Övningen demonstrerar praktisk förståelse för endpoint security, antivirusdetektion, filhantering och grundläggande säkerhetstestning.