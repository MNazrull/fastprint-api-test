import requests
import hashlib
from datetime import datetime

FASTPRINT_URL = "https://recruitment.fastprint.co.id/tes/api_tes_programmer"
USERNAME = "tesprogrammer270126C00"


def get_password():
    today = datetime.now().strftime("%d-%m-%y")
    raw = f"bisacoding-{today}"
    return hashlib.md5(raw.encode()).hexdigest()


def fetch_produk_api():
    password = get_password()

    response = requests.post(
        FASTPRINT_URL,
        auth=(USERNAME, password),
        timeout=10
    )

    response.raise_for_status()
    return response.json()
