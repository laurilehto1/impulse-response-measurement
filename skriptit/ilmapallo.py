import numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
import matplotlib.pyplot as plt
import os

tiedostot = [
    "aanet/aanitys/03-U249 Ilmapallo Pos 1-261119_1517.wav",
    "aanet/aanitys/05-U249 Ilmapallo Pos 2-261119_1522.wav",
    "aanet/aanitys/07-U249 Ilmapallo Pos 3-261119_1526.wav",
    "aanet/aanitys/09-Käytävä Ilmapallo Pos 1-261119_1541.wav",
    "aanet/aanitys/11-Käytävä Ilmapallo Pos 2-261119_1546.wav",
    "aanet/aanitys/puhelin/Ilmpalllo u249, puhelin 1.wav",
    "aanet/aanitys/puhelin/Ilmapallo u249, Puhelin 2.wav",
    "aanet/aanitys/puhelin/Ilmapallo u249, puhelin 3.wav",
    "aanet/aanitys/puhelin/Ilmapallo käytävä 1.wav",
    "aanet/aanitys/puhelin/Ilmapallo käytävä 2.wav",
]

fs = 48000   #sama taajuus kuin sweepin vasteissa
for tiedosto in tiedostot:
    fs_ään, äänite = wavfile.read(tiedosto)
    äänite = äänite.astype(float)
    if äänite.ndim > 1:
        äänite = äänite[:, 0]

    äänite = resample_poly(äänite, fs, fs_ään)

    huippu = np.argmax(np.abs(äänite))
    start = max(0, huippu - 100)
    vaste = äänite[start : huippu + int(2 * fs)]   # 2s häntä
    vaste = vaste / np.max(np.abs(vaste))

    wavfile.write("aanet/vasteet/ilmapallo_vaste_" + os.path.basename(tiedosto), fs, vaste.astype(np.float32))
