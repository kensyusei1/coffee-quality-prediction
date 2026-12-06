import pandas as pd

# CSVファイルを読み込む
df = pd.read_csv("data/coffee_quality.csv")

# 総合評価点の基本統計
print("=== Total Cup Points ===")
print(df["Total.Cup.Points"].describe())

# 総合評価点の最低値
print("\n最低点：")
print(df["Total.Cup.Points"].min())

# 総合評価点の最高値
print("\n最高点：")
print(df["Total.Cup.Points"].max())

# 総合評価点の平均
print("\n平均点：")
print(df["Total.Cup.Points"].mean())

# 総合評価点の中央値
print("\n中央値：")
print(df["Total.Cup.Points"].median())

# 標高の異常値確認
print("\n=== Altitude ===")
print(df["altitude_mean_meters"].describe())