# SSM PIN2 – Hash Solver

## Beskrivning

Detta projekt är en lösning på bonusuppgiften **SSM-PIN2** från Säkerhets-SM.
Lösningen är för Bonus 1: Lös SSM-PIN2 (upprepad hashning och begränsad nyckelrymd) för Övning2 (MD5 Hash Cracker med Hashcat)  till kursen Applied Script inom IT & Cybersäkerhetsspecialist på Frans Schartau.

Uppgiften går ut på att identifiera vilka kryptografiska algoritmer som används på webbplatsen och skriva ett eget Python-skript som kan hitta en sexsiffrig PIN-kod genom att testa möjliga kombinationer.

Syftet är att förstå upprepad hashning, begränsade nyckelrymder och hur olika representationer av hashvärden påverkar resultatet.

## Identifierade algoritmer

Genom att undersöka JavaScript-koden i webbläsarens DevTools identifierades följande algoritmer:

- **MD5** – första hashsteget.
- **SHA-1** – andra hashsteget.

Hashkedjan är:

`SHA1(MD5(PIN))`

En viktig detalj är att MD5-resultatet skickas vidare som råa bytes till SHA-1, inte som en hexadecimal textsträng.

I Python används därför:

- `digest()` för att få MD5-resultatet som bytes.
- `hexdigest()` för att presentera det slutliga SHA-1-resultatet som hexadecimal text.

## Sökmetod

PIN-koden består av sex siffror, vilket ger följande sökutrymme:

- Möjliga siffror: 0–9
- PIN-längd: 6 siffror
- Totalt antal kombinationer: 1 000 000

Skriptet använder Pythons `itertools.product()` för att generera alla möjliga kombinationer från `000000` till `999999`.

Varje kombination hashberäknas och jämförs med målhashen från utmaningen.

Inledande nollor bevaras genom att PIN-koderna hanteras som strängar.

## Användning

Kör skriptet med Python 3:

```bash
python Solve_pin_extra.py
```

Skriptet testar PIN-koderna och skriver ut resultatet när en matchning hittas.

Det visar även antal testade kombinationer och tidsåtgång.

## Resultat och verifiering

Skriptet lyckades identifiera rätt PIN-kod genom att testa det begränsade sökutrymmet.

Resultatet verifierades därefter manuellt på Säkerhets-SM:s webbplats.

## Lärdomar

Arbetet gav praktisk förståelse för:

- Upprepad hashning och hashkedjor.
- MD5 och SHA-1.
- Skillnaden mellan råa bytes och hexadecimala strängar.
- Brute-force mot begränsade nyckelrymder.
- Python-modulerna `hashlib`, `itertools` och `time`.
- Varför korta PIN-koder kan vara sårbara trots flera hashsteg.

## Säkerhetsreflektion

MD5 och SHA-1 är äldre hashfunktioner och bör inte användas för säker lösenordslagring.

För lösenord rekommenderas i stället specialiserade lösenordshashfunktioner som **Argon2id**, **scrypt** eller **bcrypt**, tillsammans med unika salter och lämpliga kostnadsinställningar.

Uppgiften visar också att upprepad snabb hashning inte automatiskt gör korta PIN-koder säkra. Ett begränsat sökutrymme kan fortfarande testas mycket snabbt.
Vilket nedan bild visar. Mitt resultat var att hashen knäcktes på en sekund.

![Resultat från PIN2](python_solve.png)