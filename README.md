# Impulssivasteiden mittaus

Raportti: [PDF](%C3%84%C3%A4ni_ja_puhe_Projektiraportti.pdf) · Diat: [PDF](Esitysdiat.pdf)

## Kirjastojen asennus

Python 3 (tehty Python 3.13:lla). 
```
pip install -r requirements.txt
```

## Suoritus

Aja projektin juurikansiosta tässä järjestyksessä:
```
python skriptit/sweep.py
python skriptit/dekonvoluutio_sweep.py
python skriptit/ilmapallo.py
python skriptit/vertailu.py
```


## Abstrakti 

Työssä mitattiin kahden akustisesti erilaisen tilan impulssivasteita. Tiloina käytettiin pitkää käytävää (U-siipi) ja luokkahuonetta (u249). Impulssivasteet mitattiin kahdella eri menetelmällä, jotka olivat sinisweep ja ilmapallon poksahdus. Sweepin vaste laskettiin dekonvoluutiolla käänteissuodattimen avulla. Mittauksia arvioitiin impulssikohinasuhteella (INR). Sweep antoi INR-arvot välille 70,8 - 81,2 dB kun taas ilmapallo välille 49,7 - 66,9 dB. Sweepin INR oli parempi jokaisessa yhdistelmässä. Huoneen U249 impulssivasteessa näkyi huojuntaa, joka oli kuultavissa jo mittaushetkellä. Auralisaatio toteutettiin mitatuille vasteille musiikin kanssa konvoloimalla. Sweepillä mitatuilla impulssivasteilla tilat olivat erotettavissa. Ilmapalloilla mitatut olivat sumeammat ja tiloja oli vaikea erottaa. Ilmapallomenetelmä on nopea ja suuntaa antava eikä niinkään hyödyllinen. Sinisweep todettiin ylivertaiseksi menetelmäksi ilmapalloon verrattuna.
