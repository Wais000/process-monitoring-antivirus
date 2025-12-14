import requests
import time

VT_URL = "https://www.virustotal.com/api/v3/files/"
_cache = {}

def check_hash(api_key, sha256):
    """
    Query VirusTotal for a SHA256 hash
    """
    if not sha256:
        return "ERR"
    if sha256 in _cache:
        return _cache[sha256]

    headers = {"x-apikey": api_key}
    try:
        r = requests.get(VT_URL + sha256, headers=headers)
        if r.status_code == 200:
            data = r.json()
            stats = data["data"]["attributes"]["last_analysis_stats"]
            detections = stats.get("malicious", 0)
        else:
            detections = -1
    except Exception:
        detections = -1

    _cache[sha256] = detections
    time.sleep(15)  # respect public API rate limits
    return detections
