import streamlit as st

st.title("Meeting Room")

st.subheader("Meeting Room Application")

with st.form("meeting_room_form"):

    meeting_date = st.date_input(
        "Meeting Date"
    )

    start_time = st.time_input(
        "Start Time"
    )

    end_time = st.time_input(
        "End Time"
    )

    room = st.selectbox(
        "Meeting Room",
        [
            "Board Room",
            "Meeting Room 1",
            "Meeting Room 2",
            "Training Room"
        ]
    )

    purpose = st.text_area(
        "Purpose of Meeting"
    )

    submitted = st.form_submit_button(
        "Submit Application"
    )


if submitted:

    st.success(
        "Meeting Room application submitted successfully."
    )