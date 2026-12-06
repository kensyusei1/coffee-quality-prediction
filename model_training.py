import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


# ① データ読み込み
df = pd.read_csv("data/coffee_cleaned.csv")


# ② 特徴量と目的変数の設定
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

target = "Total.Cup.Points"

X = df[features]
y = df[target]


# ③ カテゴリデータと数値データを分ける
categorical_features = [
    "Species",
    "Country.of.Origin",
    "Region",
    "Variety",
    "Processing.Method"
]

numeric_features = [
    "altitude_mean_meters",
    "Moisture",
    "Category.One.Defects",
    "Category.Two.Defects",
    "Quakers"
]


# ④ カテゴリデータの前処理
categorical_transformer = Pipeline([
    ("imputer", SimpleImputer(strategy="constant", fill_value="Unknown")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])


# ⑤ 数値データの前処理
numeric_transformer = Pipeline([
    ("imputer", SimpleImputer(strategy="median"))
])


# ⑥ 前処理をまとめる
preprocessor = ColumnTransformer([
    ("cat", categorical_transformer, categorical_features),
    ("num", numeric_transformer, numeric_features)
])


# ⑦ Random Forestモデルを作成
model = Pipeline([
    ("preprocessor", preprocessor),
    ("regressor", RandomForestRegressor(
        n_estimators=200,
        random_state=42
    ))
])


# ⑧ 学習データとテストデータに分割
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# ⑨ モデルの学習
model.fit(X_train, y_train)


# ⑩ テストデータを予測
y_pred = model.predict(X_test)


# ⑪ モデルの評価
mae = mean_absolute_error(y_test, y_pred)
rmse = mean_squared_error(y_test, y_pred) ** 0.5
r2 = r2_score(y_test, y_pred)

print("=== モデル評価結果 ===")
print(f"MAE : {mae:.2f}")
print(f"RMSE: {rmse:.2f}")
print(f"R2  : {r2:.3f}")

# ⑫ 単純な平均値モデルとの比較

# 学習データの平均点を計算
baseline_value = y_train.mean()

# テストデータすべてに平均点を予測する
baseline_pred = [baseline_value] * len(y_test)

# 平均値モデルの評価
baseline_mae = mean_absolute_error(y_test, baseline_pred)
baseline_rmse = mean_squared_error(y_test, baseline_pred) ** 0.5
baseline_r2 = r2_score(y_test, baseline_pred)

print("\n=== 平均値モデルとの比較 ===")
print(f"平均値モデル MAE : {baseline_mae:.2f}")
print(f"平均値モデル RMSE: {baseline_rmse:.2f}")
print(f"平均値モデル R2  : {baseline_r2:.3f}")

print("\n=== Random Forestとの比較 ===")
print(f"Random Forest MAE : {mae:.2f}")
print(f"Random Forest RMSE: {rmse:.2f}")
print(f"Random Forest R2  : {r2:.3f}")


# 13. 特徴量重要度を確認

import matplotlib.pyplot as plt

# 学習済みモデルから前処理部分とRandom Forest部分を取得
preprocessor = model.named_steps["preprocessor"]
regressor = model.named_steps["regressor"]

# 前処理後の特徴量名を取得
feature_names = preprocessor.get_feature_names_out()

# 特徴量重要度を取得
importances = regressor.feature_importances_

# 表形式にまとめる
importance_df = pd.DataFrame({
    "Feature": feature_names,
    "Importance": importances
})

# 重要度の高い順に並び替える
importance_df = importance_df.sort_values(
    "Importance",
    ascending=False
)

# 上位15件を表示
print("\n=== 特徴量重要度 Top 15 ===")
print(importance_df.head(15))


# 重要度上位15件をグラフ化
top15 = importance_df.head(15).sort_values("Importance")

plt.figure(figsize=(10, 6))

plt.barh(
    top15["Feature"],
    top15["Importance"]
)

plt.xlabel("Importance")
plt.title("Top 15 Feature Importance")
plt.tight_layout()

plt.savefig("feature_importance.png")
plt.close()


# 14. 学習済みモデルを保存

import joblib
import os

# modelsフォルダがなければ作成
os.makedirs("models", exist_ok=True)

# モデルを保存
joblib.dump(model, "models/coffee_quality_model.pkl")

print("\nモデルを保存しました！")
