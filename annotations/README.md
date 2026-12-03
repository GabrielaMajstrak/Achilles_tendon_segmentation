# Protokół anotacji

Narzędzie: **ITK-SNAP** (darmowy, itksnap.org). Alternatywa: 3D Slicer.

## Co oznaczamy
- Klasa: **ścięgno Achillesa** (etykieta 1), reszta = tło (0).
- Zasięg: od części widocznej w kadrze (od góry obrazu) do przyczepu na kości piętowej.
- Tylko przekroje, na których ścięgno jest widoczne (zwykle 2-3 środkowe). Pozostałe zostają puste.

## Kolejność
1. Pozycja `NEU_0` dla wszystkich 11 osób (~30 przekrojów).
2. Jeśli starczy czasu: `NEU_DF`, `NEU_PF`, potem pozostałe.

## Jak
1. Otworzyć serię: `data/processed/<osoba>_<pozycja>.nii.gz` (po `prepare_data.py`) lub bezpośrednio folder DICOM.
2. Dostosować jasność/kontrast (ścięgno ciemne, tło za nim też ciemne).
3. Narzędzie Polygon / Paintbrush, etykieta 1.
4. Zapisać: `data/masks/<osoba>_<pozycja>.nii.gz`.

## Dziennik
Wpisywać tutaj: kto oznaczył, data, czas pracy, wątpliwe przypadki (np. ścięgno ucięte przez kadr).

| osoba | pozycja | przekroje ze ścięgnem | czas [min] | uwagi |
|---|---|---|---|---|
| | | | | |

## Ograniczenia (do raportu)
- Jedna osoba anotująca, bez weryfikacji radiologa - możliwy błąd ground truth.
- Słaby kontrast ścięgno/tło (skaner 0,25 T, ścięgno przy krawędzi kadru).
- Opcjonalnie: ponowna anotacja kilku serii po tygodniu -> zmienność intra-obserwatora (Dice między anotacjami).
