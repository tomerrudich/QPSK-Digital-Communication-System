import numpy as np
import matplotlib.pyplot as plt

def rrc_filter(beta, span, samples_per_symbol):

    # Express time in symbol periods, rather than raw sample indices.
    t = np.arange(-span * samples_per_symbol //2,
                  span * samples_per_symbol //2 + 1, dtype=float) / samples_per_symbol

    if beta == 0:
        h = np.sinc(t)
    else:
        h = np.empty_like(t)
        at_zero = np.isclose(t, 0.0)
        at_singularity = np.isclose(np.abs(t), 1 / (4 * beta))
        regular = ~(at_zero | at_singularity)

        # Evaluate the general expression only where its denominator is nonzero.
        h[regular] = (
            np.sin(np.pi * t[regular] * (1 - beta))
            + 4 * beta * t[regular] * np.cos(np.pi * t[regular] * (1 + beta))
        ) / (
            np.pi * t[regular] * (1 - (4 * beta * t[regular]) ** 2)
        )

        h[at_zero] = 1 + beta * (4 / np.pi - 1)

        h[at_singularity] = (beta / np.sqrt(2)) * (
            (1 + 2 / np.pi) * np.sin(np.pi / (4 * beta))
            + (1 - 2 / np.pi) * np.cos(np.pi / (4 * beta))
        )

    h = h / np.sqrt(np.sum(h**2))

    return h

def upsample(symbols, samples_per_symbol):
    upsampled = np.zeros(len(symbols) * samples_per_symbol, dtype=complex)
    upsampled[::samples_per_symbol] = symbols
    return upsampled

beta = 0.35
span = 8
samples_per_symbol = 8

rrc_filter_coeffs = rrc_filter(beta, span, samples_per_symbol)
# plt.figure()
# plt.plot(rrc_filter_coeffs)
# plt.xlabel('Sample Index')
# plt.ylabel('Amplitude')
# plt.title('RRC Filter Response')
# plt.grid(True)
# plt.savefig("results/rrc_filter.png")
# plt.show()


# print(rrc_filter_coeffs == rrc_filter_coeffs[::-1])  # Check for symmetry
# print(np.sum(rrc_filter_coeffs**2))  # Check for unit energy
# print(len(rrc_filter_coeffs))  # Check the length of the filter

# symbols = np.array([1+1j, -1+1j, 1-1j])
# print(upsample(symbols, samples_per_symbol))
