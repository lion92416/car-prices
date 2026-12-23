import json
import urllib.request
from datetime import datetime

# جلب أسعار الصرف من API مجاني
url = "https://open.er-api.com/v6/latest/USD"
with urllib.request.urlopen(url, timeout=20) as response:
    rates = json.loads(response.read().decode("utf-8"))["rates"]

USD_KRW = rates["KRW"]
USD_CNY = rates["CNY"]

data = {
    "last_update": datetime.now().strftime('%Y-%m-%d'),
    "rates": {
        "USD_KRW": USD_KRW,
        "USD_CNY": USD_CNY
    },
    "korea": [
        {"name": "BYD الطرازات المماثلة", "price": "3500万-4500万 وون", "usd": f"{35000000/USD_KRW:,.0f} - {45000000/USD_KRW:,.0f} $"},
        {"name": "Hyundai/Kia الكهربائية الرئيسية", "price": "4000万-5000万 وون", "usd": f"{40000000/USD_KRW:,.0f} - {50000000/USD_KRW:,.0f} $"},
        {"name": "Tesla Model 3", "price": "من 4700万 وون", "usd": f"{47000000/USD_KRW:,.0f} $"},
        {"name": "Tesla Model Y", "price": "من 5000万 وون", "usd": f"{50000000/USD_KRW:,.0f} $"}
    ],
    "china": [
        {"category": "سيارات الركاب", "price": "15.29万 يوان", "usd": f"{152900/USD_CNY:,.0f} $"},
        {"category": "SUV", "price": "16.34万 يوان", "usd": f"{163400/USD_CNY:,.0f} $"},
        {"category": "سيارات السيدان", "price": "12.44万 يوان", "usd": f"{124400/USD_CNY:,.0f} $"}
    ]
}

with open('data.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("تم التحديث. سعر الصرف: KRW =", USD_KRW, "CNY =", USD_CNY)
