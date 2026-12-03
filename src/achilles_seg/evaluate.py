"""Ewaluacja na zbiorze testowym foldu.  [DO ZROBIENIA]

Dla każdej serii testowej: predykcja wszystkich przekrojów -> próg 0.5 -> metryki (metrics.py).
Zapis: results/<eksperyment>/fold_<k>/metrics.csv + przykładowe wizualizacje (obraz + maska GT + predykcja).
"""


def evaluate_fold(config: dict, fold: dict, fold_idx: int):
    raise NotImplementedError
