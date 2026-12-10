
import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import math

# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Smart Lab Preparation System",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# 2. LIGHT PASTEL DESIGN
# =========================================================

st.markdown("""
<style>

.stApp {
    background-color: #F8FCFA;
    color: #425B57;
}

.block-container {
    max-width: 1250px;
    padding: 2rem 2rem 3rem;
}

h1 {
    color: #356F63 !important;
    font-weight: 750 !important;
}

h2, h3 {
    color: #477C70 !important;
    font-weight: 700 !important;
}

p, label {
    color: #526B65;
}

[data-testid="stSidebar"] {
    background-color: #EAF7F1;
}

[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #DCEFE7;
    border-radius: 14px;
    padding: 16px;
}

.stButton button {
    background-color: #A8DCC8;
    color: #315E52;
    border: 1px solid #A8DCC8;
    border-radius: 10px;
    font-weight: 600;
}

.stButton button:hover {
    background-color: #C9EBDD;
    color: #315E52;
}

.stNumberInput input,
.stTextInput input {
    background-color: #FFFFFF;
    color: #425B57;
    border-radius: 9px;
}

[data-testid="stAlert"] {
    background-color: #FFFFFF;
    border: 1px solid #DCEFE7;
    border-radius: 14px;
}

[data-testid="stAlert"] p {
    color: #425B57;
}

.lab-card {
    min-height: 145px;
    padding: 24px;
    margin-bottom: 16px;
    border-radius: 17px;
    border: 1px solid #E3EEE8;
    box-shadow: 0 4px 12px rgba(100, 140, 120, 0.06);
}

.lab-card h3 {
    color: #356F63 !important;
    font-size: 21px;
    margin-bottom: 12px;
}

.lab-card p {
    color: #60736D !important;
    font-size: 15px;
}

.buffer-card {
    background-color: #EAF7F1;
}

.converter-card {
    background-color: #EAF3FF;
}

.media-card {
    background-color: #FFF4E8;
}

.growth-card {
    background-color: #F5EEFF;
}

hr {
    border-color: #E0EEE7;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# 3. NAVIGATION
# =========================================================

st.sidebar.title("🧪 Smart Lab")
st.sidebar.caption("Your Digital Laboratory Assistant")

module = st.sidebar.selectbox(
    "Choose a Module",
    [
        "Home",
        "Buffer Preparation",
        "Unit Converter",
        "Media Preparation",
        "Microbial Growth Simulator"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Smart Lab | Biotechnology Education")


# =========================================================
# 4. HOME DASHBOARD
# =========================================================

if module == "Home":

    st.title("🧪 Smart Lab Preparation System")

    st.subheader("Your Digital Laboratory Assistant")

    st.write(
        "Simplifying biotechnology laboratory calculations, "
        "culture media preparation and microbial growth analysis."
    )

    st.divider()

    st.header("Laboratory Modules")

    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.markdown("""
        <div class="lab-card buffer-card">
            <h3>🧪 Buffer Preparation</h3>
            <p>Calculate buffer pH, concentrations and reagent quantities.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="lab-card converter-card">
            <h3>📏 Unit Converter</h3>
            <p>Convert common scientific and laboratory units.</p>
        </div>
        """, unsafe_allow_html=True)

    col3, col4 = st.columns(2, gap="large")

    with col3:
        st.markdown("""
        <div class="lab-card media-card">
            <h3>🧫 Media Preparation</h3>
            <p>Calculate culture medium quantities for laboratory use.</p>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown("""
        <div class="lab-card growth-card">
            <h3>📈 Microbial Growth Simulator</h3>
            <p>Visualize theoretical microbial growth using OD600 data.</p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.header("About Smart Lab")

    st.write(
        "Smart Lab Preparation System is an educational "
        "biotechnology application designed to simplify "
        "laboratory calculations, media preparation and "
        "mathematical microbial growth simulation."
    )

    st.caption(
        "Educational software. Verify calculations and "
        "follow validated laboratory procedures."
    )


# =========================================================
# 5. BUFFER PREPARATION CALCULATOR
# =========================================================

elif module == "Buffer Preparation":

    st.title("🧪 Buffer Preparation Calculator")

    st.write(
        "Calculate theoretical acid/base proportions and "
        "reagent quantities using the Henderson–Hasselbalch equation."
    )

    st.subheader("Buffer Parameters")

    col1, col2 = st.columns(2)

    with col1:

        target_ph = st.number_input(
            "Target pH",
            min_value=0.0,
            max_value=14.0,
            value=7.4,
            step=0.1
        )

        pka = st.number_input(
            "pKa value",
            min_value=0.01,
            max_value=14.0,
            value=7.2,
            step=0.1
        )

        total_concentration = st.number_input(
            "Total buffer concentration (mM)",
            min_value=0.01,
            value=100.0,
            step=5.0
        )

    with col2:

        volume_ml = st.number_input(
            "Final buffer volume (mL)",
            min_value=1.0,
            value=500.0,
            step=50.0
        )

        acid_mw = st.number_input(
            "Acid form molecular weight (g/mol)",
            min_value=0.01,
            value=120.0,
            step=1.0
        )

        base_mw = st.number_input(
            "Base form molecular weight (g/mol)",
            min_value=0.01,
            value=142.0,
            step=1.0
        )

    if st.button("Calculate Buffer"):

        ratio = 10 ** (target_ph - pka)

        acid_fraction = 1 / (1 + ratio)
        base_fraction = ratio / (1 + ratio)

        total_moles = (
            total_concentration * volume_ml / 1000000
        )

        acid_moles = total_moles * acid_fraction
        base_moles = total_moles * base_fraction

        acid_mass = acid_moles * acid_mw
        base_mass = base_moles * base_mw

        st.divider()

        st.subheader("Buffer Calculation Results")

        c1, c2 = st.columns(2)

        c1.metric(
            "Acid form quantity",
            f"{acid_mass:.4f} g"
        )

        c2.metric(
            "Base form quantity",
            f"{base_mass:.4f} g"
        )

        st.write(
            f"**Base/Acid ratio:** {ratio:.4f}"
        )

        st.write(
            f"**Total buffer moles:** {total_moles:.6f} mol"
        )

        st.write(
            f"**Acid fraction:** {acid_fraction * 100:.2f}%"
        )

        st.write(
            f"**Base fraction:** {base_fraction * 100:.2f}%"
        )

        st.success("Buffer quantities calculated successfully.")

        st.info(
            "These are theoretical starting quantities. "
            "The calculation assumes a monoprotic conjugate acid/base "
            "pair, compatible molecular weights and ideal "
            "Henderson–Hasselbalch behaviour. Verify the chemical "
            "forms, hydrates, purity and final pH experimentally."
        )


# =========================================================
# 6. UNIT CONVERTER
# =========================================================

elif module == "Unit Converter":

    st.title("📏 Scientific Unit Converter")

    st.write(
        "Convert common scientific and laboratory measurements."
    )

    conversion_type = st.selectbox(
        "Select Conversion Category",
        [
            "Mass",
            "Volume",
            "Length",
            "Amount of Substance",
            "Concentration"
        ]
    )

    conversion_options = {

        "Mass": {
            "mg to g": 0.001,
            "g to mg": 1000,
            "g to kg": 0.001,
            "kg to g": 1000
        },

        "Volume": {
            "mL to L": 0.001,
            "L to mL": 1000,
            "µL to mL": 0.001,
            "mL to µL": 1000
        },

        "Length": {
            "mm to cm": 0.1,
            "cm to mm": 10,
            "cm to m": 0.01,
            "m to cm": 100
        },

        "Amount of Substance": {
            "mmol to mol": 0.001,
            "mol to mmol": 1000,
            "µmol to mmol": 0.001,
            "mmol to µmol": 1000
        },

        "Concentration": {
            "mM to M": 0.001,
            "M to mM": 1000,
            "µM to mM": 0.001,
            "mM to µM": 1000
        }
    }

    selected_conversion = st.selectbox(
        "Choose Conversion",
        list(conversion_options[conversion_type].keys())
    )

    input_value = st.number_input(
        "Enter Value",
        value=100.0
    )

    if st.button("Convert"):

        factor = conversion_options[conversion_type][
            selected_conversion
        ]

        result = input_value * factor

        st.divider()

        st.subheader("Conversion Result")

        st.metric(
            "Converted Value",
            f"{result:.6f}"
        )

        st.success(
            f"{input_value:g} {selected_conversion.split(' to ')[0]} "
            f"= {result:g} {selected_conversion.split(' to ')[1]}"
        )


# =========================================================
# 7. MEDIA PREPARATION CALCULATOR
# =========================================================

elif module == "Media Preparation":

    st.title("🧫 Culture Media Preparation Calculator")

    st.write(
        "Calculate the quantity of dehydrated culture medium "
        "required for a specified preparation volume."
    )

    media_options = {
        "LB Broth": 25.0,
        "Nutrient Broth": 13.0,
        "Nutrient Agar": 28.0,
        "Custom Medium": 25.0
    }

    medium = st.selectbox(
        "Select Culture Medium",
        list(media_options.keys())
    )

    col1, col2 = st.columns(2)

    with col1:

        volume_ml = st.number_input(
            "Required volume (mL)",
            min_value=1.0,
            value=500.0,
            step=100.0
        )

    with col2:

        concentration = st.number_input(
            "Medium concentration (g/L)",
            min_value=0.01,
            value=media_options[medium],
            step=0.5
        )

    st.caption(
        "Check the concentration against the exact manufacturer's label."
    )

    if st.button("Calculate Media Quantity"):

        volume_l = volume_ml / 1000

        required_mass = concentration * volume_l

        st.divider()

        st.subheader("Preparation Results")

        st.metric(
            "Required dehydrated medium",
            f"{required_mass:.3f} g"
        )

        st.metric(
            "Final preparation volume",
            f"{volume_ml:.1f} mL"
        )

        st.write(f"**Selected medium:** {medium}")

        st.write(
            f"**Specified concentration:** {concentration:.2f} g/L"
        )

        st.success(
            f"Weigh {required_mass:.3f} g of {medium} "
            f"for {volume_ml:.1f} mL."
        )

        st.subheader("Preparation Procedure")

        st.write("1. Measure the required dehydrated medium.")
        st.write("2. Add it to distilled water.")
        st.write("3. Mix until dissolved.")
        st.write("4. Adjust to the specified final volume.")
        st.write(
            "5. Sterilize according to the manufacturer's "
            "instructions and laboratory SOP."
        )

        if medium == "Nutrient Agar":

            st.info(
                "Follow the manufacturer's instructions for "
                "agar dissolution, sterilization and pouring."
            )

        st.warning(
            "Default concentrations are illustrative examples. "
            "Different manufacturers and formulations may differ. "
            "Always follow the product label and laboratory SOP."
        )


# =========================================================
# 8. MICROBIAL GROWTH SIMULATOR
# =========================================================

elif module == "Microbial Growth Simulator":

    st.title("📈 Microbial Growth Simulator")

    st.write(
        "Visualize theoretical microbial growth using "
        "a logistic mathematical model."
    )

    st.subheader("Simulation Parameters")

    col1, col2 = st.columns(2)

    with col1:

        initial_od = st.number_input(
            "Initial OD600",
            min_value=0.001,
            value=0.05,
            step=0.01
        )

        maximum_od = st.number_input(
            "Maximum OD600",
            min_value=0.01,
            value=2.0,
            step=0.1
        )

        growth_rate = st.number_input(
            "Specific growth rate (per hour)",
            min_value=0.001,
            value=0.5,
            step=0.05
        )

    with col2:

        duration = st.number_input(
            "Simulation duration (hours)",
            min_value=1,
            value=24,
            step=1
        )

        interval = st.number_input(
            "Time interval (hours)",
            min_value=0.1,
            value=1.0,
            step=0.5
        )

        glucose = st.number_input(
            "Glucose concentration (g/L)",
            min_value=0.0,
            value=10.0,
            step=1.0
        )

    if initial_od >= maximum_od:

        st.error(
            "Initial OD600 must be lower than maximum OD600."
        )

    elif st.button("Simulate Microbial Growth"):

        time = np.arange(
            0,
            duration + interval / 2,
            interval
        )

        od_values = maximum_od / (
            1 + (
                (maximum_od - initial_od) / initial_od
            ) * np.exp(-growth_rate * time)
        )

        st.divider()

        st.subheader("Microbial Growth Curve")

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=time,
                y=od_values,
                mode="lines+markers",
                name="Simulated OD600",
                line=dict(width=3)
            )
        )

        fig.update_layout(
            title="Theoretical Microbial Growth Curve",
            xaxis_title="Time (hours)",
            yaxis_title="Optical Density (OD600)",
            template="plotly_white",
            paper_bgcolor="#F8FCFA",
            plot_bgcolor="#FFFFFF",
            font=dict(color="#425B57")
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        c1, c2 = st.columns(2)

        c1.metric(
            "Initial OD600",
            f"{od_values[0]:.3f}"
        )

        c2.metric(
            "Final OD600",
            f"{od_values[-1]:.3f}"
        )

        st.subheader("Simulation Data")

        growth_data = pd.DataFrame({
            "Time (hours)": time,
            "OD600": np.round(od_values, 4)
        })

        st.dataframe(
            growth_data,
            use_container_width=True
        )

        csv_data = growth_data.to_csv(index=False)

        st.download_button(
            "Download Growth Data CSV",
            data=csv_data,
            file_name="microbial_growth_data.csv",
            mime="text/csv"
        )

        st.info(
            f"Glucose input recorded: {glucose} g/L. "
            "It does not directly affect this mathematical model."
        )

        st.warning(
            "This is a theoretical logistic simulation, "
            "not an experimentally validated microbial growth "
            "prediction or trained machine-learning model."
        )


# =========================================================
# 9. FOOTER
# =========================================================

st.divider()

st.markdown(
    """
    <div style="
        text-align:center;
        padding:15px;
        color:#71877F;
        font-size:13px;
    ">
        🧪 Smart Lab Preparation System<br>
        Biotechnology Educational Application
    </div>
    """,
    unsafe_allow_html=True
)