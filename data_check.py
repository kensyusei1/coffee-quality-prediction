import pandas as pd

# CSVファイルを読み込む
df = pd.read_csv("data/coffee_quality.csv")

# データの先頭5行を表示する
print(df.head())

import pandas as pd

# CSVファイルの読み込み
df = pd.read_csv("data/coffee_quality.csv")

# データの基本情報
print("=== データの行数・列数 ===")
print(df.shape)

print("\n=== 列名 ===")
print(df.columns.tolist())

print("\n=== データ型・欠損値 ===")
df.info()

print("\n=== 欠損値の数 ===")
print(df.isnull().sum())

print("\n=== 数値データの統計情報 ===")
print(df.describe())