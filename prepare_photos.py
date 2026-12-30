"""Prepara fotos para o site: corrige a rotação, reduz, remove metadados (GPS)
e grava em WebP com no máximo 150 KB.

Uso:  python prepare_photos.py 2018-cambridge.jpg
      python prepare_photos.py IMG_1234.jpg:2018-cambridge   (troca o nome)
Lê de ../Portfolio-material e grava em static/img. Só publica o que você listar.
"""

import sys
from pathlib import Path

from PIL import Image, ImageOps

SOURCE = Path(__file__).parent.parent / "Portfolio-material"
TARGET = Path(__file__).parent / "static" / "img"
MAX_SIZE = (1400, 1400)
MAX_BYTES = 150 * 1024


def prepare(source, target):
    with Image.open(source) as original:
        photo = ImageOps.exif_transpose(original).convert("RGB")
    photo.thumbnail(MAX_SIZE)
    # Copia só os pixels para uma imagem nova: os metadados ficam para trás.
    clean = Image.new("RGB", photo.size)
    clean.paste(photo)
    # Baixa a qualidade aos poucos até caber no limite.
    for quality in range(86, 30, -6):
        clean.save(target, "WEBP", quality=quality, method=6)
        if target.stat().st_size <= MAX_BYTES:
            return
    raise ValueError(f"{target.name} não coube em 150 KB")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for argument in sys.argv[1:]:
        name, _, new_name = argument.partition(":")
        output = TARGET / f"{new_name or Path(name).stem}.webp"
        prepare(SOURCE / name, output)
        print(f"ok: {output} ({output.stat().st_size // 1024} KB)")
