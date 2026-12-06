import pandas as pd

# CSV読み込み
df = pd.read_csv("data/coffee_quality.csv")

print("前処理前:", df.shape)

# ① 品質スコアが0のデータを除外
df = df[df["Total.Cup.Points"] > 0].copy()

# ② 標高が10000m以上のデータを欠損値に置き換える
df.loc[
    df["altitude_mean_meters"] >= 10000,
    "altitude_mean_meters"
] = None

# ③ データの確認
print("\n=== 前処理後 ===")
print("データ件数:", df.shape)

print("\n=== 標高の統計情報 ===")
print(df["altitude_mean_meters"].describe())

print("\n=== 欠損値の数 ===")
print(df.isnull().sum())

# ④ 前処理済みデータを保存
df.to_csv("data/coffee_cleaned.csv", index=False)

print("\n前処理済みデータを保存しました")