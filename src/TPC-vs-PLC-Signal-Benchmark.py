# -*- coding: utf-8 -*-
"""
Project: Talkative Power Conversion (TPC) vs. PLC Benchmarking
Reference: Hoeher, P. A., et al. (2025)
"""

import numpy as np
import matplotlib.pyplot as plt

# 1. Sampling Setup
fs = 2e6              # 2 MHz sampling frequency
duration = 0.002      # 2 ms
t = np.linspace(0, duration, int(fs * duration), endpoint=False)

# 2. Standard PLC Signal (Broadband Power Line Communication)
f_plc_carrier = 500e3  # 500 kHz carrier
bits_plc = np.random.choice([-1, 1], size=20) # 20 bits for PLC
samples_per_bit = len(t) // len(bits_plc)
plc_payload = np.repeat(bits_plc, samples_per_bit)
plc_signal = plc_payload[:len(t)] * np.sin(2 * np.pi * f_plc_carrier * t)

# 3. Talkative Power Conversion (TPC) - The "Talkative" Part
# In TPC, the converter modulates its switching frequency to send data
f_sw = 150e3           # Base switching frequency (150 kHz)
f_dev = 10e3           # Frequency deviation for data (10 kHz)
bits_tpc = np.random.choice([0, 1], size=10) # 10 bits for Converter Data
samples_per_bit_tpc = len(t) // len(bits_tpc)
tpc_payload = np.repeat(bits_tpc, samples_per_bit_tpc)[:len(t)]

# TPC Modulation: Frequency Shift Keying (FSK) on the converter's switching
# When bit=1, freq = f_sw + f_dev; when bit=0, freq = f_sw
tpc_signal = 0.6 * np.sin(2 * np.pi * (f_sw + tpc_payload * f_dev) * t)

# 4. Noise and Combination
snr_db = 20
noise_power = 10**(-snr_db / 10)
awgn = np.random.normal(0, np.sqrt(noise_power), len(t))

# The shared medium (Power Line) carrying both PLC and TPC signals
received_combined = plc_signal + tpc_signal + awgn

# 5. Spectral Analysis (FFT)
def get_spectrum(signal, fs):
    n = len(signal)
    mag = np.abs(np.fft.fft(signal)[:n//2]) * (2.0/n)
    freqs = np.fft.fftfreq(n, 1/fs)[:n//2]
    return freqs, mag

f_axis, spec_plc = get_spectrum(plc_signal, fs)
_, spec_tpc = get_spectrum(tpc_signal, fs)
_, spec_total = get_spectrum(received_combined, fs)

# 6. Visualization & Benchmarking
plt.close('all')
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 9))

# Time Domain: Highlighting the "Talkative" switching cycles
ax1.plot(t * 1e3, received_combined, color='gray', alpha=0.4, label='Combined Signal')
ax1.plot(t * 1e3, tpc_signal, color='red', linewidth=1.5, label='Talkative Converter (TPC)')
ax1.set_title("Time Domain: TPC Signal (Switching) vs. PLC", fontsize=12)
ax1.set_xlabel("Time (ms)")
ax1.set_ylabel("Amplitude")
ax1.set_xlim(0, 0.5) 
ax1.legend(loc='upper right')
ax1.grid(True, alpha=0.3)

# Frequency Domain: Benchmarking the interference
ax2.fill_between(f_axis / 1e3, spec_plc, color='blue', alpha=0.4, label='PLC Spectrum (500kHz)')
ax2.fill_between(f_axis / 1e3, spec_tpc, color='red', alpha=0.6, label='Talkative Converter Spectrum (150kHz)')
ax2.set_title("Frequency Domain: Spectrum Benchmarking", fontsize=12)
ax2.set_xlabel("Frequency (kHz)")
ax2.set_ylabel("Magnitude")
ax2.set_xlim(0, 800)
ax2.legend()
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

print("--- Benchmarking Completed: TPC and PLC signals generated and analyzed ---")