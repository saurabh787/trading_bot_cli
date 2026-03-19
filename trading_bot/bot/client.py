import os
import time
import hmac
import hashlib
import requests
from urllib.parse import urlencode
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")
BASE_URL = os.getenv("BASE_URL", "https://testnet.binancefuture.com")


def _sign(params: dict) -> str:
    if not API_SECRET:
        raise RuntimeError("API_SECRET not set. Check your .env file.")
    query_string = urlencode(params)
    signature = hmac.new(
        API_SECRET.encode(),
        query_string.encode(),
        hashlib.sha256
    ).hexdigest()
    return signature


def send_signed_request(method: str, endpoint: str, params: dict = None):
    if not API_KEY:
        raise RuntimeError("API_KEY not set. Check your .env file.")
    if not API_SECRET:
        raise RuntimeError("API_SECRET not set. Check your .env file.")

    if params is None:
        params = {}

    params["timestamp"] = int(time.time() * 1000)
    params["signature"] = _sign(params)

    headers = {
        "X-MBX-APIKEY": API_KEY
    }

    url = BASE_URL.rstrip("/") + endpoint

    if method == "POST":
        response = requests.post(url, headers=headers, params=params, timeout=10)
    elif method == "GET":
        response = requests.get(url, headers=headers, params=params, timeout=10)
    else:
        raise ValueError("Unsupported HTTP method. Use GET or POST.")

    try:
        return response.json()
    except ValueError:
        return {
            "code": "NON_JSON_RESPONSE",
            "msg": response.text
        }
