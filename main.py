import requests
from bs4 import BeautifulSoup
import time
import os

# ====== CONFIG (from Render environment variables) ======
TELEGRAM_TOKEN = os.getenv("8748446239:AAFORBcptsJncrJkYrnlCKReeUs7dTTaJLI")
CHAT_ID = os.getenv("-1003876183779")

# ====== TELEGRAM FUNCTION ======
def send_to_telegram(message):
    url = f"https://api.telegram.org/bot8748446239:AAFORBcptsJncrJkYrnlCKReeUs7dTTaJLI/sendMessage"
    payload = {
        "chat_id": -1003876183779,
        "text": message,
        "parse_mode": "HTML"
    }
    requests.post(url, data=payload)

# ====== AMAZON DEAL FETCH ======
def get_amazon_deals():
    url = "https://www.amazon.in/s?k=electronics&pct-off=50-90"
    headers = {"User-Agent": "Mozilla/5.0"}

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    deals = []

    items = soup.select(".s-result-item[data-component-type='s-search-result']")

    for item in items[:5]:
        try:
            title = item.h2.text.strip()

            price_tag = item.select_one(".a-price-whole")
            if not price_tag:
                continue

            price = price_tag.text.replace(",", "")
            link = "https://amazon.in" + item.h2.a["href"]

            deal = f"""🔥 LOOT DEAL 🔥

🛒 {title}
💰 Price: ₹{price}

👉 {link}
"""

            deals.append(deal)

        except:
            continue

    return deals

# ====== MAIN LOOP ======
while True:
    print("Running bot...")

    deals = get_amazon_deals()

    for deal in deals:
        send_to_telegram(deal)
        time.sleep(2)

    print("Sleeping for 3 hours...")
    time.sleep(10800)  # 3 hours