import requests
import streamlit as st


API_URL = "https://api.frankfurter.dev/v2/rate/EUR/MYR"


@st.cache_data(ttl=3600)  # le taux est conservé 1 heure
def lire_taux():
    reponse = requests.get(API_URL, timeout=10)
    reponse.raise_for_status()
    donnees = reponse.json()
    return donnees["rate"], donnees["date"]


st.title("Convertisseur MYR / EUR")

try:
    taux, date = lire_taux()  # 1 EUR = taux MYR
except requests.RequestException:
    st.error("Impossible de récupérer le taux. Réessayez plus tard.")
    st.stop()

sens = st.radio("Sens", ["MYR → EUR", "EUR → MYR"], horizontal=True)
montant = st.number_input("Montant", min_value=0.0, value=100.0)

if sens == "MYR → EUR":
    st.metric("Résultat", f"{montant / taux:.2f} EUR")
else:
    st.metric("Résultat", f"{montant * taux:.2f} MYR")

st.caption(f"1 EUR = {taux:.4f} MYR (taux du {date})")
