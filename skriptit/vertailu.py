import numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly, fftconvolve
import matplotlib
matplotlib.use("Agg")  
import matplotlib.pyplot as plt

fs = 48000

#äänitiedostot
u249_sweep_mikki = [
    "aanet/aanitys/02-U249 Sweep Pos 1-2.wav",
    "aanet/aanitys/04-U249 Sweep Pos 2-261119_1521.wav",
    "aanet/aanitys/06-U249 Sweep Pos 3-261119_1525.wav",
]
# käytävän Pos 2 sweep jätetty pois, loppu liia aikasin
kaytava_sweep_mikki = [
    "aanet/aanitys/08-Käytävä Sweep Pos 1-261119_1539.wav",
]

u249_pallo_puhelin = [
    "aanet/aanitys/puhelin/Ilmpalllo u249, puhelin 1.wav",
    "aanet/aanitys/puhelin/Ilmapallo u249, Puhelin 2.wav",
    "aanet/aanitys/puhelin/Ilmapallo u249, puhelin 3.wav",
]
kaytava_pallo_puhelin = [
    "aanet/aanitys/puhelin/Ilmapallo käytävä 1.wav",
    "aanet/aanitys/puhelin/Ilmapallo käytävä 2.wav",
]

u249_pallo_mikki = [
    "aanet/aanitys/03-U249 Ilmapallo Pos 1-261119_1517.wav",
    "aanet/aanitys/05-U249 Ilmapallo Pos 2-261119_1522.wav",
    "aanet/aanitys/07-U249 Ilmapallo Pos 3-261119_1526.wav",
]
kaytava_pallo_mikki = [
    "aanet/aanitys/09-Käytävä Ilmapallo Pos 1-261119_1541.wav",
    "aanet/aanitys/11-Käytävä Ilmapallo Pos 2-261119_1546.wav",
]

u249_sweep_puhelin = [
    "aanet/aanitys/puhelin/Sinisweep u249, puhelin 1.wav",
    "aanet/aanitys/puhelin/Sinisweep u249, puhelin 2.wav",
    "aanet/aanitys/puhelin/Sinisweep u249, puhelin 3.wav",
]
kaytava_sweep_puhelin = [
    "aanet/aanitys/puhelin/Sini käytävä puhelin 1.wav",
    "aanet/aanitys/puhelin/Sini käytävä 2.wav",
]

kaanteissuodin = np.load("sweep/käänteissuodin.npy")


def vasteet_lasku(aani, onko_sweep):
    fs_aani, aanite = wavfile.read(aani)
    aanite = aanite.astype(float)
    #samaan taajuuteen
    aanite = resample_poly(aanite, fs, fs_aani)
    if onko_sweep:
        vaste = fftconvolve(aanite, kaanteissuodin)
    else:
        vaste = aanite

    # suora ääni
    huippu = np.argmax(np.abs(vaste))

    # 2ms enne huippua ja 2s sen jälkeen
    alku = huippu - int(0.002 *fs)
    if alku < 0:    
        alku = 0
    loppu = huippu + 2 * fs

    return vaste[alku:loppu]


# impussi kohina suhde
def inpulssi_kohina_suhde(vaste):
    #näytteet positiivisiksi 
    teho = vaste ** 2

    kymmenes_osa = len(teho) // 10
    # viimeinen 10 % vasteesta (kohina)
    lopun_teho = teho[-kymmenes_osa:]
    
    inr = 10 * np.log10(np.max(teho) / np.mean(lopun_teho))
    return inr


# palauttaa suurin impulssi_kohina_suhde (INR)
def paras_vaste(aanet, onko_sweep):
    paras = None
    paras_INR = -10000
    for aani in aanet:
        vaste = vasteet_lasku(aani, onko_sweep)
        inr = inpulssi_kohina_suhde(vaste)

        print(aani, round(inr, 1), "dB")
        if inr > paras_INR:
            paras_INR = inr
            paras = vaste

    return paras


