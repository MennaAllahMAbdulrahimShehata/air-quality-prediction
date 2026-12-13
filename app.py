"""Streamlit demo:  streamlit run app.py"""
import pandas as pd
import streamlit as st

from src.train import train
from src.ui import pick_language

TEXT = {
    "English": {"title": "Next-hour air pollution",
                "warning": "Educational project on Beijing data from 2010-2014. Not a live forecast.",
                "pick": "Pick a week in 2014", "chart": "PM2.5 (µg/m³): actual vs predicted",
                "model": "Average error of the model", "base": "Average error of 'same as last hour'",
                "cols": ["Actual", "Predicted"]},
    "العربية": {"title": "توقع تلوث الهواء للساعة القادمة",
                "warning": "مشروع تعليمي على بيانات بكين من 2010 إلى 2014. ليس توقعًا حيًا.",
                "pick": "اختر أسبوعًا من 2014", "chart": "تركيز PM2.5 (µg/m³): الحقيقي مقابل المتوقع",
                "model": "متوسط خطأ الموديل", "base": "متوسط خطأ «مثل الساعة السابقة»",
                "cols": ["الحقيقي", "المتوقع"]},
}


@st.cache_resource(show_spinner="Training the model...")
def get_model():
    return train()


t = pick_language(TEXT, "🌫️")
_, test, report = get_model()
week = st.slider(t["pick"], 1, 52, 1)
part = test[test["time"].dt.isocalendar().week == week]
st.caption(t["chart"])
# The prediction made at hour t is about hour t+1, so plot it there.
shown = pd.DataFrame(part[["target", "predicted"]].values, columns=t["cols"],
                     index=part["time"] + pd.Timedelta(hours=1))
st.line_chart(shown)
a, b = st.columns(2)
a.metric(t["model"], f"{report['test_mae']:.1f}")
b.metric(t["base"], f"{report['baseline_mae']:.1f}")
