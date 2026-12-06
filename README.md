# ☕ コーヒー品質予測アプリ

## 1. アプリ概要

コーヒー豆の生産国、品種、標高、水分量、欠点数などの情報から、機械学習を用いて品質スコアを予測するWebアプリです。

本アプリは機械学習の学習および研修課題を目的として作成しました。

### 主な機能

- コーヒー豆の情報を10項目入力
- 学習済みモデルからカテゴリ情報を取得し、選択式の入力フォームを表示
- 水分量をパーセントで入力し、内部で小数形式に変換
- Random Forestによる品質スコアの予測
- 予測結果を小数点以下2桁で表示

## 2. 使用技術

- Python
- pandas
- scikit-learn
- Random Forest
- matplotlib
- joblib
- Streamlit

## 3. データセット

### データセット概要

- データセット名：Coffee Quality Database from CQI
- 取得元：Kaggle
- 投稿者：volpatto
- 元データ提供元：Coffee Quality Institute（CQI）
- データ収集者：James LeDoux
- データ収集時期：2018年1月
- 前処理前のデータ数：1339件
- 前処理後のデータ数：1338件

### データの出典・ライセンス

- [データセット（Kaggle）](https://www.kaggle.com/datasets/volpatto/coffee-quality-database-from-cqi)
- [元データ収集者のGitHub](https://github.com/jldbc/coffee-quality-database)
- [Open Data Commons Database Contents License（DbCL v1.0）](https://opendatacommons.org/licenses/dbcl/1-0/)
- [Open Data Commons Open Database License（ODbL v1.0）](https://opendatacommons.org/licenses/odbl/1-0/)

Kaggleで配布されているデータセットにはDbCL v1.0が表示されています。

元リポジトリにはMIT Licenseが記載されていますが、元データ自体の利用条件とは区別しています。

元データおよび前処理済みCSVファイルは、本リポジトリには含めていません。

## 4. 特徴量と目的変数

### 使用する特徴量

| 特徴量 | 内容 |
|---|---|
| Species | コーヒーの種類 |
| Country.of.Origin | 生産国 |
| Region | 生産地域 |
| Variety | 品種 |
| Processing.Method | 精製方法 |
| altitude_mean_meters | 平均標高 |
| Moisture | 水分量 |
| Category.One.Defects | カテゴリー1の欠点数 |
| Category.Two.Defects | カテゴリー2の欠点数 |
| Quakers | クエーカー数 |

### 目的変数

Total.Cup.Points（コーヒーの総合品質スコア）

## 5. データの前処理

以下の前処理を実施しました。

- 品質スコアが正の値であるデータのみを抽出
- 標高が10000m以上の値を欠損値に置換
- カテゴリデータの欠損値をUnknownで補完
- 数値データの欠損値を学習データの中央値で補完
- カテゴリデータをOne-Hot Encodingで数値化

欠損値の補完とOne-Hot Encodingは、モデル学習時のPipeline内で実施しています。

## 6. 機械学習モデル

Random Forest Regressorを使用しました。

### 学習条件

- アルゴリズム：Random Forest Regressor
- 決定木の数：200
- 学習データ：80%
- テストデータ：20%
- random_state：42

学習データを用いてモデルを学習し、テストデータを用いて予測精度を評価しました。

## 7. モデル評価結果

| 評価指標 | 平均値モデル | Random Forest |
|---|---:|---:|
| MAE | 1.85 | 1.63 |
| RMSE | 2.95 | 2.62 |
| R² | -0.003 | 0.209 |

平均値モデルと比較して、MAEが約11.9%改善しました。

一方で、R²は0.209であり、予測精度には改善の余地があります。

### 特徴量重要度

特徴量重要度の上位5項目は以下のとおりです。

| 順位 | 特徴量 | 重要度 |
|---|---|---:|
| 1 | カテゴリー2の欠点数 | 15.43% |
| 2 | 平均標高 | 11.45% |
| 3 | 水分量 | 8.13% |
| 4 | 生産国（Ethiopia） | 5.60% |
| 5 | カテゴリー1の欠点数 | 4.50% |

特徴量重要度はモデル内での重要性を示すものであり、品質との因果関係を示すものではありません。

## 8. データの前処理・モデルの再現方法

### ライブラリのインストール

プロジェクトのルートディレクトリで以下を実行します。

```bash
python -m pip install -r requirements.txt
```

### データの準備

1. Kaggleからデータセットをダウンロードする。
2. プロジェクト内にdataフォルダを作成する。
3. 使用する元CSVをdata/coffee_quality.csvとして保存する。

### データの前処理

```bash
python data_preprocessing.py
```

実行後、data/coffee_cleaned.csvが生成されます。

### モデルの学習

```bash
python model_training.py
```

実行後、以下のファイルが生成されます。

- models/coffee_quality_model.pkl：学習済みモデル
- feature_importance.png：特徴量重要度グラフ

## 9. アプリの起動方法

必要なライブラリをインストールし、学習済みモデルを配置した状態で、以下のコマンドを実行します。

```bash
python -m streamlit run app.py
```

ブラウザでアプリが表示されます。

コーヒー豆の情報を入力し、「品質スコアを予測する」ボタンを押すと、予測結果が表示されます。

アプリの起動時には元のCSVファイルは必要ありません。

## 10. 今後の改善点

- データセットの拡充
- 特徴量の見直し
- ハイパーパラメータの調整
- 予測精度の向上
- 生産国に応じた生産地域の選択肢の絞り込み
- 入力画面のさらなる改善

## 11. 公開URL

デプロイ完了後に記載予定

## 12. 注意事項

本アプリは教育・学習目的で作成したものであり、予測結果の正確性を保証するものではありません。