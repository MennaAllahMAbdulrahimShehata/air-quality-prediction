# Air Pollution Forecast | توقع تلوث الهواء

Forecasts Beijing PM2.5 one hour ahead.

## Data
Hourly PM2.5 and weather (dew point, temperature, pressure, wind, snow, rain), 2010-2014.

## Results (trained on 2010-2013, tested on 8,465 hours of 2014)

| | Mean absolute error (µg/m³) |
|---|---|
| Ridge regression | 11.73 |
| Same as last hour | 11.92 |

RMSE 21.4, R² 0.95. The high R² mostly reflects how slowly pollution changes: the model improves on "same as last hour" by only about 2%.

## Run it
```bash
pip install -r requirements.txt
python -m src.train
streamlit run app.py
jupyter notebook notebooks/air_quality_prediction.ipynb
```

---

<div dir="rtl">

## بالعربي
**السؤال:** تركيز تلوث الهوا (PM2.5) هيبقى كام الساعة الجاية؟

**الداتا:** قراءات كل ساعة من بكين من 2010 لـ 2014 للتلوث والطقس.

**النتيجة:** متوسط الخطأ 11.73، والتخمين «زي الساعة اللي فاتت» خطؤه 11.92. يعني الموديل أحسن بحوالي 2% بس، رغم إن R² عالي (0.95).

**التشغيل:** نفس الأوامر اللي فوق.

</div>
