
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="SiliconPilot",
    page_icon="⚡",
    layout="wide"
)

# Application title
st.title("⚡ SiliconPilot")

st.subheader("AI-Powered ECE Engineering Copilot")

st.write(
    "Welcome to SiliconPilot! "
    "Your intelligent assistant for electronics engineering."
)

st.info(
    "Our engineering laboratories are currently under development."
)

st.markdown("### Available Engineering Modules")

col1, col2 = st.columns(2)

with col1:
    st.markdown("#### Digital Hardware Lab")
    st.write("Verilog generation and simulation.")

    st.markdown("#### Embedded Systems Lab")
    st.write("Microcontroller and protocol analysis.")

with col2:
    st.markdown("#### Circuit Simulation Lab")
    st.write("Circuit calculations and simulation.")

    st.markdown("#### Signal Processing Lab")
    st.write("Waveform and signal analysis.")

st.success("SiliconPilot workspace initialized!")
