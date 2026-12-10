import time
from pathlib import Path

from jobcopilot.cv import leggi_cv
from jobcopilot.matching import analizza

cv = leggi_cv("data/cv.pdf")
annuncio = Path("data/annuncio.txt").read_text()

inizio = time.time()
analisi = analizza(cv, annuncio)
print(analisi.model_dump_json(indent=2))
print(f"\nTempo: {time.time() - inizio:.0f} s")