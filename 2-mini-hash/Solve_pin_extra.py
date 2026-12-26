
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
SSM PIN2 - Hash Solver

Detta skript försöker hitta en sexsiffrig PIN-kod genom
att testa alla möjliga kombinationer.

Hashkedjan som används i utmaningen är:

    SHA1(MD5(PIN))

Observera att variabelnamnen i webbplatsens JavaScript
är omkastade. Den faktiska ordningen är MD5 följt av SHA1.
"""

import hashlib
import time
from itertools import product


# Målhashen som hämtats från SSM-PIN2.
# Skriptet jämför varje beräknad hash med detta värde.
TARGET_HASH = "724fbb027396e86ab68c116ad40fb9b6ebba09fb"


def calculate_hash(pin):
    """
    Beräknar SHA1(MD5(PIN)) på samma sätt som CryptoJS.

    MD5-resultatet konverteras till råa bytes innan
    det skickas vidare till SHA-1.
    """

    # Steg 1: Beräkna MD5 av PIN-koden.
    md5_hash = hashlib.md5(pin.encode("utf-8")).digest()

    # Steg 2: Beräkna SHA-1 av MD5-resultatets råa bytes.
    sha1_hash = hashlib.sha1(md5_hash).hexdigest()

    return sha1_hash


def solve_pin():
    """
    Testar alla möjliga sexsiffriga PIN-koder.

    product() genererar kombinationer av siffrorna 0–9.
    repeat=6 innebär att varje PIN-kod består av sex siffror.

    Genom att använda strängar bevaras inledande nollor,
    exempelvis 000123.
    """

    # Starttid används för att mäta hur lång sökningen tar.
    start_time = time.time()

    # Räknare för antalet testade PIN-koder.
    attempts = 0

    # Generera samtliga kombinationer från 000000 till 999999.
    for digits in product("0123456789", repeat=6):

        # Slå ihop de sex siffrorna till en PIN-sträng.
        pin = "".join(digits)

        # Räkna upp antalet testade kombinationer.
        attempts += 1

        # Beräkna hashkedjan för den aktuella PIN-koden.
        result = calculate_hash(pin)

        # Jämför den beräknade hashen med målhashen.
        if result == TARGET_HASH:

            # Beräkna hur lång tid sökningen tog.
            elapsed_time = time.time() - start_time

            print("\n[+] PIN hittad!")
            print(f"[+] PIN-kod: {pin}")
            print(f"[+] Antal försök: {attempts}")
            print(f"[+] Tid: {elapsed_time:.2f} sekunder")

            # Avsluta funktionen när rätt PIN hittats.
            return pin

        # Visa sökförloppet var 100 000:e försök.
        if attempts % 100000 == 0:
            print(f"Testat {attempts:,} PIN-koder...")

    # Om loopen avslutas utan träff hittades ingen matchning.
    elapsed_time = time.time() - start_time

    print("\n[-] Ingen PIN-kod hittades.")
    print(f"[-] Antal försök: {attempts}")
    print(f"[-] Tid: {elapsed_time:.2f} sekunder")

    return None
# Diagnostiskt test av hashkedjan
test_pin = "000000"

md5_result = hashlib.md5(test_pin.encode("utf-8")).hexdigest()
sha1_result = hashlib.sha1(md5_result.encode("utf-8")).hexdigest()

print("\n--- Diagnostiskt test ---")
print("Test-PIN:", test_pin)
print("MD5:", md5_result)
print("SHA1:", sha1_result)
print("Målhash:", TARGET_HASH)

# Starta programmet när filen körs direkt.
# Detta gör att funktionerna inte körs automatiskt
# om skriptet importeras från ett annat Python-program.
if __name__ == "__main__":
    solve_pin()
