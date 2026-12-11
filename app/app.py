import sys
from pathlib import Path

import pandas as pd
import streamlit as st

# Project paths

ROOT = Path(__file__).resolve().parents[1]

# Allow Python to import cuad_classifier.py
# from the project root
sys.path.insert(0, str(ROOT))

from cuad_classifier import CUADClassifier


MODEL_ROOT = (
    ROOT
    / "notebooks"
    / "october_task4_outputs"
    / "full_weighted"
)

THRESHOLD_FILE = (
    ROOT
    / "notebooks"
    / "october_task8_outputs"
    / "task8_frozen_thresholds.csv"
)


# Categories

FINAL_IDS = [
    "governing_law",
    "renewal_term",
    "revenue_profit_sharing",
    "cap_on_liability",
    "uncapped_liability",
    "termination_for_convenience",
    "anti_assignment",
    "audit_rights",
    "license_grant",
    "exclusivity",
]


# Load classifier

@st.cache_resource
def load_classifier():

    threshold_df = pd.read_csv(THRESHOLD_FILE)

    classifier = CUADClassifier.from_run(
        MODEL_ROOT,
        seed=42,
        thresholds=threshold_df,
        categories=FINAL_IDS
    )

    return classifier


# Streamlit UI

st.set_page_config(
    page_title="Contract Review Classifier",
    layout="wide"
)

st.title("Contract Review Classifier")

st.write(
    "Paste contract text below to classify legal clauses."
)


# Load model once
clf = load_classifier()


contract_text = st.text_area(
    "Contract text",
    height=300,
    placeholder=(
        "Example: This Agreement shall be governed "
        "by the laws of the State of California."
    )
)


# Analyze

if st.button("Analyze Contract"):

    if contract_text.strip():

        with st.spinner("Analyzing contract..."):

            score_output = clf.score(
                contract_text,
                batch_size=1
            )

            category_results = score_output[0]

            results = pd.DataFrame(
                category_results
            )

            results = results.rename(
                columns={
                    "category_id": "Category",
                    "score": "Confidence",
                    "threshold": "Threshold",
                    "predicted": "Detected"
                }
            )

            # Convert probabilities to percentages
            results["Confidence"] = (
                results["Confidence"] * 100
            ).round(1)

            results["Threshold"] = (
                results["Threshold"] * 100
            ).round(1)

            # Detected categories first
            results = results.sort_values(
                ["Detected", "Confidence"],
                ascending=[False, False]
            )


        # Detected clauses
       
        detected = results[
            results["Detected"] == True
        ]

        st.subheader("Classification Results")

        if len(detected) > 0:

            st.success(
                f"{len(detected)} clause category/categories detected."
            )

            for _, row in detected.iterrows():

                category_name = (
                    row["Category"]
                    .replace("_", " ")
                    .title()
                )

                st.markdown(
                    f"### {category_name}"
                )

                st.write(
                    f"Confidence: **{row['Confidence']}%**"
                )

                st.progress(
                    int(row["Confidence"])
                )

        else:

            st.info(
                "No clause categories passed their classification thresholds."
            )


        # All model scores

        with st.expander(
            "View all category scores"
        ):

            display_results = (
                results.copy()
            )

            display_results["Category"] = (
                display_results["Category"]
                .str.replace("_", " ")
                .str.title()
            )

            st.dataframe(
                display_results[
                    [
                        "Category",
                        "Confidence",
                        "Threshold",
                        "Detected"
                    ]
                ],
                use_container_width=True,
                hide_index=True
            )


    else:

        st.warning(
            "Please enter contract text."
        )