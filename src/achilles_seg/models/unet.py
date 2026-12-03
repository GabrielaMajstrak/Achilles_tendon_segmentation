"""Budowa modelu U-Net z wybranym enkoderem.  [DO ZROBIENIA]

Warianty transfer learningu (główny eksperyment):
  pretrained = "none"        - U-Net trenowany od zera
  pretrained = "imagenet"    - enkoder z segmentation_models_pytorch (np. resnet34/resnet50)
  pretrained = "radimagenet" - enkoder ResNet50/DenseNet121 z wagami RadImageNet
                               (CT/MRI/USG, w tym MRI mięśniowo-szkieletowe) - patrz radimagenet.py

Obrazy są 1-kanałowe: in_channels=1 (smp adaptuje 1. warstwę) albo powielenie kanału do 3.
"""


def build_model(encoder: str = "resnet34", pretrained: str = "imagenet", in_channels: int = 1):
    """Zwraca smp.Unet(classes=1) - wyjście: logity maski [B,1,H,W]."""
    raise NotImplementedError
