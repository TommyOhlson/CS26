# Windows Defender Telemetry – Event Log Monitor

## Beskrivning

Ett PowerShell-skript som hämtar och presenterar de senaste säkerhetshändelserna från Windows Defender Operational-loggen.

Skriptet fokuserar på två centrala Event ID:

- **1116** – Windows Defender har upptäckt ett hot.
- **1117** – Windows Defender har vidtagit en åtgärd mot ett upptäckt hot.

Syftet är att undersöka hur Windows Defender registrerar säkerhetshändelser och hur denna information kan användas vid grundläggande EDR-analys.

## Funktioner

- Hämtar de fyra senaste relevanta händelserna.
- Filtrerar på Event ID 1116 och 1117.
- Visar tidpunkt, händelse-ID och meddelande.
- Hanterar situationer där inga relevanta logghändelser hittas.
- Presenterarar resultatet direkt i PowerShell-terminalen.

## Tekniker och verktyg

- **PowerShell** – skriptning och automatisering.
- **Get-WinEvent** – hämtar händelser från Windows Event Log.
- **Windows Defender Operational** – säkerhetslogg från Microsoft Defender Antivirus.
- **Event ID 1116/1117** – detektion och åtgärd.

## Användning

1. Öppna PowerShell.
2. Kör skriptet med tillräckliga rättigheter för att läsa loggen.
3. Granska de senaste händelserna.
4. Jämför resultatet med ett genomfört AV/EDR-test.

Om inga händelser hittas kan du först köra Python-skriptet `av-test.py` för att genomföra ett EICAR-test.

## Händelse-ID

| Event ID | Betydelse |
|---|---|
| 1116 | Hot har upptäckts av Microsoft Defender Antivirus. |
| 1117 | Microsoft Defender Antivirus har vidtagit en åtgärd mot hotet. |

## Projektets syfte

Övningen demonstrerar hur säkerhetstelemetri kan hämtas från Windows, hur antivirusdetektion loggas och hur informationen kan användas för att följa upp säkerhetshändelser.

Detta är ett enkelt exempel på en grundläggande funktion inom Endpoint Detection and Response (EDR).

## Begränsningar

- Skriptet hämtar endast de fyra senaste händelserna med angivna Event ID.
- Det analyserar inte hotets allvarlighetsgrad eller gör någon automatisk korrelation.
- Händelsernas tillgänglighet beror på Windows Defender-konfigurationen och om relevanta händelser har registrerats.