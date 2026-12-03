"""Metody klasyczne jako punkt odniesienia (bez uczenia).  [DO ZROBIENIA]

  threshold      - progowanie (np. Otsu) w ROI z tyłu kostki
  region_growing - rozrost obszaru od punktu startowego w ścięgnie

Oczekiwany problem: ścięgno jest ciemne, a tło (powietrze) za nim też - progowanie
i region growing będą "wyciekać" w tło. To warto pokazać jako motywację dla sieci.
"""


def threshold_segment(image, roi=None):
    raise NotImplementedError


def region_growing(image, seed_point, tolerance: float):
    raise NotImplementedError
