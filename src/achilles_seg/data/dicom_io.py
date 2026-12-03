"""Wczytywanie serii DICOM do tablic numpy.  [ZAIMPLEMENTOWANE]

Struktura danych:  data/raw/<osoba>/<pozycja>/IM-*.dcm
  - osoba:   np. "010414-01" (11 osób)
  - pozycja: {INV, NEU, EV} x {DF, 0, PF}  -> 9 serii na osobę
  - seria:   15 przekrojów strzałkowych 256x256, piksel 0.78 mm, odstęp 5.5 mm
"""
from __future__ import annotations

import glob
import os
from dataclasses import dataclass

import numpy as np
import pydicom

POSITIONS = [f"{r}_{c}" for r in ("INV", "NEU", "EV") for c in ("DF", "0", "PF")]


@dataclass
class Series:
    subject: str
    position: str
    volume: np.ndarray          # (n_slices, H, W), float32
    spacing: tuple[float, float, float]   # (odstęp przekrojów, wiersz, kolumna) w mm


def list_subjects(raw_dir: str) -> list[str]:
    """Lista ID osób (nazwy folderów w raw_dir)."""
    return sorted(d for d in os.listdir(raw_dir) if os.path.isdir(os.path.join(raw_dir, d)))


def load_series(raw_dir: str, subject: str, position: str) -> Series:
    """Wczytuje jedną serię i sortuje przekroje wg położenia (oś x pacjenta)."""
    files = glob.glob(os.path.join(raw_dir, subject, position, "*.dcm"))
    if not files:
        raise FileNotFoundError(f"Brak plików DICOM: {subject}/{position}")
    ds = [pydicom.dcmread(f) for f in files]
    ds.sort(key=lambda d: float(d.ImagePositionPatient[0]))
    volume = np.stack([d.pixel_array.astype(np.float32) for d in ds])
    d0 = ds[0]
    spacing = (
        float(getattr(d0, "SpacingBetweenSlices", d0.SliceThickness)),
        float(d0.PixelSpacing[0]),
        float(d0.PixelSpacing[1]),
    )
    return Series(subject, position, volume, spacing)


def iter_series(raw_dir: str, positions: list[str] | None = None):
    """Iteruje po wszystkich seriach (opcjonalnie tylko wybrane pozycje)."""
    for subject in list_subjects(raw_dir):
        for position in positions or POSITIONS:
            if os.path.isdir(os.path.join(raw_dir, subject, position)):
                yield load_series(raw_dir, subject, position)
