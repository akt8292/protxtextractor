import os
from dotenv import load_dotenv

load_dotenv()

API_ID = int(os.environ.get("API_ID", "0") or 0)
API_HASH = os.environ.get("API_HASH", "")
BOT_TOKEN = os.environ.get("BOT_TOKEN", "")

PASS_DB = int(os.environ.get("PASS_DB", "0") or 0)
OWNER = int(os.environ.get("OWNER", "0") or 0)
LOG = int(os.environ.get("LOG", "0") or 0)
PORT = int(os.environ.get("PORT", "8080") or 8080)

PW_TOKEN = os.environ.get("PW_TOKEN", "")
CLASSPLUS_TOKEN = os.environ.get("CLASSPLUS_TOKEN", "")

_admins_raw = os.environ.get("ADMINS", "").strip()
ADMINS = [
    int(uid.strip())
    for uid in _admins_raw.replace(",", " ").split()
    if uid.strip().lstrip("-").isdigit()
]
if OWNER and OWNER not in ADMINS:
    ADMINS.append(OWNER)
