import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Contract Review Classifier",
    layout="wide"
)

st.title("Contract Review Classifier")

st.write(
    "Paste contract text below to classify legal clauses."
)

contract_text = st.text_area(
    "Contract text",
    height=300
)

if st.button("Analyze Contract"):

    if contract_text.strip():

        # Replace this later with your real classifier
        results = pd.DataFrame({
            "Category": [
                "governing_law",
                "termination_for_convenience",
                "anti_assignment"
            ],
            "Confidence": [
                0.94,
                0.81,
                0.73
            ]
        })

        st.subheader("Results")
        st.dataframe(results, use_container_width=True)

    else:
        st.warning("Please enter contract text.")