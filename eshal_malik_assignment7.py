import streamlit as st
import pandas as pd

# Title
st.title("Student Portal")

# name Input
name = st.text_input("Enter your name")

if name:
    st.write(f"hello {name}!")

# Number Input
age = st.number_input("Enter your age", min_value=5, max_value=100)

# Select Box
grade = st.selectbox(
    "Select your grade",
    ["Grade 8", "Grade 9", "Grade 10", "Grade 11", "Grade 12"]
)

# File Uploader (CSV)
uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file is not None:
    data = pd.read_csv(uploaded_file)
    st.write("CSV File Data:")
    st.dataframe(data)

# Button
if st.button("Submit"):
    st.success("Form submitted successfully!")
    st.write("Name:", name)
    st.write("Age:", age)
    st.write("Grade:", grade)
