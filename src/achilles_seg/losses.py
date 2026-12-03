"""Funkcje straty.  [DO ZROBIENIA]

  dice_ce  - Dice + Cross-Entropy (wybór domyślny, jak w nnU-Net)
  dice     - sama Dice loss (1 - soft Dice)
  focal    - Focal loss (skupia się na trudnych pikselach)
  tversky  - Tversky loss (osobne wagi kary za FP i FN; Alzyadat i in. 2020)

Uwaga: dużo przekrojów nie zawiera ścięgna - sama Dice loss bywa na nich niestabilna,
stąd domyślnie Dice + CE. Można użyć gotowych z MONAI (DiceCELoss, FocalLoss, TverskyLoss).
"""


def get_loss(name: str = "dice_ce"):
    raise NotImplementedError
