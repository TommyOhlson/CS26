#!/usr/bin/env python3
import requests
import csv
import html
import webbrowser
from datetime import date, timedelta
from pathlib import Path

DAYS = 3
URL = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"


def main():
    idag = date.today()
    startdatum = idag - timedelta(days=DAYS - 1)

    response = requests.get(URL, timeout=30)
    response.raise_for_status()
    data = response.json()

    rows = []
    for vuln in data.get("vulnerabilities", []):
        date_str = vuln.get("dateAdded", "")
        try:
            added = date.fromisoformat(date_str)
        except ValueError:
            continue
        if startdatum <= added <= idag:
            rows.append({
                "CVE": vuln.get("cveID", ""),
                "Vendor": vuln.get("vendorProject", ""),
                "Product": vuln.get("product", ""),
                "Vulnerability": vuln.get("vulnerabilityName", ""),
                "DateAdded": vuln.get("dateAdded", ""),
                "DueDate": vuln.get("dueDate", ""),
                "RansomwareUse": vuln.get("knownRansomwareCampaignUse", ""),
            })

    # Skriv CSV
    csv_path = Path("kev_report.csv")
    headers = ["CVE", "Vendor", "Product", "Vulnerability", "DateAdded", "DueDate", "RansomwareUse"]
    with csv_path.open("w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)

    # Skapa HTML-rapport
    html_path = Path("kev_report.html")
    table_rows = ""
    for r in rows:
        table_rows += "<tr>" + "".join(f"<td>{html.escape(str(r[h]))}</td>" for h in headers) + "</tr>\n"
    if not rows:
        table_rows = f'<tr><td colspan="{len(headers)}">Inga sårbarheter hittades för perioden.</td></tr>\n'

    header_html = "".join(f"<th>{html.escape(h)}</th>" for h in headers)
    page = f"""<!doctype html>
<html lang="sv">
<head>
  <meta charset="utf-8">
  <title>CISA KEV-rapport</title>
  <style>
    body {{ font-family: Arial, sans-serif; margin: 24px; }}
    table {{ border-collapse: collapse; width: 100%; }}
    th, td {{ border: 1px solid #ccc; padding: 8px; text-align: left; vertical-align: top; }}
    th {{ background: #f4f4f4; }}
    .meta {{ color: #555; margin-bottom: 16px; }}
  </style>
</head>
<body>
  <h1>CISA KEV-rapport</h1>
  <p class="meta">Period: {startdatum} till {idag} ({DAYS} dagar). Antal: {len(rows)}.</p>
  <p class="meta">Källa: <a href="{URL}">CISA Known Exploited Vulnerabilities</a></p>
  <table>
    <thead><tr>{header_html}</tr></thead>
    <tbody>
      {table_rows}
    </tbody>
  </table>
</body>
</html>"""

    html_path.write_text(page, encoding="utf-8")

    print(f"CSV-fil skapad: {csv_path.resolve()}")
    print(f"HTML-rapport skapad: {html_path.resolve()}")
    print(f"{len(rows)} sårbarhet(er) från {startdatum} till {idag}.")

    # Öppnar rapporten i din standardwebbläsare
    webbrowser.open(html_path.resolve().as_uri())


if __name__ == "__main__":
    main()