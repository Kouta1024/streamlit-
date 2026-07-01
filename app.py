import streamlit as st
import pandas as pd
st.title("My First Streamlit App")
data = {
"Name": ["Alice", "Bob", "Charlie"],
"Score": [85, 92, 78],
"Passed": [True, True, False]
}
df = pd.DataFrame(data)
st.subheader("Student Scores")
st.dataframe(df)
