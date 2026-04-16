# ⚡ TPC vs PLC Signal Benchmarking

## 📖 Overview
This project presents a simulation and benchmarking analysis of:

- **Talkative Power Conversion (TPC)**
- **Power Line Communication (PLC)**

The goal is to investigate how power converters can **transmit data through switching behavior** and how this interacts with conventional PLC signals.

---

## 🎯 Objectives

- Simulate PLC signal transmission (sinusoidal carrier)
- Implement TPC using Frequency Shift Keying (FSK)
- Analyze interference in a shared power line medium
- Compare signals in both time and frequency domains

---

## ⚙️ System Description

### 🔌 PLC
- Carrier-based communication (500 kHz)
- Digital data mapped to sinusoidal waveform

### ⚡ TPC (Talkative Power Conversion)
- Data embedded in switching frequency
- FSK modulation:
  - Bit 0 → base switching frequency
  - Bit 1 → frequency deviation applied

---

## 📊 Results

### Time Domain
- TPC signal clearly visible within switching cycles
- Combined signal shows interaction of PLC and converter

### Frequency Domain
- Distinct spectral regions:
  - PLC around 500 kHz
  - TPC around 150 kHz
- Interference behavior observable

---

## 🖥️ How to Run

```bash
pip install -r requirements.txt
python main.py
📈 Output
Time-domain signal visualization
Frequency-domain spectrum comparison
🧠 Technologies Used
Python
NumPy
Matplotlib
📚 Reference

Hoeher, P. A., et al. (2025)
Talkative Power Conversion concept

👩‍💻 Author

Sepide Khoshnood
Electrical & Electronics Engineering (MSc)

🚀 Future Work
Add BER analysis
OFDM-based PLC modeling
Real converter modeling
Machine learning for interference detection