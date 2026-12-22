# CrackHash

## Beskrivning

Ett Bash-baserat verktyg för att testa lösenordssäkerhet genom att försöka återställa lösenord från MD5-hashvärden med hjälp av Hashcat.

Skriptet använder en så kallad Mask Attack, där Hashcat testar kombinationer enligt ett angivet mönster.

Standardinställningen testar alla kombinationer av fem siffror.

Syftet är att demonstrera hashfunktioner, lösenordssäkerhet och grundläggande tekniker för lösenordsåterställning.

## Funktioner

- Kontrollerar att Hashcat är installerat.
- Kontrollerar att hashfilen finns.
- Tar emot hashfil och mask som argument.
- Använder MD5 (Hash mode 0).
- Använder Mask Attack (Attack mode 3).
- Visar Hashcats version och aktuell konfiguration.
- Rapporterar körningens resultat.
- Visar återställda lösenord med `--show`.

## Tekniker och verktyg

- **Bash** – automatisering och skriptning.
- **Hashcat** – verktyg för lösenordsåterställning.
- **MD5** – hashfunktion.
- **Mask Attack** – testar kombinationer enligt ett definierat mönster.

## Installation

Installera Hashcat på Debian/Ubuntu:

```bash
sudo apt update
sudo apt install hashcat
```

Kontrollera installationen:

```bash
hashcat --version
```

## Användning

Gör skriptet körbart:

```bash
chmod +x crack-hash.sh
```

Kör med standardinställningar:

```bash
./crack-hash.sh
bash crack-hash.sh
``` 

Standardvärden:

- Hashfil: `mina_hashar.txt`
- Mask: `?d?d?d?d?d`
- Hash-typ: MD5

### Ange egen hashfil

```bash
./crack-hash.sh mina_hashar.txt
```

### Ange egen mask

```bash
./crack-hash.sh mina_hashar.txt '?d?d?d?d?d?d'
```

## Hashcats masktecken

| Tecken | Betydelse                        |
| ------ | -------------------------------- |
| `?d`   | Siffror 0–9                      |
| `?l`   | Små bokstäver a–z                |
| `?u`   | Stora bokstäver A–Z              |
| `?s`   | Specialtecken                    |
| `?a`   | Alla vanliga teckenuppsättningar |

Exempel:

```bash
'?d?d?d?d?d'
```

Testar femsiffriga kombinationer.

## Hashcat-inställningar

| Parameter | Betydelse                           |
| --------- | ----------------------------------- |
| `-m 0`    | MD5                                 |
| `-a 3`    | Mask Attack                         |
| `-w 3`    | Arbetsbelastningsprofil 3           |
| `--show`  | Visar tidigare återställda lösenord |

## Resultat

När Hashcat har avslutat försöket presenterar skriptet resultatet och visar eventuella återställda lösenord.

Om inga lösenord hittas rapporteras detta i terminalen.

## Säkerhet och begränsningar

MD5 är en föråldrad och kryptografiskt osäker hashfunktion för lösenordslagring.

Mask Attack är beroende av att lösenordet följer det angivna mönstret. Lösenord som inte matchar masken kommer inte att hittas genom den aktuella körningen.

Testa endast med egna hashvärden eller hashvärden som du har uttryckligt tillstånd att undersöka.

## Projektets syfte

Övningen demonstrerar praktisk förståelse för hashfunktioner, lösenordssäkerhet, Bash-skriptning och verktyg som används vid säkerhetsgranskning och penetrationstestning.

## ![Sceenshot på när den körts i KaliLinux](2-mini-hash/dump.png)
