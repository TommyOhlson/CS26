
#!/usr/bin/env python3

# --------------------------------------------------
# VIRUSTOTAL HASH LOOKUP
# --------------------------------------------------

import requests
import os
import re
import sys


# --------------------------------------------------
# STEG 1: HÄMTA API-NYCKEL
# --------------------------------------------------

# Läser API-nyckeln från en miljövariabel.
api_key = os.getenv("VT_API_KEY")

if not api_key:
    print("[!!!] VirusTotal API-nyckel saknas!")
    print("[!!!] Ange miljövariabeln VT_API_KEY.")
    raise SystemExit(1)


# --------------------------------------------------
# STEG 2: TA EMOT SHA-256 HASH
# --------------------------------------------------

# Hashen kan anges som argument eller via användarinmatning.

if len(sys.argv) > 1:
    sha256_hash = sys.argv[1].strip()
else:
    sha256_hash = input("Ange SHA-256 hash: ").strip()


# Kontrollera att hashens format är korrekt.
# SHA-256 består av exakt 64 hexadecimala tecken.

if not re.fullmatch(r"[a-fA-F0-9]{64}", sha256_hash):
    print("[!!!] Ogiltig SHA-256 hash!")
    print("[!!!] Hashen måste innehålla exakt 64 hexadecimala tecken.")
    raise SystemExit(1)


# --------------------------------------------------
# STEG 3: SKAPA API-ANROP
# --------------------------------------------------

# VirusTotal API v3 endpoint.
url = f"https://www.virustotal.com/api/v3/files/{sha256_hash}"

# API-nyckeln skickas i HTTP-headern.
headers = {
    "x-apikey": api_key,
    "accept": "application/json"
}


# --------------------------------------------------
# STEG 4: SKICKA HTTP GET-FÖRFRÅGAN
# --------------------------------------------------

print("\n[*] Kontaktar VirusTotal...")
print(f"[*] SHA-256: {sha256_hash}")

try:

    response = requests.get(
        url,
        headers=headers,
        timeout=30
    )

    # --------------------------------------------------
    # STEG 5: HANTERA HTTP-STATUSKODER
    # --------------------------------------------------

    if response.status_code == 200:

        print("[+++] Rapport hittades hos VirusTotal!")

        # Omvandlar JSON-svaret till Python-data.
        data = response.json()

        # Hämtar information om filens analys.
        attributes = data["data"]["attributes"]

        # Hämtar statistik från antivirusmotorerna.
        stats = attributes.get("last_analysis_stats", {})

        malicious = stats.get("malicious", 0)
        suspicious = stats.get("suspicious", 0)
        undetected = stats.get("undetected", 0)
        harmless = stats.get("harmless", 0)
        timeout = stats.get("timeout", 0)
        failure = stats.get("failure", 0)

        # --------------------------------------------------
        # STEG 6: PRESENTERA RESULTATET
        # --------------------------------------------------

        print("\n========== VIRUSTOTAL RESULTAT ==========")

        print(f"SHA-256:     {sha256_hash}")
        print(f"Skadlig:     {malicious}")
        print(f"Misstänkt:   {suspicious}")
        print(f"Ej upptäckt: {undetected}")
        print(f"Ofarlig:     {harmless}")
        print(f"Timeout:     {timeout}")
        print(f"Fel:         {failure}")

        print("=========================================")

        # Sammanfattande bedömning.
        if malicious > 0:
            print("[!!!] VARNING: Filen har flaggats som skadlig!")

        elif suspicious > 0:
            print("[!] Filen har flaggats som misstänkt.")

        else:
            print("[+++] Inga skadliga detektioner rapporterade.")

        print(
            "\n[*] Rapport: "
            f"https://www.virustotal.com/gui/file/{sha256_hash}"
        )

    elif response.status_code == 404:

        print("[!] Hashen finns inte i VirusTotals databas.")

    elif response.status_code == 401:

        print("[!!!] Ogiltig eller saknad API-nyckel.")

    elif response.status_code == 403:

        print("[!!!] Åtkomst nekad. Kontrollera API-behörigheten.")

    elif response.status_code == 429:

        print("[!!!] API-gränsen har nåtts.")
        print("[!!!] Vänta innan du gör ett nytt anrop.")

    else:

        print(f"[!!!] HTTP-fel: {response.status_code}")
        print(response.text[:500])

except requests.exceptions.Timeout:

    print("[!!!] Anropet tog för lång tid.")

except requests.exceptions.ConnectionError:

    print("[!!!] Kunde inte ansluta till VirusTotal.")

except requests.exceptions.RequestException as error:

    print(f"[!!!] Kommunikationsfel: {error}")

except (ValueError, KeyError, TypeError):

    print("[!!!] Kunde inte tolka VirusTotals JSON-svar.")


# --------------------------------------------------
# STEG 7: AVSLUTA
# --------------------------------------------------

print("\n[---] VirusTotal Hash Lookup avslutat.")
