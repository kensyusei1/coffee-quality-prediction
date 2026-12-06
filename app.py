
import streamlit as st
import joblib
import pandas as pd

# 学習済みモデルを読み込む
model = joblib.load("models/coffee_quality_model.pkl")

# 学習済みモデルからカテゴリ情報を取得
encoder = (
    model.named_steps["preprocessor"]
    .named_transformers_["cat"]
    .named_steps["encoder"]
)

species_list = encoder.categories_[0].tolist()
country_list = encoder.categories_[1].tolist()
region_list = encoder.categories_[2].tolist()
variety_list = encoder.categories_[3].tolist()
processing_list = encoder.categories_[4].tolist()

# アプリのタイトル
st.title("☕ コーヒー品質予測アプリ")

st.write("コーヒーの情報を入力してください。")

# 入力フォーム
st.header("コーヒー情報")


species = st.selectbox(
    "コーヒーの種類",
    species_list
)

country = st.selectbox(
    "生産国",
    country_list
)

region = st.selectbox(
    "生産地域",
    region_list
)

variety = st.selectbox(
    "品種",
    variety_list
)

processing_method = st.selectbox(
    "精製方法",
    processing_list
)

altitude = st.number_input(
    "平均標高（メートル）",
    min_value=0.0,
    max_value=5000.0,
    value=1500.0
)

moisture = st.number_input(
    "水分量（%）",
    min_value=0.0,
    max_value=28.0,
    value=11.0,
    step=0.1
)

category_one = st.number_input(
    "カテゴリー1の欠点数",
    min_value=0,
    value=0
)

category_two = st.number_input(
    "カテゴリー2の欠点数",
    min_value=0,
    value=0
)

quakers = st.number_input(
    "クエーカー数",
    min_value=0,
    value=0
)

# 入力内容の確認
st.subheader("入力内容")

st.write("生産国：", country)
st.write("生産地域：", region)
st.write("平均標高：", altitude)
st.write(f"水分量：{moisture:.1f}%")



# 予測ボタン
st.divider()

if st.button("品質スコアを予測する"):

    # 入力情報をDataFrameにまとめる
    input_data = pd.DataFrame([{
        "Species": species,
        "Country.of.Origin": country,
        "Region": region,
        "Variety": variety,
        "Processing.Method": processing_method,
        "altitude_mean_meters": altitude,
        "Moisture": moisture / 100,
        "Category.One.Defects": category_one,
        "Category.Two.Defects": category_two,
        "Quakers": quakers
    }])

    # モデルで予測
    prediction = model.predict(input_data)

    # 結果を表示
    st.subheader("予測結果")

    st.metric(
        label="予測コーヒー品質スコア",
        value=f"{prediction[0]:.2f} 点"
    )


st.divider()

st.subheader("データの出典・ライセンス")

st.markdown("""
本アプリは Coffee Quality Database from CQI の
データを利用しています。

- [データセット（Kaggle）](https://www.kaggle.com/datasets/volpatto/coffee-quality-database-from-cqi)
- [元データのGitHub](https://github.com/jldbc/coffee-quality-database)
- [DbCL v1.0](https://opendatacommons.org/licenses/dbcl/1-0/)
- [ODbL v1.0](https://opendatacommons.org/licenses/odbl/1-0/)

元データ提供元：Coffee Quality Institute（CQI）
""")

st.caption(
    "本アプリは学習目的で作成しており、"
    "予測結果の正確性を保証するものではありません。"
)
