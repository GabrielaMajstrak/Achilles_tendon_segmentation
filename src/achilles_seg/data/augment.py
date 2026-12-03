"""Augmentacja danych (Albumentations).  [DO ZROBIENIA]

Presety (do eksperymentu "wpływ augmentacji"):
  none      - brak
  geometric - obrót ±15°, skala 0.9-1.1, przesunięcie ±5%, delikatna deformacja elastyczna
  full      - geometric + jasność/kontrast ±20%, gamma 0.8-1.2, szum gaussowski,
              lekkie rozmycie, bias field (MONAI RandBiasField - artefakt typowy dla MRI)

NIE stosujemy: odbić lustrzanych (wszystkie skany to lewa kostka, pięta po prawej),
obrotów o 90°, dużych przycięć / cutout (ścięgno jest małe i przy krawędzi kadru).
Augmentacja tylko na zbiorze treningowym.
"""


def get_transforms(preset: str = "full"):
    """Zwraca A.Compose dla danego presetu (geometryczne działają na obraz + maskę)."""
    raise NotImplementedError
