import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

users = [f"u_{i}" for i in range(1, 31)]
products = [f"PRD{str(i).zfill(3)}" for i in range(1, 21)]
events = ["page_view", "add_to_cart", "purchase"]

rows = []
start = datetime(2025, 9, 1, 8, 0, 0)
for i in range(100):
    ts = start + timedelta(minutes=random.randint(0, 20000))
    user = random.choice(users)
    product = random.choice(products)
    event = random.choice(events)
    price = random.choice([0, 90, 120, 200])
    rows.append([ts.strftime("%Y/%m/%d %H:%M:%S"), user, event, product, price])

df = pd.DataFrame(rows, columns=["timestamp","user_id","event","product_id","price_brl"])

# inserir inconsistências
df.loc[5, "timestamp"] = "2025-09-05T12:00:00-03:00"  # formato ISO
df.loc[10, "price_brl"] = ""                          # string vazia
df = pd.concat([df, df.sample(5)])                    # duplicatas

df.to_csv("site_events.tsv", sep="\t", index=False)
