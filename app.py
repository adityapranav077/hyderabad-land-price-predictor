import streamlit as st
import pandas as pd
import joblib

# Load trained model
saved_data = joblib.load("models/land_price_model.pkl")
model = saved_data["model"]
feature_columns = saved_data["feature_columns"]

# Page settings
st.set_page_config(
    page_title="Hyderabad Land Price Predictor",
    page_icon="🏡",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}

.title {
    font-size: 36px;
    font-weight: bold;
    color: #16325c;
}

.subtitle {
    color: #64748b;
    font-size: 16px;
}

div.stButton > button {
    background-color: #16325c;
    color: white;
    border-radius: 8px;
    height: 45px;
    width: 100%;
    font-weight: bold;
}

div.stButton > button:hover {
    background-color: #24569a;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("🏡 Land Predictor")
st.sidebar.write("Hyderabad Real Estate Analytics")
page = st.sidebar.radio(
    "Navigation",
    ["Price Prediction", "About Project"]
)

if page == "Price Prediction":

    st.markdown(
        '<p class="title">Hyderabad Land Price Predictor</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Estimate land value using property characteristics.</p>',
        unsafe_allow_html=True
    )

    st.divider()

    # Input section
    st.subheader("Enter Property Details")

    col1, col2 = st.columns(2)

    with col1:
        locality = st.selectbox(
            "Select Locality",
            ["Gachibowli", "Miyapur", "Kukatpally",
             "Kondapur", "LB Nagar", "Uppal"]
        )

        area = st.number_input(
            "Land Area (square yards)",
            min_value=1.0,
            value=200.0
        )

    with col2:
        metro_distance = st.number_input(
            "Distance to Metro (km)",
            min_value=0.0,
            value=2.0
        )

        road_width = st.number_input(
            "Road Width (feet)",
            min_value=1.0,
            value=40.0
        )

    st.divider()

    if st.button("Predict Land Price"):

        input_data = pd.DataFrame(
            0, index=[0], columns=feature_columns
        )

        input_data["area_sq_yards"] = area
        input_data["distance_to_metro_km"] = metro_distance
        input_data["road_width_ft"] = road_width

        locality_column = "locality_" + locality

        if locality_column in feature_columns:

            input_data[locality_column] = 1

            price = model.predict(input_data)[0]
            total_price = price * area

            st.success("Prediction generated successfully!")

            result1, result2 = st.columns(2)

            result1.metric(
                "Price per Square Yard",
                f"₹{price:,.2f}"
            )

            result2.metric(
                "Estimated Total Land Value",
                f"₹{total_price:,.2f}"
            )

    st.caption(
        "Note: This is an educational prototype using fictional "
        "practice data, not verified Hyderabad market prices."
    )

elif page == "About Project":

    st.title("About This Project")

    st.write("""
    Hyderabad Land Price Predictor is a beginner-level
    Machine Learning project.

    Technologies used:

    - Python
    - Pandas
    - Matplotlib
    - Seaborn
    - Scikit-learn
    - Linear Regression
    - Streamlit

    The project estimates land prices using locality,
    land area, metro distance and road width.
    """)
