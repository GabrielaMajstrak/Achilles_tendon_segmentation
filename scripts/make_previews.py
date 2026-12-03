"""Podglądy danych do eksploracji i na slajdy.  [DZIAŁA]

  series    - wszystkie przekroje jednej serii (siatka 3x5)
  positions - ten sam przekrój we wszystkich 9 pozycjach stopy jednej osoby (siatka 3x3)

Użycie:
  python scripts/make_previews.py series 010414-01 NEU_0
  python scripts/make_previews.py positions 010414-01 8
Wynik: reports/figures/*.png
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import _path  # noqa: F401
from achilles_seg.data.dicom_io import load_series

RAW, OUT = "data/raw", "reports/figures"
ROWS = [("INV", "inwersja 10°"), ("NEU", "neutralnie"), ("EV", "ewersja 10°")]
COLS = [("DF", "zgięcie grzbietowe 15°"), ("0", "0°"), ("PF", "zgięcie podeszwowe 15°")]


def show(ax, im, title):
    ax.imshow(im, cmap="gray", vmax=np.percentile(im, 99.5))
    ax.set_title(title, fontsize=10)
    ax.axis("off")


def preview_series(subject, position):
    vol = load_series(RAW, subject, position).volume
    fig, axes = plt.subplots(3, 5, figsize=(15, 9.5))
    for i, ax in enumerate(axes.flat):
        if i < len(vol):
            show(ax, vol[i], f"przekrój {i + 1}")
        else:
            ax.axis("off")
    fig.suptitle(f"{subject} / {position}")
    return fig, f"{subject}_{position}.png"


def preview_positions(subject, slice_no):
    k = int(slice_no) - 1
    fig, axes = plt.subplots(3, 3, figsize=(12, 12.5))
    for i, (r, rn) in enumerate(ROWS):
        for j, (c, cn) in enumerate(COLS):
            vol = load_series(RAW, subject, f"{r}_{c}").volume
            show(axes[i, j], vol[k], f"{r}_{c}\n{rn} + {cn}")
    fig.suptitle(f"{subject}: 9 pozycji stopy, przekrój {k + 1}")
    return fig, f"{subject}_9_pozycji_przekroj{k + 1}.png"


if __name__ == "__main__":
    mode, *args = sys.argv[1:]
    fig, name = {"series": preview_series, "positions": preview_positions}[mode](*args)
    os.makedirs(OUT, exist_ok=True)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name), dpi=80)
    print("Zapisano", os.path.join(OUT, name))
