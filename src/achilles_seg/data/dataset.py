"""PyTorch Dataset z przekrojami 2D (lub 2.5D).  [DO ZROBIENIA]

Każdy element: (obraz [C,H,W], maska [1,H,W], metadane {osoba, pozycja, nr przekroju}).
  - 2d:   C = 1 (lub 3 - powielony kanał, dla enkoderów pretrenowanych na RGB)
  - 2.5d: C = 3 (przekrój i-1, i, i+1)

Do zrobienia:
  - normalizacja jasności per seria (np. percentyle 1-99 -> [0, 1] lub z-score)
  - opcjonalne pomijanie pustych przekrojów brzegowych (ostatnie 2 są czarne)
  - augmentacja (augment.py) tylko dla zbioru treningowego
"""
from torch.utils.data import Dataset


class AchillesSliceDataset(Dataset):
    def __init__(self, series_ids, raw_dir, masks_dir, input_mode="2d", transform=None):
        raise NotImplementedError

    def __len__(self):
        raise NotImplementedError

    def __getitem__(self, idx):
        raise NotImplementedError
