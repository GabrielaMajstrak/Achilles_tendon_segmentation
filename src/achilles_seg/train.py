"""Trening jednego foldu.  [DO ZROBIENIA]

Pętla: AdamW, lr z configu, early stopping na Dice walidacyjnym (osoba walidacyjna, nie test!).
Zapis: results/<eksperyment>/fold_<k>/best.pt + log (loss, Dice val per epoka).
"""


def train_fold(config: dict, fold: dict, fold_idx: int):
    raise NotImplementedError
