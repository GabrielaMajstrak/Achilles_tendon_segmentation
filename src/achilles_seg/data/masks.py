"""Wczytywanie ręcznych masek z ITK-SNAP / 3D Slicer.  [DO ZROBIENIA]

Konwencja nazw: data/masks/<osoba>_<pozycja>.nii.gz  (np. 010414-01_NEU_0.nii.gz)
Maska ma ten sam rozmiar co seria: (n_slices, 256, 256), wartości 0 = tło, 1 = ścięgno.
Przekroje bez ścięgna = same zera (nie trzeba ich rysować).
"""
import numpy as np


def load_mask(masks_dir: str, subject: str, position: str) -> np.ndarray:
    """Wczytuje maskę (SimpleITK) i sprowadza do tej samej orientacji/kolejności co load_series.

    TODO: sprawdzić, czy kolejność przekrojów i orientacja zgadzają się z dicom_io.load_series
          (nałożyć maskę na obraz i obejrzeć).
    """
    raise NotImplementedError


def list_annotated(masks_dir: str) -> list[tuple[str, str]]:
    """Lista (osoba, pozycja) dla których istnieje maska."""
    raise NotImplementedError
