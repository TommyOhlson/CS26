# SafeHash

## Beskrivning

Ett Pythonbaserat verktyg som genererar slumpmässiga numeriska lösenord och beräknar deras MD5-hashvärden.

Programmet genererar fem lösenord med en fast längd på elva siffror. Endast hashvärdena skrivs ut i terminalen.

Syftet är att demonstrera hur lösenord kan omvandlas till hashvärden och hur hashfunktioner används inom informationssäkerhet.

## Funktioner

- Genererar slumpmässiga numeriska lösenord.
- Använder `secrets` för slumpmässig generering.
- Beräknar MD5-hashvärden med Pythons `hashlib`.
- Skriver ut hashvärden i hexadecimal form.
- Har konfigurerbara parametrar för lösenordslängd och antal lösenord.

## Tekniker och verktyg

- **Python 3** – programmering.
- **secrets** – kryptografiskt säker slumpmässig generering.
- **hashlib** – beräkning av hashvärden.
- **MD5** – hashfunktion som används i utbildningssyfte.

## Konfiguration

Två konstanter styr programmets generering:

```python
PWD_LGT = 11
NO_PASS = 5
```

| Parameter | Betydelse                                    |
| --------- | -------------------------------------------- |
| `PWD_LGT` | Antal siffror i varje genererat lösenord.    |
| `NO_PASS` | Antal lösenord och hashvärden som genereras. |

## Användning

Kör programmet:

```bash
python safe_hash.py
```

Programmet genererar fem slumpmässiga lösenord med elva siffror vardera och skriver ut motsvarande MD5-hashvärden.

Varje hashvärde består av 32 hexadecimala tecken.

## Exempel på resultat

```text
e10adc3949ba59abbe56e057f20f883e
5f4dcc3b5aa765d61d8327deb882cf99
...
```

*Exempelvärdena ovan är illustrativa och inte programmets faktiska utdata.*

## Säkerhet och begränsningar

MD5 är en kryptografiskt föråldrad hashfunktion och ska inte användas för lösenordslagring eller säkerhetskritiska tillämpningar.

Programmet är avsiktligt konstruerat för utbildningsändamål och demonstrerar en osäker metod för lösenordshantering.

För verkliga system bör dedikerade lösenordshashfunktioner som Argon2id, bcrypt eller scrypt användas.

## Projektets syfte

Övningen demonstrerar sambandet mellan lösenord, slumpmässig generering och hashfunktioner.

Hashvärdena kan användas som testdata i nästa steg, exempelvis för att undersöka lösenordsåterställning med Hashcat och maskbaserade attacker.

![PWNED!](pwned.png)





