import streamlit as st

# st.markdown("""
# <style>
# [data-testid="stHeadingWithActionElements"] {
#     text-align: center;
#     display: block;
#     width: 100%;
# }
# </style>
# """, unsafe_allow_html=True)

st.title("Dashboard", text_alignment="left")


st.markdown("""
<style>

[data-testid="stMetric"] {
    text-align: center;
}


[data-testid="stMetricLabel"] {
    width: 100%;
    display: flex;
    justify-content: center;
}


[data-testid="stMetricValue"] {
    width: 100%;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)


col1, col2, col3 = st.columns(3, border=True)

with col1:
    st.metric(
        label="Unread Notification",
        value=0
    )

with col2:
    st.metric(
        label="Pending Application",
        value=5
    )

with col3:
    st.metric(
        label="Pending Approval",
        value=1
    )


st.subheader("System Info")

st.write("Last Login: 20 Nov 2026 11:21:28")
st.write("Profile Pending Update: 0")

st.link_button(
    label="Go to Google",
    url="https://mexim.sharepoint.com/sites/Dept_InformationTechnology/Shared%20Documents/Copilot%20Studio%20Agents?id=%2Fsites%2FDept%5FInformationTechnology%2FShared%20Documents%2FCopilot%20Studio%20Agents%2FTanya%20Banking%2Eagent&parent=%2Fsites%2FDept%5FInformationTechnology%2FShared%20Documents%2FCopilot%20Studio%20Agents"
)

st.markdown("[Visit Google](https://www.google.com)")

st.page_link(
    page="https://www.google.com",
    label="Visit Google",
    icon="🌐"
)

col1, col2, col3 = st.columns(3)

with col1:
    st.link_button(label="Application Form", url="https://www.google.com",use_container_width=True)

with col2:
    st.link_button("Dashboard", "https://www.microsoft.com")

with col3:
    st.link_button("Reports", "https://www.python.org")