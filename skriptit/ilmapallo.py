import numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
import matplotlib.pyplot as plt
import os
 # kansio vasteille, jos sitä ei ole
os.makedirs("aanet/vasteet", exist_ok=True) 
tiedostot = [
    "aanet/aanitys/u249_ilmapallo_pos1_mikki.wav",
    "aanet/aanitys/u249_ilmapallo_pos2_mikki.wav",
    "aanet/aanitys/u249_ilmapallo_pos3_mikki.wav",
    "aanet/aanitys/kaytava_ilmapallo_pos1_mikki.wav",
    "aanet/aanitys/kaytava_ilmapallo_pos2_mikki.wav",
    "aanet/aanitys/puhelin/u249_ilmapallo_pos1_puhelin.wav",
    "aanet/aanitys/puhelin/u249_ilmapallo_pos2_puhelin.wav",
    "aanet/aanitys/puhelin/u249_ilmapallo_pos3_puhelin.wav",
    "aanet/aanitys/puhelin/kaytava_ilmapallo_pos1_puhelin.wav",
    "aanet/aanitys/puhelin/kaytava_ilmapallo_pos2_puhelin.wav",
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
