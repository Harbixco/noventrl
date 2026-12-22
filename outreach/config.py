import os

# ==============================================================================
# Alvora Tech Automated Outreach Configuration (USA Focus)
# ==============================================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(BASE_DIR)

# Automatic .env loader (no external dependencies required)
def load_env():
    for env_file in [os.path.join(BASE_DIR, ".env"), os.path.join(PROJECT_ROOT, ".env"), os.path.join(PROJECT_ROOT, ".env.local")]:
        if os.path.exists(env_file):
            with open(env_file, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        key, val = line.split("=", 1)
                        key = key.strip()
                        val = val.strip().strip('"').strip("'")
                        if key and not os.environ.get(key):
                            os.environ[key] = val

load_env()

SMTP_HOST = "smtp.zoho.com"
SMTP_PORT = 465  # SSL

# Shared master password (set in outreach/.env or environment variables)
DEFAULT_PASS = os.environ.get("ZOHO_PASSWORD", "")

# 3 Distinct Outreach Senders (25 emails/day each = 75 total daily)
# Configure actual emails and passwords in outreach/.env once created.
SENDERS = [
    {
        "id": "sender1",
        "email": os.environ.get("SENDER_1_EMAIL", "sender1@noventrl.com"),
        "name": os.environ.get("SENDER_1_NAME", "Noventrl Growth Team"),
        "first_name": os.environ.get("SENDER_1_FIRST_NAME", "Team"),
        "role": "Senior Growth Partner",
        "daily_limit": 25,
        "password": os.environ.get("SENDER_1_PASSWORD") or DEFAULT_PASS,
    },
    {
        "id": "sender2",
        "email": os.environ.get("SENDER_2_EMAIL", "sender2@noventrl.com"),
        "name": os.environ.get("SENDER_2_NAME", "Noventrl Solutions"),
        "first_name": os.environ.get("SENDER_2_FIRST_NAME", "Team"),
        "role": "Client Solutions Strategist",
        "daily_limit": 25,
        "password": os.environ.get("SENDER_2_PASSWORD") or DEFAULT_PASS,
    },
    {
        "id": "sender3",
        "email": os.environ.get("SENDER_3_EMAIL", "sender3@noventrl.com"),
        "name": os.environ.get("SENDER_3_NAME", "Noventrl Director"),
        "first_name": os.environ.get("SENDER_3_FIRST_NAME", "Team"),
        "role": "Agency Director",
        "daily_limit": 25,
        "password": os.environ.get("SENDER_3_PASSWORD") or DEFAULT_PASS,
    },
]

# Total daily ceiling across all accounts
TOTAL_DAILY_LIMIT = 75

# Human-like delay between each email (in seconds)
MIN_DELAY_SECONDS = 120
MAX_DELAY_SECONDS = 300

# File paths
LEADS_CSV_PATH = os.path.join(BASE_DIR, "leads_noventrl.csv")
LOG_PATH = os.path.join(BASE_DIR, "outreach.log")

# Noventrl Direct Business Contact Details (United States)
NOVENTRL_PHONE = os.environ.get("NOVENTRL_PHONE", "+1 (412) 796-3968")
NOVENTRL_WHATSAPP = os.environ.get("NOVENTRL_WHATSAPP", "https://wa.me/14127963968")
NOVENTRL_WEBSITE = os.environ.get("NOVENTRL_WEBSITE", "https://noventrl.com")
NOVENTRL_INBOUND_EMAIL = os.environ.get("NOVENTRL_INBOUND_EMAIL", "info@noventrl.com")
# Backwards-compatible aliases
ALVORA_PHONE = NOVENTRL_PHONE
ALVORA_WHATSAPP = NOVENTRL_WHATSAPP
ALVORA_WEBSITE = NOVENTRL_WEBSITE
ALVORA_INBOUND_EMAIL = NOVENTRL_INBOUND_EMAIL
