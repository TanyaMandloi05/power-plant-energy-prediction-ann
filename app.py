from model import ANN
import torch
import streamlit as st
import joblib

# Sidebar
st.sidebar.markdown("""
<h2 style="
color:#00BFFF;
text-align:left;
font-weight:bold;
">
Project Information
</h2>
""", unsafe_allow_html=True)

st.sidebar.write("### Model")
st.sidebar.write("Artificial Neural Network (ANN)")

st.sidebar.write("### Framework")
st.sidebar.write("PyTorch")

st.sidebar.write("### Dataset")
st.sidebar.write("Combined Cycle Power Plant")

st.sidebar.write("### Developer")
st.sidebar.write("Tanya Mandloi")

# Create an ANN object
# input_size = 4 because our dataset has 4 input features (AT, V, AP, RH)
model = ANN(input_size=4)

print("ANN imported successfully!")

model.load_state_dict(torch.load("best_model.pt"))
scaler = joblib.load("scaler.pkl")

st.title("Power Plant Energy Prediction")
st.caption("Predict electrical energy output using a trained Artificial Neural Network.")
AT = st.number_input(
    "Ambient Temperature" ,
    min_value=1.0,
    max_value=40.0,
    value=20.0)

V = st.number_input(
    "Exhaust Vacuum (V)",
    min_value=25.0,
    max_value=82.0,
    value=45.0
)

AP = st.number_input(
    "Ambient Pressure (AP)",
    min_value=990.0,
    max_value=1035.0,
    value=1013.0
)

RH = st.number_input(
    "Relative Humidity (RH)",
    min_value=25.0,
    max_value=100.0,
    value=60.0
)


if st.button("Predict Energy output"):
    input_data = [[AT, V, AP, RH]]
    scaled_input = scaler.transform(input_data)
    input_tensor = torch.tensor(scaled_input, dtype=torch.float32)
    with torch.no_grad():
        prediction = model(input_tensor)

    st.success(f"Predicted Energy output: {prediction.item():.2f}Mw")