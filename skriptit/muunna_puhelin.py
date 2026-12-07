## puhelimen .m4a-äänitteet .wav-muotoon 
# (mono, float32, alkuperäinen näytetaajuus)

from pathlib import Path

import av
import numpy as np
from scipy.io import wavfile

kansio = Path("aanet/aanitys/puhelin")

for m4a in sorted(kansio.glob("*.m4a")):
    with av.open(str(m4a)) as säiliö:
        virta = säiliö.streams.audio[0]
        fs = virta.rate
        palat = [kehys.to_ndarray() for kehys in säiliö.decode(virta)]

    kanavia = virta.channels
    data = np.concatenate(palat, axis=1).astype(np.float32)
    if data.shape[0] == 1 and kanavia > 1:
        data = data.reshape(-1, kanavia).T
    mono = data[0]

    wav = m4a.with_suffix(".wav")
    wavfile.write(wav, fs, mono)
    print(f"{m4a.name} -> {wav.name}  ({fs} Hz, {len(mono) / fs:.1f} s)")

## avustus claude code 