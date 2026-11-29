
import streamlit as st
import requests
from datetime import datetime

st.set_page_config(
    page_title="LUNE CURRENCY",
    page_icon="💱",
    layout="centered"
)

st.title("💱 LUNE CURRENCY")
st.caption("Live Currency Exchange Rates")

currencies = {
    "MNT": "Mongolian Tugrik",
    "USD": "US Dollar",
    "EUR": "Euro",
    "CNY": "Chinese Yuan",
    "JPY": "Japanese Yen",
    "KRW": "South Korean Won"
}

@st.cache_data(ttl=300)
def get_rates():
    url = "https://open.er-api.com/v6/latest/USD"
    response = requests.get(url, timeout=15)
    response.raise_for_status()
    data = response.json()

    if data.get("result") != "success":
        raise ValueError("Exchange rate data unavailable")

    return data

try:
    data = get_rates()
    rates = data["rates"]

    st.success("🟢 Exchange rates loaded")

    st.subheader("Currency Converter")

    amount = st.number_input(
        "Enter amount",
        min_value=0.0,
        value=100.0
    )

    col1, col2 = st.columns(2)

    with col1:
        from_currency = st.selectbox(
            "From",
            currencies.keys()
        )

    with col2:
        to_currency = st.selectbox(
            "To",
            currencies.keys(),
            index=0
        )

    result = amount / rates[from_currency] * rates[to_currency]

    st.metric(
        "Converted Amount",
        f"{result:,.2f} {to_currency}"
    )

    st.divider()

    st.subheader("Today's Exchange Rates")

    for currency in currencies:
        st.write(
            f"**{currency}** — {rates[currency]:,.4f} "
            f"(per 1 USD)"
        )

    st.caption(
        f"Last updated: {data.get('time_last_update_utc', 'Unknown')}"
    )

    if st.button("🔄 Refresh rates"):
        st.cache_data.clear()
        st.rerun()

except Exception as error:
    st.error("Could not load exchange rates.")
    st.info("Please check your internet connection and try again.")
