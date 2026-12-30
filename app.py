import requests
import streamlit as st


API_URL = "https://api.frankfurter.dev/v2/rate/EUR/MYR"


@st.cache_data(ttl=3600)  # le taux est conservé 1 heure
def lire_taux():
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    data = response.json()
    return data["rate"], data["date"]


st.title("Convertisseur MYR/EUR")

try:
    rate, date = lire_taux()  # 1 EUR = taux MYR
except requests.RequestException:
    st.error("Impossible de récupérer le taux. Réessayez plus tard.")
    st.stop()

sens = st.radio("Sens", ["MYR → EUR", "EUR → MYR"], horizontal=True)
amount = st.number_input("Montant", min_value=0.0, value=100.0)

if sens == "MYR → EUR":
    st.metric("Résultat", f"{amount / rate:.2f} EUR")
else:
    st.metric("Résultat", f"{amount * rate:.2f} MYR")

st.caption(f"1 EUR = {taux:.4f} MYR (taux du {date})")
