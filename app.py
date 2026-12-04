import streamlit as st

st.title("Hello, lending project")
cutoff = st.slider("Approval cut-off (%)", 0, 100, 50)
st.write(f"You picked {cutoff}%")