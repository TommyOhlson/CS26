# VirusTotal Hash Lookup – File Reputation Checker

## Beskrivning

Ett Pythonbaserat verktyg som använder VirusTotal API v3 för att kontrollera om en filhash är känd eller har flaggats som skadlig av olika antivirusmotorer.

Skriptet tar emot en SHA-256-hash, skickar en HTTP GET-förfrågan till VirusTotal och presenterar analysresultatet direkt i terminalen.

Syftet är att demonstrera hashbaserad hotanalys och hur externa threat intelligence-tjänster kan användas i säkerhetsarbete.

## Funktioner

- Hämtar API-nyckeln från miljövariabeln `VT_API_KEY`.
- Tar emot SHA-256 via kommandoradsargument eller användarinmatning.
- Validerar att hashvärdet består av exakt 64 hexadecimala tecken.
- Använder VirusTotal API v3.
- Hämtar statistik från olika antivirusmotorer.
- Redovisar antal detektioner, misstänkta resultat och ej upptäckta filer.
- Hanterar vanliga HTTP-fel och anslutningsproblem.
- Länkar direkt till filens rapport hos VirusTotal.

## Tekniker och verktyg

- **Python 3** – programmering och automatisering.
- **Requests** – HTTP-kommunikation med API.
- **Regex (re)** – validering av SHA-256-format.
- **os** – hämtning av miljövariabler.
- **sys** – hantering av kommandoradsargument.
- **JSON** – bearbetning av API-svar.
- **VirusTotal API v3** – extern threat intelligence.

## Installation

Installera beroendet:

```bash
pip install requests
```

## Konfiguration

Skriptet kräver en VirusTotal API-nyckel.

Ange nyckeln som en miljövariabel.

**Windows PowerShell:**

```powershell
$env:VT_API_KEY="DIN_API_NYCKEL"
```

**Linux / Git Bash:**

```bash
export VT_API_KEY="DIN_API_NYCKEL"
```

API-nyckeln läses automatiskt av skriptet och behöver inte skrivas in direkt i koden.

## Användning

**Alternativ 1 – Ange hash som argument:**

```bash
python vt-lookup.py <SHA256_HASH>
```

**Alternativ 2 – Ange hash interaktivt:**

```bash
python vt-lookup.py
```

Därefter efterfrågar programmet en SHA-256-hash.

## Resultat

Skriptet presenterar följande statistik från VirusTotal:

| Resultat | Betydelse |
|---|---|
| Malicious | Antivirusmotorer som flaggat filen som skadlig. |
| Suspicious | Antivirusmotorer som flaggat filen som misstänkt. |
| Undetected | Motorer som inte har upptäckt något hot. |
| Harmless | Motorer som bedömt filen som ofarlig. |
| Timeout | Motorer som inte svarat inom tidsgränsen. |
| Failure | Analysmotorer där analysen misslyckats. |

## Felhantering

Skriptet hanterar bland annat:

- Ogiltig SHA-256-hash.
- Saknad eller felaktig API-nyckel.
- Nekad API-åtkomst.
- Uppnådd API-gräns (HTTP 429).
- Hash som saknas i VirusTotals databas.
- Timeout och anslutningsproblem.
- Felaktiga eller oväntade JSON-svar.

## Säkerhet och begränsningar

API-nyckeln lagras som en miljövariabel och ska inte hårdkodas eller publiceras i GitHub.

VirusTotals resultat är en indikation på filens rykte och ska inte betraktas som ett definitivt bevis på att en fil är säker eller skadlig.

En fil som saknas i databasen har inte automatiskt bedömts som ofarlig.

## Projektets syfte

Övningen demonstrerar praktisk användning av API:er, hashfunktioner, HTTP-kommunikation och extern threat intelligence.

Funktionaliteten motsvarar ett vanligt arbetsmoment inom SOC och incidenthantering, där filhashar används för att undersöka misstänkta filer och komplettera den egna säkerhetstelemetrin.