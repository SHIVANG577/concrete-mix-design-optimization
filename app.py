import warnings
warnings.filterwarnings("ignore")

import streamlit as st
import pandas as pd
import numpy as np
import joblib

from scipy.optimize import differential_evolution

# ---------------------------------------------------
# Page Configuration
# ---------------------------------------------------

st.set_page_config(
    page_title="AI Concrete Mix Design Optimizer",
    page_icon="🏗️",
    layout="wide"
)

# ---------------------------------------------------
# Load Model
# ---------------------------------------------------

@st.cache_resource
def load_model():
    return joblib.load("model/best_model.pkl")

model = load_model()

# ---------------------------------------------------
# Load Dataset
# ---------------------------------------------------

df = pd.read_csv("Concrete Compressive Strength.csv")

# ---------------------------------------------------
# Feature Columns
# ---------------------------------------------------

feature_columns = [
    "Cement",
    "Blast Furnace Slag",
    "Fly Ash",
    "Water",
    "Superplasticizer",
    "Coarse Aggregate",
    "Fine Aggregate",
    "Age (day)"
]

# ---------------------------------------------------
# Custom CSS
# ---------------------------------------------------

st.markdown("""
<style>

.main-title{
    text-align:center;
    font-size:42px;
    font-weight:bold;
    color:#0077B6;
}

.sub-title{
    text-align:center;
    font-size:18px;
    color:gray;
    margin-bottom:30px;
}

.metric-box{
    background:#F7F9FC;
    border-radius:12px;
    padding:15px;
}

div.stButton > button{
    width:100%;
    height:55px;
    border-radius:12px;
    font-size:20px;
    font-weight:bold;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Title
# ---------------------------------------------------

st.markdown(
    "<p class='main-title'>🏗 AI Concrete Mix Design Optimizer</p>",
    unsafe_allow_html=True
)

st.markdown(
    "<p class='sub-title'>Machine Learning + Differential Evolution for Concrete Mix Optimization</p>",
    unsafe_allow_html=True
)

st.divider()

# ---------------------------------------------------
# Sidebar
# ---------------------------------------------------

with st.sidebar:

    st.header("Project Information")

    st.success("CatBoost Regressor")

    st.success("Differential Evolution")

    st.success("Engineering Constraints")

    st.divider()

    st.write("### Developed By")

    st.write("**Shivang Kumar**")

    st.write("IIT Ropar")

# ---------------------------------------------------
# User Inputs
# ---------------------------------------------------

st.subheader("Concrete Design Requirements")

col1, col2 = st.columns(2)

with col1:

    target_strength = st.number_input(
        "Target Compressive Strength (MPa)",
        min_value=15.0,
        max_value=100.0,
        value=40.0,
        step=1.0
    )

with col2:

    age = st.selectbox(
        "Concrete Age (Days)",
        [1,3,7,14,28,56,90,180,365],
        index=4
    )

st.write("")

optimize = st.button(
    "🚀 Optimize Concrete Mix",
    use_container_width=True
)

# ---------------------------------------------------
# Generate Optimization Bounds
# ---------------------------------------------------

bounds = []

for col in feature_columns[:-1]:

    bounds.append(
        (
            df[col].min(),
            df[col].max()
        )
    )


# ---------------------------------------------------
# Concrete Grade Function
# ---------------------------------------------------

def concrete_grade(strength):

    if strength < 20:
        return "Below M20"

    elif strength < 25:
        return "M20"

    elif strength < 30:
        return "M25"

    elif strength < 35:
        return "M30"

    elif strength < 40:
        return "M35"

    elif strength < 45:
        return "M40"

    elif strength < 50:
        return "M45"

    elif strength < 55:
        return "M50"

    elif strength < 60:
        return "M55"

    else:
        return "M60+"


# ---------------------------------------------------
# Run Optimization
# ---------------------------------------------------

if optimize:

    def objective(x):

        cement = x[0]
        slag = x[1]
        flyash = x[2]
        water = x[3]
        superplasticizer = x[4]
        coarse = x[5]
        fine = x[6]

        sample = pd.DataFrame(
            [[
                cement,
                slag,
                flyash,
                water,
                superplasticizer,
                coarse,
                fine,
                age
            ]],
            columns=feature_columns
        )

        predicted_strength = model.predict(sample)[0]

        # Target Strength Error
        strength_error = (
            predicted_strength - target_strength
        ) ** 2

        # Cement Penalty
        cement_penalty = 0.001 * cement

        # Water-Cement Ratio
        w_c_ratio = water / cement

        wc_penalty = 0

        if w_c_ratio < 0.35:

            wc_penalty = (0.35 - w_c_ratio) * 500

        elif w_c_ratio > 0.60:

            wc_penalty = (w_c_ratio - 0.60) * 500

        # Total Mix Weight
        total_mix = (
            cement
            + slag
            + flyash
            + water
            + superplasticizer
            + coarse
            + fine
        )

        mix_penalty = 0

        if total_mix < 2200:

            mix_penalty = (2200 - total_mix) * 0.5

        elif total_mix > 2500:

            mix_penalty = (total_mix - 2500) * 0.5

        loss = (
            strength_error
            + cement_penalty
            + wc_penalty
            + mix_penalty
        )

        return loss

    with st.spinner("Optimizing Concrete Mix..."):

        result = differential_evolution(
            objective,
            bounds,
            seed=42
        )

    best_mix = pd.DataFrame(
        [list(result.x) + [age]],
        columns=feature_columns
    )

    predicted_strength = model.predict(best_mix)[0]

    grade = concrete_grade(predicted_strength)

    cement = best_mix["Cement"].iloc[0]
    water = best_mix["Water"].iloc[0]

    w_c_ratio = water / cement

    total_mix = (
        best_mix["Cement"].iloc[0]
        + best_mix["Blast Furnace Slag"].iloc[0]
        + best_mix["Fly Ash"].iloc[0]
        + best_mix["Water"].iloc[0]
        + best_mix["Superplasticizer"].iloc[0]
        + best_mix["Coarse Aggregate"].iloc[0]
        + best_mix["Fine Aggregate"].iloc[0]
    )

    best_mix = best_mix.round(2)
        # ---------------------------------------------------
    # Display Results
    # ---------------------------------------------------

    st.success("✅ Optimization Completed Successfully!")

    st.divider()

    st.subheader("Optimized Concrete Mix")

    display_df = best_mix.T.rename(columns={0: "Quantity (kg/m³)"})

    st.dataframe(display_df, use_container_width=True)

    st.divider()

    st.subheader("Performance Summary")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Target Strength",
            f"{target_strength:.2f} MPa"
        )

    with col2:
        st.metric(
            "Predicted Strength",
            f"{predicted_strength:.2f} MPa"
        )

    with col3:
        st.metric(
            "Concrete Grade",
            grade
        )

    st.divider()

    st.subheader("Engineering Checks")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Water/Cement Ratio",
            f"{w_c_ratio:.3f}"
        )

        if 0.35 <= w_c_ratio <= 0.60:
            st.success("✔ Acceptable")
        else:
            st.error("✖ Outside recommended range")

    with col2:

        st.metric(
            "Total Mix Weight",
            f"{total_mix:.1f} kg/m³"
        )

        if 2200 <= total_mix <= 2500:
            st.success("✔ Practical Mix")
        else:
            st.warning("⚠ Outside practical range")

    st.divider()

    download_df = best_mix.copy()

    download_df["Predicted Strength (MPa)"] = round(predicted_strength,2)
    download_df["Target Strength (MPa)"] = target_strength
    download_df["Concrete Grade"] = grade
    download_df["Water/Cement Ratio"] = round(w_c_ratio,3)
    download_df["Total Mix Weight"] = round(total_mix,2)

    csv = download_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇ Download Optimized Mix",
        csv,
        "optimized_mix.csv",
        "text/csv",
        use_container_width=True
    )

    st.divider()

    st.caption(
        "Developed by Shivang Kumar | IIT Ropar | AI Concrete Mix Design Optimizer"
    )
    