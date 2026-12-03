"""Metryki ewaluacji.  [DO ZROBIENIA]

Liczone PER SERIA (wszystkie przekroje serii razem), nie per przekrój
- na przekrojach bez ścięgna Dice = 0/0 (nieokreślony).

  Dice  = 2TP / (2TP + FP + FN)
  IoU   = TP / (TP + FP + FN)
  HD95  = 95. percentyl odległości między krawędziami masek [mm] (spacing z DICOM)
  Objętość = liczba pikseli * 0.78 * 0.78 * 5.5 mm^3; raportujemy błąd względny [%]

Wyniki: średnia ± odchylenie std po seriach testowych, osobno dla każdego foldu i łącznie.
"""
import numpy as np


def dice(pred: np.ndarray, gt: np.ndarray) -> float:
    raise NotImplementedError


def iou(pred: np.ndarray, gt: np.ndarray) -> float:
    raise NotImplementedError


def hd95(pred: np.ndarray, gt: np.ndarray, spacing: tuple[float, float, float]) -> float:
    raise NotImplementedError


def volume_mm3(mask: np.ndarray, spacing: tuple[float, float, float]) -> float:
    raise NotImplementedError
