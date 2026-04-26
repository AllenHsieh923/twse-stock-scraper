import random
import sqlite3
from datetime import datetime
from io import StringIO
from time import sleep

import pandas as pd
import requests

conn = sqlite3.connect("台灣證券.db")
today = datetime.now()
all_day = pd.date_range("20250101", today)
for d in all_day:
    d = str(d)[:10].replace("-", "")
    sql = f'Select * from 股價 where 日期 = "{d}"'
    try:
        df = pd.read_sql(sql, conn)
    except:
        df = pd.DataFrame()
    if len(df) > 1:
        print(f"{d} 已有資料")
    else:
        sleep(random.randint(1, 5))
        url = f"https://www.twse.com.tw/rwd/zh/afterTrading/MI_INDEX?date={d}&type=ALLBUT0999&response=csv"

        # 1. 先抓取網頁原始內容
        resp = requests.get(url)

        if len(resp.text) > 1:

            lines = resp.text.split("\n")

            count = 0

            for i in lines:
                count += 1
                if "證券代號" in i:
                    break

            df = pd.read_csv(StringIO("\n".join(lines[count - 1 : -7])))
            df["證券代號"] = df["證券代號"].str.strip('="')
            df.drop("Unnamed: 16", axis=1, inplace=True)

            for i in df.columns[2:]:
                if i != "漲跌(+/-)" and df[i].dtype == "str":
                    df[i] = df[i].str.replace(",", "")
                    df[i] = pd.to_numeric(df[i], errors="coerce")

            df.insert(0, "日期", d)

            df.to_sql("股價", conn, index=False, if_exists="append")
            print(f"{d} 已儲存成功")
        else:
            print(f"{d} 當天沒有營業")
