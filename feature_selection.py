import pandas as pd

# 前処理済みデータを読み込む
df = pd.read_csv("data/coffee_cleaned.csv")

# 機械学習に使用する特徴量
features = [
    "Species",
    "Country.of.Origin",
    "Region",
    "Variety",
    "Processing.Method",
    "altitude_mean_meters",
    "Moisture",
    "Category.One.Defects",
    "Category.Two.Defects",
    "Quakers"
]

# 予測対象
target = "Total.Cup.Points"

# 特徴量と目的変数を分ける
X = df[features]
y = df[target]

print("=== 特徴量 ===")
print(X.head())

print("\n=== 目的変数 ===")
print(y.head())

print("\n=== 特徴量のデータ型 ===")
print(X.dtypes)

print("\n=== 特徴量の欠損数 ===")
print(X.isnull().sum())

print("\n=== データ件数 ===")
print("X:", X.shape)
print("y:", y.shape)