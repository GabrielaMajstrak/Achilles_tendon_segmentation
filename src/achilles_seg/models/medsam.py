"""MedSAM - foundation model do segmentacji medycznej.  [OPCJONALNE]

Ma, J. i in., "Segment anything in medical images", Nature Communications, 2024.
Trenowany na ~1.5 mln par obraz-maska z wielu modalności (w tym MRI).

Plan:
  1. zero-shot: prompt = ramka (bounding box) wokół ścięgna -> maska, bez treningu
     (ramka np. z maski ręcznej - to wariant "z podpowiedzią", trzeba to uczciwie opisać)
  2. ewentualnie fine-tuning dekodera na naszym zbiorze
"""


def predict_with_box(image, box):
    raise NotImplementedError
