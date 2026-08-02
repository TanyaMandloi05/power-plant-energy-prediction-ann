# ⚡ Power Plant Energy Prediction using Artificial Neural Networks

## 📌 Project Overview

This project predicts the electrical energy output (MW) of a Combined Cycle Power Plant using an Artificial Neural Network (ANN) built with PyTorch.

The trained model is deployed as an interactive web application using Streamlit.

---

## 🚀 Features

- Predict power plant energy output
- Interactive Streamlit web application
- PyTorch ANN model
- StandardScaler preprocessing
- Model deployment
- User-friendly interface

---

## 🛠️ Technologies Used

- Python
- PyTorch
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Matplotlib

---

## 📂 Project Structure

```
Power_Plant/
│
├── app.py
├── model.py
├── best_model.pt
├── scaler.pkl
├── powerplant_data.csv
├── requirements.txt
├── README.md
├── images/
└── 2ANN_Regression.ipynb
```

---

## 📊 Dataset

Combined Cycle Power Plant Dataset

Input Features:

- Ambient Temperature (AT)
- Exhaust Vacuum (V)
- Ambient Pressure (AP)
- Relative Humidity (RH)

Target:

- Electrical Energy Output (PE)

---

## 🧠 Model Architecture

Input Layer (4 Features)

↓

Hidden Layer (6 Neurons + ReLU)

↓

Hidden Layer (6 Neurons + ReLU)

↓

Output Layer (1 Neuron)

---

## ▶️ Run Locally

```bash
pip install -r requirements.txt

streamlit run app.py
```

---

## 📷 Application Screenshot

(Add your Streamlit screenshot here.)

---

## 👩‍💻 Developer

**Tanya Mandloi**