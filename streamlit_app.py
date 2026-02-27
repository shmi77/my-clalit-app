import streamlit as st
import pandas as pd
import plotly.express as px

# --- הגדרות דף ---
st.set_page_config(
    page_title="מנהל בריאות אישי - כללית",
    page_icon="🩺",
    layout="wide"
)

# עיצוב RTL (עברית) ועיצוב כרטיסיות
st.markdown("""
    <style>
    .main { text-align: right; direction: rtl; }
    div[data-testid="stMetricValue"] { color: #2ecc71; }
    .stAlert { direction: rtl; text-align: right; }
    </style>
    """, unsafe_allow_html=True)

# --- פונקציות עזר לניתוח והמלצות ---
def analyze_blood_work(data):
    recommendations = []
    # לוגיקה לסוכר
    if data['Glucose'] > 100:
        recommendations.append({
            "מדד": "סוכר (Glucose)",
            "מצב": "חריגה (טרום סוכרת)",
            "המלצה": "מומלץ לצמצם פחמימות פשוטות ולעבור לדגנים מלאים. פעילות גופנית מתונה משפרת את המדד משמעותית.",
            "זכאות בכללית": "מגיע לך ייעוץ דיאטנית בסבסוד גבוה וסדנאות 'אורח חיים בריא'."
        })
    # לוגיקה לויטמין D
    if data['Vitamin_D'] < 30:
        recommendations.append({
            "מדד": "ויטמין D",
            "מצב": "מחסור",
            "המלצה": "כדאי לשקול נטילת תוסף ויטמין D3 לאחר התייעצות עם רופא המשפחה.",
            "זכאות בכללית": "רכישת ויטמינים ב'כללית פארם' בהנחה של עד 50% למחזיקי מושלם/פלטינום."
        })
    # לוגיקה לברזל
    if data['Iron'] < 60:
        recommendations.
