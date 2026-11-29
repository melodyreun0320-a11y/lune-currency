
import streamlit as st
import requests
import pandas as pd
from datetime import datetime

st.set_page_config(
    page_title="Lune Currency",
    page_icon="💱",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #f4f7fc;
}
h1 {
    color: #17365d;
}
.rate-card {
    background: white;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #e5eaf2;
}
</style>
""", unsafe_allow_html=True)

st.title("💱 LUNE CURRENCY")
st.caption("Live Currency Exchange Dashboard")

@st.cache_data(ttl=60)
def get_rates():
    url = "https://open.er-api.com/v6/latest/USD"
    response = requests.get(url, timeout=15)
    response.raise_for_status()
    data = response.json()

    if data["result"] != "success":
        raise ValueError("API error")

    return data["rates"], data["time_last_update_utc"]

try:
    rates, updated = get_rates()

    st.success("Ханшийн мэдээлэл амжилттай татагдлаа")

    st.caption(f"Хамгийн сүүлд шинэчлэгдсэн: {updated}")

    currencies = ["MNT", "USD", "EUR", "CNY", "KRW", "JPY"]

    st.subheader("📊 Валютын ханш")

    columns = st.columns(3)

    for i, currency in enumerate(currencies):
        with columns[i % 3]:
            rate = rates[currency]
            st.metric(
                label=f"USD / {currency}",
                value=f"{rate:,.4f}"
            )

    st.divider()

    st.subheader("💰 Валют хөрвүүлэгч")

    col1, col2, col3 = st.columns(3)

    with col1:
        amount = st.number_input(
            "Мөнгөн дүн",
            min_value=0.0,
            value=100.0
        )

    with col2:
        from_currency = st.selectbox(
            "Хөрвүүлэх валют",
            currencies,
            index=1
        )

    with col3:
        to_currency = st.selectbox(
            "Авах валют",
            currencies,
            index=0
        )

    if st.button("ХӨРВҮҮЛЭХ", use_container_width=True):
        result = (
            amount * rates[to_currency]
            / rates[from_currency]
        )

        st.success(
            f"{amount:,.2f} {from_currency} = "
            f"{result:,.2f} {to_currency}"
        )

    st.divider()

    st.subheader("📈 Валютын харьцуулалт")

    chart_data = pd.DataFrame({
        "Currency": currencies,
        "Rate": [rates[c] for c in currencies]
    })

    st.bar_chart(
        chart_data,
        x="Currency",
        y="Rate"
    )

    if st.button("🔄 Ханш шинэчлэх"):
        st.cache_data.clear()
        st.rerun()

except Exception as error:
    st.error("Ханш татахад алдаа гарлаа.")
    st.caption(str(error))
