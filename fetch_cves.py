import requests, sqlite3, time

URL = "https://services.nvd.nist.gov/rest/json/cves/2.0"
START_INDEX = 0
RESULTS = 200

conn = sqlite3.connect("cves.db")
cursor = conn.cursor()

while True:
    params = {
        "startIndex": START_INDEX,
        "resultsPerPage": RESULTS
    }

    response = requests.get(URL, params=params).json()
    vulnerabilities = response.get("vulnerabilities", [])

    if not vulnerabilities:
        break

    for item in vulnerabilities:
        cve = item["cve"]
        cve_id = cve["id"]
        desc = cve["descriptions"][0]["value"]
        pub = cve["published"]
        mod = cve["lastModified"]

        metrics = cve.get("metrics", {})
        v2 = metrics.get("cvssMetricV2", [{}])[0].get("cvssData", {}).get("baseScore")
        v3 = metrics.get("cvssMetricV31", [{}])[0].get("cvssData", {}).get("baseScore")

        cursor.execute("""
        INSERT OR IGNORE INTO cves VALUES (?,?,?,?,?,?)
        """, (cve_id, desc, pub, mod, v2, v3))

    conn.commit()
    START_INDEX += RESULTS
    time.sleep(1)

conn.close()