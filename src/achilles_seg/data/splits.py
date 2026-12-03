"""Podział danych na foldy NA POZIOMIE OSOBY.  [DO ZROBIENIA]

Zasada: wszystkie serie i przekroje danej osoby trafiają do JEDNEGO zbioru
(trening / walidacja / test). Zapobiega to wyciekowi danych (data leakage).

Plan: GroupKFold(n_splits=5) z groups = ID osoby.
Z części treningowej każdego foldu wydzielamy 1 osobę jako walidację (wybór epoki).
Podział zapisujemy do results/splits.json, żeby wszystkie eksperymenty używały identycznych foldów.
"""


def make_subject_folds(subjects: list[str], n_folds: int = 5, n_val_subjects: int = 1, seed: int = 42) -> list[dict]:
    """Zwraca listę foldów: [{"train": [...], "val": [...], "test": [...]}, ...] (listy ID osób)."""
    raise NotImplementedError


def check_no_leakage(folds: list[dict]) -> None:
    """Asercja: żadna osoba nie występuje w dwóch zbiorach w obrębie foldu."""
    raise NotImplementedError
