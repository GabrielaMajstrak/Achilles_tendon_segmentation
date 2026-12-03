"""Podsumowanie zbioru DICOM: liczba osób/serii/przekrojów, płaszczyzna, rozdzielczość, skaner.  [DZIAŁA]

Użycie:  python scripts/inspect_dataset.py [data/raw]
"""
import collections
import glob
import os
import sys

import numpy as np
import pydicom

import _path  # noqa: F401

PLANES = ["strzałkowa (sagittal)", "czołowa (coronal)", "osiowa (axial)"]


def plane(iop) -> str:
    n = np.abs(np.cross(np.array(iop[:3], float), np.array(iop[3:], float)))
    return PLANES[int(np.argmax(n))]


def main(raw_dir: str = "data/raw"):
    rows = []
    for s in sorted(glob.glob(os.path.join(raw_dir, "*", "*"))):
        files = glob.glob(os.path.join(s, "*.dcm"))
        d = pydicom.dcmread(files[0], stop_before_pixels=True)
        rows.append({
            "seria": os.path.relpath(s, raw_dir),
            "przekroje": len(files),
            "rozmiar": f"{d.Rows}x{d.Columns}",
            "piksel [mm]": tuple(round(float(x), 3) for x in d.PixelSpacing),
            "grubość [mm]": float(d.SliceThickness),
            "odstęp [mm]": float(getattr(d, "SpacingBetweenSlices", 0) or 0),
            "płaszczyzna": plane(d.ImageOrientationPatient),
            "skaner": f"{d.get('Manufacturer', '')} {float(d.get('MagneticFieldStrength', 0) or 0)} T",
            "TR/TE": f"{d.get('RepetitionTime')}/{d.get('EchoTime')}",
        })
    subjects = {r["seria"].split(os.sep)[0] for r in rows}
    print(f"Osoby: {len(subjects)}, serie: {len(rows)}, obrazy: {sum(r['przekroje'] for r in rows)}\n")
    for key in rows[0]:
        if key != "seria":
            print(f"{key:14s}", collections.Counter(r[key] for r in rows).most_common())


if __name__ == "__main__":
    main(*sys.argv[1:])
