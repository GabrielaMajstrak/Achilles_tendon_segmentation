"""Uruchomienie pełnego eksperymentu (wszystkie foldy) z pliku konfiguracyjnego.  [DO ZROBIENIA]

Użycie:  python scripts/run_experiment.py configs/default.yaml

Kroki: wczytaj config -> foldy po osobach (splits.py) -> dla każdego foldu train + evaluate
-> zbiorcza tabela results/<eksperyment>/summary.csv (Dice, IoU, HD95, błąd objętości: średnia ± std).
"""


def main(config_path: str):
    raise NotImplementedError


if __name__ == "__main__":
    import sys
    main(sys.argv[1])
