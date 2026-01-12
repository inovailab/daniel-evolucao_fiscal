import requests
from requests.auth import HTTPBasicAuth
import json

TOTVS_API_BASE = "http://192.168.18.9:8051/api/mov/v1"
TOTVS_API_USER = "INTEGRA_INOVAI"
TOTVS_API_PWD = "INOVAI.LAB"
totvs_auth = HTTPBasicAuth(TOTVS_API_USER, TOTVS_API_PWD)

endpoints = [
    "AccountPayableDocuments",
    "AccountPayableDocument",
    "FinancialAccountPayableDocuments"
]

print(f"Testing top candidates at {TOTVS_API_BASE}...")
for ep in endpoints:
    url = f"{TOTVS_API_BASE}/{ep}"
    try:
        r = requests.get(url, auth=totvs_auth, params={"pageSize": 1}, timeout=5)
        print(f"{ep}: {r.status_code}")
        if r.status_code == 200:
            print("SUCCESS!")
    except Exception as e:
        print(f"{ep}: Error {e}")
