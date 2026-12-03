# Segmentacja ścięgna Achillesa w MRI przy małym zbiorze danych

Projekt zaliczeniowy: automatyczna segmentacja ścięgna Achillesa na obrazach MRI stawu skokowego,
ze szczególnym naciskiem na techniki radzenia sobie z **małym zbiorem danych**
(transfer learning, augmentacja, walidacja krzyżowa po osobach).

> Status: **szkic repozytorium** - struktura i plan; większość modułów to szablony do uzupełnienia.

## Dane

Publiczny zbiór MRI lewej kostki zdrowych ochotników (Wolfram i in., *R. Soc. Open Sci.* 2018), licencja CC0.
Pobranie: Zenodo, rekord 4939556 (`DICOM.zip`, ~122 MB) lub Dryad, doi:10.5061/dryad.3t251.
Rozpakować do `data/raw/` (dane nie są w repozytorium).

| | |
|---|---|
| Osoby | 11 |
| Serie | 9 pozycji stopy na osobę: {inwersja 10°, neutralnie, ewersja 10°} × {zgięcie grzbietowe 15°, 0°, zgięcie podeszwowe 15°} → 99 serii |
| Przekroje | 15 na serię (jedna seria ma 14; razem 1484 obrazy), płaszczyzna strzałkowa |
| Rozdzielczość | 256×256, piksel 0,78 mm, grubość 5 mm, odstęp 5,5 mm |
| Skaner | Esaote 0,25 T (niskopolowy), gradient echo, TR/TE 580/16 ms |

**Brak masek segmentacji** - maski ścięgna rysujemy ręcznie w ITK-SNAP (protokół: [annotations/README.md](annotations/README.md)).
Ścięgno widoczne jest tylko na ~2-3 środkowych przekrojach każdej serii.

## Podejście

```
DICOM -> normalizacja -> ręczne maski (ITK-SNAP)
      -> podział na foldy PO OSOBACH (5-fold GroupKFold)
      -> U-Net 2D (enkoder: brak / ImageNet / RadImageNet) + augmentacja + Dice+CE
      -> metryki: Dice, IoU, HD95, błąd objętości
      -> porównanie z metodami klasycznymi (progowanie, region growing)
```

Dlaczego 2D, a nie 3D: silna anizotropia (0,78 mm w płaszczyźnie vs 5,5 mm między przekrojami),
ścięgno tylko na 2-3 przekrojach, tylko 11 osób. Wariant pośredni: 2.5D (przekrój + 2 sąsiednie jako kanały).

## Plan eksperymentów

| # | Eksperyment | Pytanie | Priorytet |
|---|---|---|---|
| E1 | Metody klasyczne (progowanie, region growing) | Czy sieć jest w ogóle potrzebna? | główny |
| E2 | U-Net bez pretreningu | Punkt odniesienia dla transfer learningu | główny |
| E3 | U-Net + enkoder ImageNet | Czy pretrening na zwykłych zdjęciach pomaga? | główny |
| E4 | U-Net + enkoder RadImageNet | Czy pretrening na obrazach medycznych pomaga bardziej? | główny |
| E5 | Augmentacja: brak / geometryczna / pełna | Ile daje augmentacja przy małym zbiorze? | główny |
| E6 | MedSAM (zero-shot z ramką / fine-tuning) | Jak wypada foundation model? | opcjonalny |
| E7 | Funkcje straty: Dice+CE / Dice / Focal / Tversky | Wpływ funkcji straty na mały obiekt | opcjonalny |
| E8 | 2D vs 2.5D | Czy sąsiednie przekroje pomagają? | opcjonalny |
| E9 | Krzywa uczenia (25/50/100% osób treningowych) | Jak wynik zależy od liczby danych? | opcjonalny |
| E10 | Więcej pozycji stopy w treningu (NEU_0 → +DF/PF → wszystkie) | Czy dodatkowe serie tych samych osób pomagają? | opcjonalny |

Wszystkie eksperymenty na **identycznych foldach** (zapisanych w `results/splits.json`).

## Struktura repozytorium

```
├── configs/            konfiguracje eksperymentów (YAML)
├── data/
│   ├── raw/            DICOM (poza repo)
│   ├── processed/      NIfTI + index.csv (poza repo, generowane)
│   └── masks/          ręczne maski <osoba>_<pozycja>.nii.gz
├── annotations/        protokół anotacji
├── notebooks/          eksploracja, wizualizacje
├── reports/            prezentacje, raport, checklista TRIPOD+AI, figures/
├── results/            checkpointy i metryki (poza repo)
├── scripts/            skrypty uruchamiane z linii poleceń
└── src/achilles_seg/
    ├── data/           dicom_io, masks, dataset, splits, augment
    ├── models/         unet, radimagenet, medsam
    ├── baselines/      metody klasyczne
    ├── losses.py, metrics.py, train.py, evaluate.py, utils.py
```

Oznaczenia w plikach: **[DZIAŁA]** - zaimplementowane, **[DO ZROBIENIA]** - szablon z opisem, **[OPCJONALNE]**.

## Uruchomienie

```bash
pip install -r requirements.txt
python scripts/inspect_dataset.py                       # podsumowanie zbioru      [działa]
python scripts/make_previews.py positions 010414-01 8   # podgląd 9 pozycji stopy  [działa]
python scripts/prepare_data.py                          # DICOM -> NIfTI + indeks
python scripts/run_baselines.py
python scripts/run_experiment.py configs/default.yaml
python scripts/compare_results.py
```

## Harmonogram

- [x] Wybór i analiza zbioru danych
- [ ] Prezentacja śródsemestralna: przegląd literatury, koncepcja, metodologia
- [ ] Protokół i wykonanie anotacji (NEU_0 dla 11 osób, potem kolejne pozycje)
- [ ] Pipeline danych + podział po osobach
- [ ] E1-E5
- [ ] Eksperymenty opcjonalne
- [ ] Raport (wstęp, materiały i metody, wyniki, dyskusja; TRIPOD+AI) i prezentacja końcowa

## Literatura (wstępnie)

- Wolfram i in., 2018 - zbiór danych (ramię siły ścięgna Achillesa w MRI), *Royal Society Open Science*.
- Ronneberger i in., 2015 - U-Net, MICCAI.
- Isensee i in., 2021 - nnU-Net, *Nature Methods*.
- Mei i in., 2022 - RadImageNet, *Radiology: Artificial Intelligence*.
- Ma i in., 2024 - MedSAM, *Nature Communications*.
- Alzyadat i in., 2020 - segmentacja ścięgna Achillesa w MRI przy małym zbiorze, MLMI.
- Kapiński i in. - ocena gojenia ścięgna Achillesa w MRI z użyciem deep learningu.
- Collins i in., 2024 - TRIPOD+AI, *BMJ*.
