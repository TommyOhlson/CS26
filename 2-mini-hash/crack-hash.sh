#!/bin/bash

# Enkelt script för MD5-hashcracking med hashcat
# Användning: ./crack-hash.sh [HASH_FILE] [MASK]

# ==============================
# Standardinställningar
# ==============================

# 1: Sökväg till fil med hashes
HASH_FILE="${1:-mina_hashar.txt}"

# 2: Mask att använda (standard: 5 siffror)
MASK="${2:-?d?d?d?d?d}"

# 0 = MD5 hash mode
HASH_TYPE="0"

# 3 = Mask attack
ATTACK_MODE="3"

# ==============================
# Kontrollera hashcat
# ==============================

if ! command -v hashcat &> /dev/null; then
    echo "[ERROR] Hashcat är inte installerat!"
    echo "Installera med: sudo apt install hashcat"
    exit 1
fi

# ==============================
# Kontrollera hashfilen
# ==============================

if [ ! -f "$HASH_FILE" ]; then
    echo "[ERROR] Hashfilen '$HASH_FILE' finns inte!"
    exit 1
fi

# ==============================
# Startinformation
# ==============================

echo "=================================="
echo "    Hashcat MD5 Cracker"
echo "=================================="

hashcat --version

echo "[*] Hashfil: $HASH_FILE"
echo "[*] Mask: $MASK"
echo "[*] Hash-typ: MD5"
echo "[*] Attack mode: Mask attack"

echo "=================================="
echo "[*] Startar Hashcat..."
echo "=================================="

# ==============================
# Kör Hashcat
# ==============================

hashcat -m "$HASH_TYPE" \
        -a "$ATTACK_MODE" \
        "$HASH_FILE" \
        "$MASK" \
        -w 3

STATUS=$?

# ==============================
# Visa resultat
# ==============================

echo "=================================="

if [ "$STATUS" -eq 0 ]; then
    echo "[+] Hashcat slutfördes!"
elif [ "$STATUS" -eq 1 ]; then
    echo "[!] Inga lösenord hittades."
else
    echo "[ERROR] Hashcat avslutades med kod: $STATUS"
    exit "$STATUS"
fi

echo "=================================="
echo "[*] Knäckta lösenord:"
echo "=================================="

hashcat -m "$HASH_TYPE" "$HASH_FILE" --show

echo "=================================="
echo "[*] Körningen är klar!"
