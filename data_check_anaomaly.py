import pandas as pd

df = pd.read_csv("data/coffee_quality.csv")

# 標高が極端に大きいデータを確認
print("=== 標高が10000mを超えるデータ ===")

abnormal_altitude = df[df["altitude_mean_meters"] > 10000]

print(abnormal_altitude[
    ["Country.of.Origin",
     "Region",
     "altitude_mean_meters",
     "Total.Cup.Points"]
])

# 品質スコアが0点のデータを確認
print("\n=== Total.Cup.Points が0点のデータ ===")

zero_score = df[df["Total.Cup.Points"] == 0]

print(zero_score[
    ["Species",
     "Country.of.Origin",
     "Region",
     "Aroma",
     "Flavor",
     "Cupper.Points",
     "Total.Cup.Points"]
])

# 品質スコアが90点以上のデータ
print("\n=== Total.Cup.Points が90点以上 ===")

high_score = df[df["Total.Cup.Points"] >= 90]

print(high_score[
    ["Country.of.Origin",
     "Region",
     "Total.Cup.Points"]
])