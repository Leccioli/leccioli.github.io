"""Funções pequenas, sem Flask: recebem dados e devolvem dados."""

from pathlib import Path

from PIL import Image

MONTHS = {
    "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
           "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    "pt": ["jan", "fev", "mar", "abr", "mai", "jun",
           "jul", "ago", "set", "out", "nov", "dez"],
}
PRESENT = {"en": "Present", "pt": "hoje"}


def translate(value, lang):
    """Textos traduzidos são {"en": ..., "pt": ...}; os demais passam direto."""
    if isinstance(value, dict):
        return value[lang]
    return value


def format_date(date, lang):
    """'2026-05' vira 'May 2026' (en) ou 'mai 2026' (pt). '2013' fica '2013'."""
    if date is None:
        return PRESENT[lang]
    if "-" not in date:
        return date
    year, month = date.split("-")
    return f"{MONTHS[lang][int(month) - 1]} {year}"


def format_period(start, end, lang):
    """Junta início e fim. end=None quer dizer que continua até hoje."""
    if start == end:
        return format_date(start, lang)
    return f"{format_date(start, lang)} – {format_date(end, lang)}"


def find_by_slug(items, slug):
    """Devolve o item com aquele slug, ou None se não houver."""
    for item in items:
        if item["slug"] == slug:
            return item
    return None


def photo_exists(static_folder, name):
    """Uma foto só entra na página quando o arquivo está em static/img."""
    return bool(name) and (Path(static_folder) / "img" / name).is_file()


def photo_size(static_folder, name):
    """Largura e altura em pixels. O Pillow lê só o começo do arquivo, não a foto toda."""
    with Image.open(Path(static_folder) / "img" / name) as photo:
        return {"width": photo.width, "height": photo.height}


def sort_timeline(items):
    """Do mais recente para o mais antigo.

    Datas "AAAA-MM" ficam na ordem certa mesmo comparadas como texto.
    """
    return sorted(items, key=lambda item: item["start"], reverse=True)
