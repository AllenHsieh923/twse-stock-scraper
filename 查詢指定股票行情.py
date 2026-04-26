import sqlite3

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

conn = sqlite3.connect("台灣證券.db")
sql = "Select * from 股價 order by 日期"
df = pd.read_sql(sql, conn)

jessica = input("請輸入股票代號 : ").strip()


print(df.columns)
df = df[df["證券代號"] == jessica]
# 查詢是否有錯誤資料
df["價差"] = df["收盤價"].pct_change()
df1 = df[df["價差"].abs() > 0.11]
print(df1)


plt.figure(figsize=(16, 10), dpi=120)
plt.rcParams["font.sans-serif"] = "Microsoft JhengHei"

df["MA5"] = df["收盤價"].rolling(5).mean()
df["MA20"] = df["收盤價"].rolling(20).mean()
df["MA60"] = df["收盤價"].rolling(60).mean()
plt.plot(df["日期"], df["收盤價"], label=df["證券名稱"].iloc[0])
plt.plot(df["日期"], df["MA5"], label="MA5", color="#7157D9", linestyle="--")
plt.plot(df["日期"], df["MA20"], label="MA20", color="#D957AC")
plt.plot(df["日期"], df["MA60"], label="MA60", color="#BE9FD9")
plt.legend()
plt.xlabel("日期", fontsize=16)
plt.ylabel("收\n盤\n價\n", fontsize=16, rotation=0)
plt.title(f'{df["證券名稱"].iloc[0]} 的波動折線圖', fontsize=24)
plt.xticks(np.linspace(0, len(df["日期"]) - 1, 12))


plt.tight_layout()
plt.savefig(f"{df['證券名稱'].iloc[0]} 的股價波動圖.png")
plt.show()
