import numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly, fftconvolve
import matplotlib.pyplot as plt
import os

tiedostot = [
    "aanet/aanitys/02-U249 Sweep Pos 1-2.wav",
    "aanet/aanitys/04-U249 Sweep Pos 2-261119_1521.wav",
    "aanet/aanitys/06-U249 Sweep Pos 3-261119_1525.wav",
    "aanet/aanitys/08-Käytävä Sweep Pos 1-261119_1539.wav",
    "aanet/aanitys/10-Käytävä Sweep Pos 2-261119_1545.wav",
    "aanet/aanitys/puhelin/Sinisweep u249, puhelin 1.wav",
    "aanet/aanitys/puhelin/Sinisweep u249, puhelin 2.wav",
    "aanet/aanitys/puhelin/Sinisweep u249, puhelin 3.wav",
    "aanet/aanitys/puhelin/Sini käytävä puhelin 1.wav",
    "aanet/aanitys/puhelin/Sini käytävä 2.wav",
]

fs = 48000   #sweepin ja filtterin taajuus
for tiedosto in tiedostot:
    fs_ään, äänite = wavfile.read(tiedosto)
    äänite = äänite.astype(float)
    if äänite.ndim > 1:
        äänite = äänite[:, 0]

    äänite = resample_poly(äänite, fs, fs_ään)

    käänteissuodin = np.load("sweep/käänteissuodin.npy")
    full = fftconvolve(äänite, käänteissuodin)
    
    huippu = np.argmax(np.abs(full))
    start = max(0, huippu - 100)
    vaste = full[start : huippu + int(2 * fs)]   # 2s häntä
    vaste = vaste / np.max(np.abs(vaste))

    wavfile.write("aanet/vasteet/vaste_" + os.path.basename(tiedosto), fs, vaste.astype(np.float32))
