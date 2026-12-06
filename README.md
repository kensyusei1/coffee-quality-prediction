
# ☕ コーヒー品質予測アプリ

## 1. アプリ概要

コーヒー豆の生産国、品種、標高、水分量、欠点数などの
情報から、機械学習を用いて品質スコアを予測するアプリです。

## 2. 使用技術

- Python
- pandas
- scikit-learn
- Random Forest
- matplotlib
- joblib
- Streamlit

## 3. データセット


## 3. データセット

- データセット名：Coffee Quality Database from CQI
- 取得元：Kaggle
- 投稿者：volpatto
- 元データ：Coffee Quality Institute（CQI）
- 取得元URL：
  https://www.kaggle.com/datasets/volpatto/coffee-quality-database-from-cqi
- ライセンス：Open Data Commons Database Contents License（DbCL）v1.0
- ライセンスURL：
  https://opendatacommons.org/licenses/dbcl/1-0/
- 前処理前のデータ数：1339件
- 前処理後のデータ数：1338件
- 使用する特徴量：10項目
- 目的変数：Total.Cup.Points

異常な品質スコアのレコードの除去、標高の異常値処理、
欠損値の補完、カテゴリ変数のOne-Hot Encodingを実施しました。

本アプリは機械学習の学習および研修課題を目的として作成しました。

なお、元のデータセットおよび前処理済みデータは、
本リポジトリには含めていません。


## 4. 機械学習モデル

Random Forest Regressorを使用しました。

学習データ80%、テストデータ20%に分割し、
モデルの学習と評価を行いました。

## 5. モデル評価結果

| 評価指標 | 平均値モデル | Random Forest |
|---|---:|---:|
| MAE | 1.85 | 1.63 |
| RMSE | 2.95 | 2.62 |
| R2 | -0.003 | 0.209 |

平均値モデルと比較して、MAEが約11.9%改善しました。

## 6. アプリの起動方法

必要なライブラリをインストールします。

```bash
python -m pip install -r requirements.txt
```

アプリを起動します。

```bash
python -m streamlit run app.py
```

## 7. 今後の改善点

- データセットの拡充
- 特徴量の見直し
- ハイパーパラメータの調整
- 予測精度の向上
- 入力画面の改善

## 8. 公開URL

デプロイ完了後に記載予定
