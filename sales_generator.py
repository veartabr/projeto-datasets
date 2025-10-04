import json, random
from datetime import datetime, timedelta

sales = []
start = datetime(2025, 9, 1, 10, 0, 0)
for i in range(80):
    ts = start + timedelta(hours=random.randint(0, 600))
    record = {
        "sale_id": f"s_{i:03d}",
        "timestamp": random.choice([
            ts.strftime("%Y-%m-%dT%H:%M:%S-03:00"),
            ts.strftime("%Y/%m/%d %H:%M:%S")
        ]),
        "user_id": f"u_{random.randint(1,30)}",
        "revenue_brl": random.choice([90, 120, 200, 250, None])
    }
    sales.append(record)

# duplicatas e problemas
sales.extend(random.sample(sales, 5))

with open("sales.json", "w") as f:
    for s in sales:
        f.write(json.dumps(s) + "\n")
