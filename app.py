
import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="ARIMA AI PRO",
    page_icon="🏇",
    layout="wide"
)

st.title("🏇 ARIMA AI PRO")
st.subheader("2026 有馬記念 AI予想システム")

st.write(
    "過去の競走成績・距離適性・騎手・ "
    "コース適性などを分析する競馬予想アプリです。"
)

st.info("現在は開発初期版です。出走馬データを入力して分析できます。")

st.sidebar.title("分析メニュー")
st.sidebar.write("2026 有馬記念")
st.sidebar.write("AI競走馬分析")

st.header("🐎 出走馬データ入力")

horse_name = st.text_input("馬名")
age = st.number_input("年齢", min_value=2, max_value=10, value=4)

st.write("各項目を0〜100点で評価してください。")

recent = st.slider("直近成績", 0, 100, 50)
g1 = st.slider("G1実績", 0, 100, 50)
distance = st.slider("距離適性", 0, 100, 50)
nakayama = st.slider("中山競馬場適性", 0, 100, 50)
stamina = st.slider("スタミナ", 0, 100, 50)
jockey = st.slider("騎手評価", 0, 100, 50)

if st.button("AI評価を実行", type="primary"):

    if not horse_name.strip():
        st.error("馬名を入力してください。")

    else:
        weights = {
            "直近成績": 0.25,
            "G1実績": 0.20,
            "距離適性": 0.15,
            "中山適性": 0.15,
            "スタミナ": 0.15,
            "騎手評価": 0.10
        }

        score = (
            recent * weights["直近成績"]
            + g1 * weights["G1実績"]
            + distance * weights["距離適性"]
            + nakayama * weights["中山適性"]
            + stamina * weights["スタミナ"]
            + jockey * weights["騎手評価"]
        )

        st.success(f"{horse_name} の分析が完了しました！")

        st.metric("総合評価", f"{score:.1f} / 100点")

        st.progress(int(score))

        if score >= 80:
            st.write("評価：高評価")
        elif score >= 60:
            st.write("評価：中評価")
        else:
            st.write("評価：要検討")

        st.caption(
            "このスコアは入力した評価項目による参考値です。"
            "実際の勝率ではありません。"
        )

st.divider()

st.caption("ARIMA AI PRO | 2026 有馬記念")
