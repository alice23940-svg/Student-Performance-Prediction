# Input fields with arrows and initially empty
import streamlit as st
study_hours = st.number_input(
    "Study Hours",
    min_value=0.0,
    step=0.5,
    value=None,
    placeholder="Enter study hours"
)

attendance = st.number_input(
    "Attendance (%)",
    min_value=0.0,
    max_value=100.0,
    step=1.0,
    value=None,
    placeholder="Enter attendance"
)

previous_marks = st.number_input(
    "Previous Marks",
    min_value=0.0,
    max_value=100.0,
    step=1.0,
    value=None,
    placeholder="Enter previous marks"
)