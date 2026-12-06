import streamlit as st

st.set_page_config(
    page_title="eFMS",
    page_icon="🏢",
    layout="wide"
)

# Define pages
home_page = st.Page(
    "home.py", # "pages/home.py",
    title="HOME",
    icon=":material/home:",
    default=True
)

meeting_room_page = st.Page(
    "meeting_room.py", # "pages/meeting_room.py",
    title="Meeting Room",
    icon=":material/meeting_room:"
)

# Horizontal navigation
pg = st.navigation(
    {
        "": [
            home_page
        ],
        "FACILITIES": [
            meeting_room_page
        ]
    },
    position="top"
)

# Load selected page
pg.run()
