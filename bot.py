import json
import os
import urllib.request
import urllib.error
from datetime import datetime, timezone

def request(url, data=None, method=None):
    headers = {"User-Agent": "ROB-RUN-Status/1.0"}
    if data is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(data).encode()
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=25) as response:
            body = response.read()
            return json.loads(body) if body else None
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"Request failed with HTTP {exc.code}") from None
    except urllib.error.URLError:
        raise RuntimeError("Request failed") from None

def main():
    webhook = os.environ["DISCORD_WEBHOOK_URL"].rstrip("/")
    message_id = os.environ.get("DISCORD_MESSAGE_ID", "").strip()
    result = request("https://api.steampowered.com/ISteamUserStats/GetNumberOfCurrentPlayers/v1/?appid=4262460")["response"]
    if result.get("result") != 1:
        raise RuntimeError("Steam player count unavailable")
    count = int(result["player_count"])
    now = datetime.now(timezone.utc).isoformat()
    payload = {"allowed_mentions": {"parse": []}, "embeds": [{
        "title": "ROB RUN | Steam Status",
        "url": "https://store.steampowered.com/app/4262460/ROB_RUN/",
        "color": 5763719,
        "fields": [{"name": "Players online on Steam", "value": f"{count:,}", "inline": True},
                   {"name": "Steam data", "value": "Available", "inline": True}],
        "timestamp": now,
        "footer": {"text": "Steam player count • Updated automatically"}
    }]}
    if message_id:
        request(f"{webhook}/messages/{message_id}", payload, "PATCH")
        print("Status message updated.")
    else:
        message = request(webhook + "?wait=true", payload, "POST")
        print("Created status message. Set DISCORD_MESSAGE_ID repository variable to:", message["id"])

if __name__ == "__main__":
    main()
