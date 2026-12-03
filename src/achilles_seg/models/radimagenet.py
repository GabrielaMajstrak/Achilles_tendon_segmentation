"""Wagi RadImageNet dla enkodera U-Neta.  [DO ZROBIENIA]

RadImageNet: Mei i in., "RadImageNet: An Open Radiologic Deep Learning Research Dataset
for Effective Transfer Learning", Radiology: Artificial Intelligence, 2022.

Do zrobienia:
  - pobrać wagi (ResNet50 / DenseNet121) z repozytorium projektu,
    sprawdzić format (oryginalnie Keras) - ewentualnie konwersja do PyTorch
  - załadować je do enkodera smp.Unet (dopasować nazwy warstw)
  - zweryfikować: liczba załadowanych wag == liczba wag enkodera
"""


def load_radimagenet_encoder(model, weights_path: str):
    """Ładuje wagi RadImageNet do model.encoder. Zwraca model."""
    raise NotImplementedError
