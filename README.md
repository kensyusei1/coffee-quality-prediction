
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

### 元データの収集・公開情報

- データ収集者：James LeDoux
- データ収集時期：2018年1月
- 元データ提供元：Coffee Quality Institute（CQI）
- GitHub：https://github.com/jldbc/coffee-quality-database
- 元リポジトリのライセンス：MIT License

Kaggleで配布されているデータセットのライセンスは
DbCL v1.0です。


### データの出典およびライセンス

本アプリは、Coffee Quality Database from CQIの
データを利用して作成しています。

- データ取得元：
  https://www.kaggle.com/datasets/volpatto/coffee-quality-database-from-cqi
- 元データ収集者：James LeDoux
- 元データ提供元：Coffee Quality Institute（CQI）
- 元リポジトリ：
  https://github.com/jldbc/coffee-quality-database
- 元リポジトリのライセンス：MIT License
- データコンテンツライセンス（DbCL v1.0）：
  https://opendatacommons.org/licenses/dbcl/1-0/
- DbCLが参照するデータベースライセンス（ODbL v1.0）：
  https://opendatacommons.org/licenses/odbl/1-0/

データの前処理方法およびモデルの学習方法は、
本リポジトリ内のPythonプログラムに記載しています。

本アプリは教育・学習目的で作成したものであり、
予測結果の正確性を保証するものではありません。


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
