import os
import requests
from fastapi import FastAPI, HTTPException

app = FastAPI()
TOKEN = os.getenv("IPINFO_TOKEN", "6a9458b2633efb")


@app.get("/")
def root():
    return {"status": "ok", "endpoints": ["/ip/json", "/ip/{ip}/json"]}


@app.get("/ip/json")
def lookup_self():
    url = f"https://ipinfo.io/json?token={TOKEN}"
    res = requests.get(url, timeout=10)
    if res.status_code != 200:
        raise HTTPException(status_code=res.status_code, detail="ipinfo hatasi")
    return res.json()


@app.get("/ip/{ip}/json")
def lookup_ip(ip: str):
    target = ip.strip()
    url = f"https://ipinfo.io/{target}/json?token={TOKEN}"
    res = requests.get(url, timeout=10)
    if res.status_code != 200:
        raise HTTPException(status_code=res.status_code, detail="ipinfo hatasi")
    return res.json()
