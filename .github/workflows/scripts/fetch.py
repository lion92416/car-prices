import json
from datetime import datetime

# هذا سكربت تجريبي مؤقتاً يحدّث التاريخ فقط
# لاحقاً نضيف فيه جلب الأسعار الحقيقية

with open('data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

data['last_update'] = datetime.now().strftime('%Y-%m-%d')

with open('data.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("تم تحديث التاريخ بنجاح")
