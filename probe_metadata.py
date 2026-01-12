import requests
from requests.auth import HTTPBasicAuth

TOTVS_API_BASE = "http://192.168.18.9:8051/api/mov/v1"
TOTVS_API_USER = "INTEGRA_INOVAI"
TOTVS_API_PWD = "INOVAI.LAB"
totvs_auth = HTTPBasicAuth(TOTVS_API_USER, TOTVS_API_PWD)

urls_to_test = [
    f"{TOTVS_API_BASE}/$metadata",
    f"{TOTVS_API_BASE}/",
    "http://192.168.18.9:8051/api/framework/v1/services", # Common for listing services
    "http://192.168.18.9:8051/api/v1/docs"
]

print("Testing metadata/discovery endpoints...")
for url in urls_to_test:
    try:
        print(f"Testing: {url}")
        r = requests.get(url, auth=totvs_auth, timeout=5)
        print(f"Status: {r.status_code}")
        if r.status_code == 200:
            print("Response snippet:", r.text[:200])
    except Exception as e:
        print(f"Error: {e}")
