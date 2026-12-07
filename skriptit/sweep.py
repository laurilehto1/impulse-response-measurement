import numpy as np
from scipy.io import wavfile

fs = 48000
T = 15
f1, f2 = 20, 20000
t = np.arange(int(T * fs)) / fs

L = T / np.log(f2 / f1)
sweep = np.sin(2 * np.pi * f1 * L * (np.exp(t / L) - 1))
sweep = sweep * 0.5

# 3s hiljaisuutta sweepin jälkeen
out = np.concatenate([sweep, np.zeros(3 * fs)])
wavfile.write("sweep/sweep.wav", fs, out.astype(np.float32))

#käänteissuodin
käänteissuodin = sweep[::-1] / np.exp(t / L)
np.save("sweep/käänteissuodin.npy", käänteissuodin)
