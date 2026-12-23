import json
from datetime import datetime

# سعر الصرف (يمكن تحديثه لاحقاً)
USD_KRW = 1338.9
USD_CNY = 6.7081

data = {
    "last_update": datetime.now().strftime('%Y-%m-%d'),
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

print("تم التحديث")
