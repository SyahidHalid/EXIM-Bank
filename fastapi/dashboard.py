import streamlit as st
import requests


st.title("Banking Portfolio Dashboard")

response = requests.get(
    "http://127.0.0.1:8000/portfolio",
    timeout=10
)

if response.status_code == 200:

    data = response.json()

    col1, col2, col3 = st.columns(3,border=True,width="stretch")

    col1.metric(
        "Total Accounts",
       data["total_accounts"]
    )

    col2.metric(
        "Total Exposure",
        f"RM {data['total_exposure']:,.2f}"
    )

    col3.metric(
        label="Impaired Accounts",
        value=data["impaired_accounts"]
    )
else:
    st.error("Unable to retrieve portfolio data.")


#    streamlit run dashboard.py