def laske_spektri(vaste, taajuudet):
   # palauttaa pelkkiä nollia, yksi jokaiselle taajuudelle
   # TODO spektrilaskenta, esim. fft ja oktaavisuodatus
    return np.zeros(len(taajuudet))














u249_sweep_mikki_vaste = paras_vaste(u249_sweep_mikki, True)
kaytava_sweep_mikki_vaste = paras_vaste(kaytava_sweep_mikki, True)

u249_pallo_puhelin_vaste = paras_vaste(u249_pallo_puhelin, False)
kaytava_pallo_puhelin_vaste = paras_vaste(kaytava_pallo_puhelin, False)

u249_pallo_mikki_vaste = paras_vaste(u249_pallo_mikki, False)
kaytava_pallo_mikki_vaste = paras_vaste(kaytava_pallo_mikki, False)

u249_sweep_puhelin_vaste = paras_vaste(u249_sweep_puhelin, True)
kaytava_sweep_puhelin_vaste = paras_vaste(kaytava_sweep_puhelin, True)


# impulssivasteet desibeleinä
kuvaajat = [
    (u249_sweep_mikki_vaste, "Impulssivaste: U249, sweep (ECM8000)"),
    (u249_pallo_puhelin_vaste, "Impulssivaste: U249, ilmapallo (iPhone 15)"),
    (kaytava_sweep_mikki_vaste, "Impulssivaste: käytävä, sweep (ECM8000)"),
    (kaytava_pallo_puhelin_vaste, "Impulssivaste: käytävä, ilmapallo (iPhone 15)"),
]

fig, akselit = plt.subplots(4, 1, figsize=(8, 10), sharex=True, sharey=True) #samat mitat

for i in range(4):
    vaste = kuvaajat[i][0]
    otsikko = kuvaajat[i][1]
    ax = akselit[i]

    aika = np.arange(len(vaste)) / fs

    # dB asteikko 
    dB = 20 * np.log10(np.abs(vaste) / np.max(np.abs(vaste)))

    ax.plot(aika, dB, linewidth=0.5)
    ax.set_title(otsikko)
    ax.set_ylabel("dB")
    ax.set_ylim(-80, 5)
    ax.grid(True)
#alimpaan alaotsikko
akselit[3].set_xlabel("aika (s)")
fig.tight_layout()
fig.savefig("kuvat/impulssivasteet.png", dpi=150)



#taajuussisältö
# 500 taajuutta väliltä 20 Hz - 20 kHz logaritmisesti 
# ei ny tiiä miltä 500 näyttää et voi muuttaa jos saatais se taajuussisältö laskettua
taajuudet = np.logspace(np.log10(20), np.log10(20000), 500)

fig, akselit = plt.subplots(2, 1, figsize=(8, 7), sharex=True, sharey=True)

# huone U249
akselit[0].plot(taajuudet, laske_spektri(u249_sweep_mikki_vaste, taajuudet), label="sweep (ECM8000)")
akselit[0].plot(taajuudet, laske_spektri(u249_pallo_mikki_vaste, taajuudet), label="ilmapallo (ECM8000)")
akselit[0].set_title("Taajuussisältö: U249 (1/3-oktaavidBitus)")

# käytävä
akselit[1].plot(taajuudet, laske_spektri(kaytava_sweep_mikki_vaste, taajuudet), label="sweep (ECM8000)")
akselit[1].plot(taajuudet, laske_spektri(kaytava_pallo_mikki_vaste, taajuudet), label="ilmapallo (ECM8000)")
akselit[1].set_title("Taajuussisältö: käytävä (1/3-oktaavidBitus)")


for ax in akselit:
    ax.set_xscale("log")  
    ax.set_ylabel("dB")
    ax.set_xlim(20, 20000)
    ax.grid(True, which="both")
    ax.legend()

akselit[1].set_xlabel("taajuus (Hz)")
fig.tight_layout()
fig.savefig("kuvat/taajuussisalto.png", dpi=150)

