import requests

# NVD API URL (latest CVEs)
url = "https://services.nvd.nist.gov/rest/json/cves/2.0?resultsPerPage=10"

try:
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()

    vulnerabilities = data.get("vulnerabilities", [])

    print(f"{'CVE ID':<20} {'Published Date':<25} {'CVSS Score'}")
    print("-" * 60)

    for item in vulnerabilities:
        cve = item.get("cve", {})

        cve_id = cve.get("id", "N/A")
        published_date = cve.get("published", "N/A")

        # Try to get CVSS v3.1 score
        metrics = cve.get("metrics", {})
        cvss_score = "N/A"

        if "cvssMetricV31" in metrics:
            cvss_score = metrics["cvssMetricV31"][0]["cvssData"]["baseScore"]
        elif "cvssMetricV30" in metrics:
            cvss_score = metrics["cvssMetricV30"][0]["cvssData"]["baseScore"]
        elif "cvssMetricV2" in metrics:
            cvss_score = metrics["cvssMetricV2"][0]["cvssData"]["baseScore"]

        print(f"{cve_id:<20} {published_date:<25} {cvss_score}")

except requests.exceptions.RequestException as e:
    print("Error fetching data:", e)