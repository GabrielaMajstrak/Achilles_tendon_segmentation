"""Przygotowanie danych do treningu.  [DO ZROBIENIA]

  1. DICOM -> NIfTI (data/processed/<osoba>_<pozycja>.nii.gz) - wygodne do otwarcia w ITK-SNAP
     i do wczytania razem z maskami (ta sama geometria)
  2. Indeks: data/processed/index.csv  (osoba, pozycja, ścieżka obrazu, ścieżka maski, czy_oznaczona)

Użycie:  python scripts/prepare_data.py
"""


def main():
    raise NotImplementedError


if __name__ == "__main__":
    main()
