import platform
import hashlib
import time
from pathlib import Path

# Kontrollera operativsystem
system = platform.system()

if system == "Windows":
    print("[---] Windows upptäckt. Scriptet fortsätter...")
elif system == "Linux":
    print("[!!!] Linux upptäckt. Detta script är avsett för Windows.")
    exit()
elif system == "Darwin":
    print("[!!!] macOS upptäckt. Detta script är avsett för Windows.")
    exit()
else:
    print(f"[!!!] Okänt operativsystem ({system}). Avbryter.")
    exit()


# Skapa EICAR-testsignaturen
eicar_str = (
    r"X5O!P%@AP[4\PZX54(P^)7CC)7}$"
    r"EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"
)

# Beräkna SHA-256
sha256_hash = hashlib.sha256(eicar_str.encode("utf-8")).hexdigest()

print(f"[*] EICAR SHA-256: {sha256_hash}")
print(f"[*] VirusTotal: https://www.virustotal.com/gui/file/{sha256_hash}")


# Ange filens sökväg
filnamn = Path.home() / "Desktop" / "AV-TEST-NOT-DANGEROUS.txt"

# Skapa testfilen
try:
    with open(filnamn, "w", encoding="ascii") as f:
        f.write(eicar_str)

    print(f"[+++] Fil skapad: {filnamn}")

except Exception as e:
    print(f"[!!!] Kunde inte skapa filen: {e}")


# Vänta på antivirusets respons
print("[...] Väntar 3 sekunder på AV/EDR...")
time.sleep(3)


# Kontrollera om filen finns kvar
try:
    with open(filnamn, "r", encoding="ascii") as f:
        fil_innehall = f.read()

    if fil_innehall == eicar_str:
        print("[!!!] Filen finns kvar!")
        print("[!!!] Antivirus har inte tagit bort testfilen.")
    else:
        print("[!!!] Filens innehåll har förändrats.")

except FileNotFoundError:
    print("[+++] Filen finns inte längre.")
    print("[+++] Antivirus kan ha tagit bort eller satt filen i karantän.")

except PermissionError:
    print("[!!!] Åtkomst nekad. Filen kan vara blockerad av antivirus.")

except Exception as e:
    print("[!!!] Filen kunde inte läsas!")
    print("[!!!] AV har tagit bort/karantänat filen.")
    print("[---] Din AV/EDR-lösning är helt fungerande och skyddar mot kända virus-signaturer.")

print("[---] AV/EDR-testet är klart.")
