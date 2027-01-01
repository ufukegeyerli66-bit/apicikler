import os
import requests
from fastapi import FastAPI, HTTPException

app = FastAPI()
TOKEN = os.getenv("IPINFO_TOKEN", "6a9458b2633efb")


@app.get("/ip/{ip}/json")
@app.get("/ip/json")
def ip_json(ip: str = ""):
    parms = {"ip": ip}
    target = parms.get("ip", "").strip()
    url = (
        f"https://ipinfo.io/{target}/json?token={TOKEN}"
        if target
        else f"https://ipinfo.io/json?token={TOKEN}"
    )
    res = requests.get(url, timeout=10)
    if res.status_code != 200:
        raise HTTPException(status_code=res.status_code, detail="ipinfo hatası")
    return res.json()