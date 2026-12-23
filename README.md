# QPSK Digital Communication System

## Overview
A Python-based simulation of a Quadrature Phase Shift Keying (QPSK) digital communication system.

The project explores digital modulation, transmission over an Additive White Gaussian Noise (AWGN) channel, symbol detection, and pulse shaping using a Root Raised Cosine (RRC) filter.

## Implemented Features

- QPSK modulation and demodulation
- AWGN channel simulation
- Bit Error Rate (BER) calculation
- Theoretical vs. simulated BER comparison
- Root Raised Cosine (RRC) filter implementation
- Symbol upsampling and pulse shaping

## Results

### QPSK Constellation
![QPSK Constellation](results/qpsk_constellation_snr_10.png)

### Theoretical vs. Practical BER
![QPSK Constellation](results/qpsk_ber_vs_snr.png)

### Pulse Shaped Signal
![Pulse Shaped Signal](results/pulse_shaped_qpsk_signal.png)

## Technologies
- Python
- NumPy
- SciPy
- Matplotlib

## Project Status
In progress. Further development will include matched filtering, symbol recovery, and synchronization.