# CS26 – Övning 1

# SYSTEMINFO – Linux System Information Script

**Författare:** Tommy Olsson
**Utbildning:** CS26 – Frans Schartaus Handelsinstitut
**Senast uppdaterad:** 2026-12-08
**Språk:** Bash

## 1. Beskrivning

Detta Bash-script samlar och presenterar grundläggande systeminformation från en Linux-dator. Syftet är att ge användaren en snabb överblick över datorns hårdvara, operativsystem, nätverkskonfiguration, minnesanvändning och aktiva processer.

Scriptet använder flera vanliga Linuxkommandon och kombinerar dem med enklare Bash-logik för att skapa en lättläst systemrapport.

Om verktyget `inxi` saknas erbjuds användaren möjligheten att installera det automatiskt via APT.

## 2. Funktioner

Scriptet presenterar följande information:

| Funktion               | Beskrivning                                                          |
| ---------------------- | -------------------------------------------------------------------- |
| Aktiva shell-användare | Visar användarkonton vars standardshell slutar på `sh`.              |
| Systeminformation      | Visar kernel, systemarkitektur och annan information med `uname -a`. |
| CPU                    | Hämtar processormodell med `lscpu`.                                  |
| RAM                    | Visar använt och totalt minne med `free -h`.                         |
| Hårdvara               | Hämtar detaljerad hårdvaruinformation med `inxi -F`.                 |
| Hostname               | Visar datorns värdnamn och systeminformation med `hostnamectl`.      |
| Nätverk                | Visar nätverksinterface och IP-adresser med `ip -br address`.        |
| Diskutrymme            | Visar filsystemens användning med `df -h`.                           |
| CPU-processer          | Visar processer sorterade efter CPU-användning med `top`.            |
| Systemets drifttid     | Visar hur länge datorn varit igång med `uptime`.                     |
| Inloggade användare    | Visar aktiva användare och deras sessioner med `w`.                  |
| RAM-processer          | Visar de tio processer som använder mest minne med `ps`.             |
| Misslyckade tjänster   | Visar systemd-tjänster som har misslyckats med `systemctl --failed`. |
| Sudo-gruppen           | Visar medlemmarna i gruppen `sudo`.                                  |
| Aktuell katalog        | Visar var användaren befinner sig med `pwd`.                         |
| Kataloginnehåll        | Visar filer och kataloger, inklusive dolda filer, med `ls -la`.      |

## 3. Kommandon och tekniker

Scriptet demonstrerar flera viktiga Bash- och Linuxfunktioner:

- **Pipelines (`|`)** – skickar resultatet från ett kommando vidare till nästa.
- **Grep** – filtrerar text baserat på mönster.
- **Sed** – bearbetar och ersätter text.
- **Awk** – extraherar och formaterar information.
- **If-satser** – kontrollerar om ett program är installerat.
- **Read** – tar emot användarinput.
- **Command -v** – kontrollerar om ett kommando finns tillgängligt.
- **Sudo** – används för administrativa åtgärder.
- **Omdirigering (`>/dev/null 2>&1`)** – döljer både standardutdata och felmeddelanden.

## 4. Installation och körning

Scriptet är avsett för Debian-baserade Linuxdistributioner, exempelvis Debian och Ubuntu.

### Gör scriptet körbart

```bash
chmod +x Linuxscript_1.sh
```

### Kör scriptet

```bash
./Linuxscript_1.sh 
```zsh
bash Linuxscript_1.sh  
```

Om `inxi` saknas får användaren frågan om verktyget ska installeras. Installationen kräver sudo-behörighet och internetanslutning.

## 5. Beroenden

Scriptet använder standardverktyg som normalt finns i Linux:

- Bash
- GNU Coreutils
- grep
- sed
- awk
- procps
- util-linux
- systemd
- iproute2

Dessutom används `inxi`, som installeras automatiskt om användaren godkänner det.

## 6. Syfte med övningen

Övningen demonstrerar praktisk användning av Linuxkommandon, Bash-scriptning, textbearbetning, pipelines, villkorssatser och enklare automatisering.

Den visar hur flera mindre kommandon kan kombineras till ett användbart verktyg för systeminventering och grundläggande felsökning.

## 7. Har egna implementeringar tagna från linPeas

- SUID-filer: Identifierar program som kan köras med filägarens rättigheter. Ger en möjlighet till privilege escalation.
- Kollar om användaren har skrivbehörighet till känsliga systemfiler eller kataloger.

## 8. Begränsningar och säkerhet

- Scriptet är anpassat för Debian-baserade distributioner.
- Installation av `inxi` kräver administratörsbehörighet.
- Resultatet från vissa kommandon kan variera mellan Linuxdistributioner.
- Information om användare och processer kan vara begränsad av aktuella behörigheter.

**Observera:** Scriptet gör ingen automatisk säkerhetsanalys. Det presenterar systeminformation som kan användas som underlag för vidare felsökning och inventering. Avsett som inlämning till kursen Applied Script på Frans Schartau. 



