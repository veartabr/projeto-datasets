import pandas as pd
import numpy as np
from datetime import date, timedelta
import random

channels = ["google_ads", "meta_ads", "tiktok_ads"]
campaigns = {
    "google_ads": ["Brand_Search", "Remarketing", "Prospecting"],
    "meta_ads": ["Awareness", "Conversion", "Dynamic_Ads"],
    "tiktok_ads": ["UGC", "SparkAds", "BrandChallenge"],
}

rows = []
start = date(2025, 9, 1)
for i in range(30):  # 30 dias
    d = start + timedelta(days=i)
    for c in channels:
        for camp in campaigns[c]:
            spend = round(random.uniform(100, 800), 2)
            clicks = random.randint(50, 500)
            rows.append([d, c, camp, spend, clicks])

df = pd.DataFrame(rows, columns=["date","channel","campaign","spend_brl","clicks"])

# Inserir alguns problemas propositais
for i in random.sample(range(len(df)), 5):
    df.loc[i, "spend_brl"] = None  # valores nulos
for i in random.sample(range(len(df)), 3):
    df.loc[i, "clicks"] = ""       # string vazia
df = pd.concat([df, df.sample(3)]) # duplicatas

df.to_csv("ads_spend.csv", index=False)
