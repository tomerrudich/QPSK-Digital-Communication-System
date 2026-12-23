import numpy as np
import matplotlib.pyplot as plt
from scipy.special import erfc
from Pulse_shapping import rrc_filter, upsample

def qpsk_modulate(bits):
    mapping = {
        (0, 0): 1 + 1j,
        (0, 1): -1 + 1j,
        (1, 1): -1 - 1j,
        (1, 0): 1 - 1j,
    }

    symbols = np.reshape(bits, (-1, 2))
    return np.array([
        mapping[tuple(pair)]
        for pair in symbols
    ], dtype=complex)


def awgn_channel(symbols, snr_db):
    snr_linear = 10 ** (snr_db / 10)
    noise_variance_per_dimension = 1 /  (snr_linear * 2)
    noise = np.random.normal(0, np.sqrt(noise_variance_per_dimension), symbols.shape) + 1j * np.random.normal(0, np.sqrt(noise_variance_per_dimension), symbols.shape)
    return symbols + noise


def qpsk_demodulate(received_symbols):
    mapping = {
        (1, 1): (0, 0),
        (-1, 1): (0, 1),
        (-1, -1): (1, 1),
        (1, -1): (1, 0),
    }
    bits = np.array([
        mapping[(np.sign(symbol.real), np.sign(symbol.imag))]
        for symbol in received_symbols
    ])
    bits = bits.flatten()
    return bits

def calculate_ber(transmitted_bits, received_bits):
    return np.mean(transmitted_bits != received_bits)

def theoretical_ber_qpsk(snr_db):
    snr_linear = 10 ** (snr_db / 10)
    return 0.5 * erfc(np.sqrt(snr_linear))

bits = np.random.randint(0, 2, int(1e6))
modulated_symbols = qpsk_modulate(bits)
# ber_values = []
# theoretical_ber_values = []
# for snr_db in [0, 5, 10, 15, 20]:
#     received_symbols = awgn_channel(modulated_symbols, snr_db=snr_db)
#     plt.figure()
#     plt.scatter(received_symbols.real, received_symbols.imag, color='blue', alpha=0.5)
#     plt.title(f'QPSK Constellation with AWGN (SNR = {snr_db} dB)')
#     plt.xlabel('In-phase')
#     plt.ylabel('Quadrature')
#     plt.grid(True)
#     plt.axis('equal')
#     demodulated_bits = qpsk_demodulate(received_symbols)
#     ber = calculate_ber(bits, demodulated_bits)
#     ber_values.append(ber)
#     theoretical_ber_qpsk_value = theoretical_ber_qpsk(snr_db)
#     theoretical_ber_values.append(theoretical_ber_qpsk_value)
#     print(f'Bit Error Rate (BER) at SNR = {snr_db} dB: {ber}')
#     print(f'Theoretical Bit Error Rate (BER) at SNR = {snr_db} dB: {theoretical_ber_qpsk_value}')
#     plt.savefig(f"results/qpsk_constellation_snr_{snr_db}.png")

# plt.show()
# plt.figure()
# plt.semilogy([0, 5, 10, 15, 20], ber_values, marker='o')
# plt.semilogy([0, 5, 10, 15, 20], theoretical_ber_values, marker='s')
# plt.title('Bit Error Rate (BER) vs SNR for QPSK')
# plt.xlabel('SNR (dB)')
# plt.ylabel('BER')
# plt.grid(True)
# plt.legend(['Simulated BER', 'Theoretical BER'])
# plt.savefig("results/qpsk_ber_vs_snr.png")
# plt.show()

upsampled_symbols = upsample(modulated_symbols, samples_per_symbol=8)
rrc_filter_coeffs = rrc_filter(beta=0.35, span=8, samples_per_symbol=8)
shaped_signal = np.convolve(upsampled_symbols, rrc_filter_coeffs, mode='same')

# plt.figure()
# plt.plot(shaped_signal[100:200].real, label='Real')
# plt.plot(shaped_signal[100:200].imag, label='Imaginary')
# plt.title('Pulse Shaped QPSK Signal')
# plt.xlabel('Sample Index')
# plt.ylabel('Amplitude')
# plt.legend()
# plt.grid(True)
# plt.savefig("results/pulse_shaped_qpsk_signal.png")
# plt.show()