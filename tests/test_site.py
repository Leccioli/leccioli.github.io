"""Regras que o site precisa cumprir antes de ir ao ar. Uso: python -m pytest"""

import json
import re
from pathlib import Path

import pytest
from PIL import Image

import content
from app import app
from helpers import format_period, translate

PAGES = ["/", "/pt/"]


@pytest.fixture
def client():
    app.debug = False
    return app.test_client()


@pytest.fixture
def debug_client():
    app.debug = True
    yield app.test_client()
    app.debug = False


def walk(value):
    """Percorre listas e dicionários e devolve cada dicionário encontrado."""
    if isinstance(value, dict):
        yield value
        for child in value.values():
            yield from walk(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk(child)


def all_content():
    for name in dir(content):
        if name.isupper():
            yield from walk(getattr(content, name))


@pytest.mark.parametrize("page", PAGES)
def test_page_opens(client, page):
    assert client.get(page).status_code == 200


def test_each_page_declares_its_language(client):
    assert '<html lang="en">' in client.get("/").text
    assert '<html lang="pt-BR">' in client.get("/pt/").text


def test_every_translation_has_both_languages():
    for item in all_content():
        if "en" in item or "pt" in item:
            assert set(item) == {"en", "pt"}, item
            assert all(item.values()), item


@pytest.mark.parametrize("page", PAGES)
def test_drafts_stay_out(client, page):
    html = client.get(page).text
    lang = "pt" if page == "/pt/" else "en"
    drafts = [item for item in all_content() if item.get("draft") is True]
    assert drafts
    for draft in drafts:
        if "url" in draft:
            assert f'href="{draft["url"]}"' not in html
        else:
            assert translate(draft["title"], lang) not in html


@pytest.mark.parametrize("page", PAGES)
def test_private_or_unwanted_text_stays_out(client, page):
    html = client.get(page).text
    assert "tel:" not in html
    assert not re.search(r"open to work|looking for|relocat|em busca de|realoca", html, re.I)


@pytest.mark.parametrize("page", PAGES)
def test_internal_links_work(client, page):
    html = client.get(page).text
    for link in set(re.findall(r'(?:href|src)="(/[^"]*)"', html)):
        path, _, anchor = link.partition("#")
        response = client.get(path)
        assert response.status_code == 200, link
        if anchor:
            assert f'id="{anchor}"' in response.text, link


@pytest.mark.parametrize("prefix", ["", "/pt"])
def test_case_study_template(client, debug_client, prefix):
    url = f"{prefix}/case-studies/template/"
    assert debug_client.get(url).status_code == 200
    app.debug = False
    assert client.get(url).status_code == 404


def test_format_period():
    assert format_period("2026-05", None, "en") == "May 2026 – Present"
    assert format_period("2018-01", "2018-01", "pt") == "jan 2018"
    assert format_period("2013", "2013", "en") == "2013"


def test_photos_are_light_and_have_no_metadata():
    images = Path(app.static_folder, "img")
    for photo in images.iterdir():
        assert photo.suffix in {".svg", ".webp"}, f"passe {photo.name} pelo prepare_photos.py"
        assert photo.stat().st_size <= 150 * 1024, f"{photo.name} passa de 150 KB"
        assert b"EXIF" not in photo.read_bytes(), f"{photo.name} tem metadados"


@pytest.mark.parametrize("page, cv", [("/", "EN"), ("/pt/", "PT")])
def test_each_language_has_its_cv(client, page, cv):
    html = client.get(page).text
    assert f"Vinicius-Leccioli-CV-{cv}.pdf" in html
    assert html.count(".pdf") == 1


@pytest.mark.parametrize("cv, language", [("EN", "en-US"), ("PT", "pt-BR")])
def test_cv_declares_its_language(cv, language):
    """O leitor de tela escolhe a pronúncia por essa marca do PDF."""
    pdf = Path(app.static_folder, "cv", f"Vinicius-Leccioli-CV-{cv}.pdf").read_bytes()
    assert re.findall(rb"/Lang\s*\(([^)]*)\)", pdf) == [language.encode()]


@pytest.mark.parametrize("page", PAGES)
def test_nothing_to_confirm_is_published(client, page):
    assert "[CONFIRMAR]" not in client.get(page).text


def test_confirm_check_really_fails(client, monkeypatch):
    """Prova que o teste acima pega um [CONFIRMAR] esquecido."""
    text = {"en": "[CONFIRMAR] x", "pt": "[CONFIRMAR] x"}
    monkeypatch.setitem(content.PROFILE, "tagline", text)
    for page in PAGES:
        with pytest.raises(AssertionError):
            test_nothing_to_confirm_is_published(client, page)


def test_project_cards_enter_in_sequence(client):
    cards = re.findall(r'<article class="project[^>]*--i: (\d+)', client.get("/").text)
    assert [int(position) for position in cards] == list(range(len(content.PROJECTS)))


def test_labels_are_translated(client):
    html = client.get("/pt/").text
    assert "<li>Totem</li>" in html and "<li>Pagamentos</li>" in html
    assert "<li>Kiosk</li>" not in html and "<li>Payments</li>" not in html


@pytest.mark.parametrize("page", [*PAGES, "/404.html", "/de/"])
def test_accessibility_basics(client, page):
    html = client.get(page).text
    images = re.findall(r"<img[^>]*>", html)
    assert all(re.search(r'alt="[^"]+"', image) for image in images)

    levels = [int(level) for level in re.findall(r"<h([1-6])", html)]
    assert levels.count(1) == 1
    for before, after in zip(levels, levels[1:]):
        assert after <= before + 1, "a hierarquia de títulos pulou um nível"


@pytest.mark.parametrize("page, lang", [("/", "en"), ("/pt/", "pt")])
def test_sharing_card(client, page, lang):
    """O que LinkedIn e WhatsApp leem para montar o cartão do link."""
    html = client.get(page).text
    tags = dict(re.findall(r'<meta property="og:([\w:]+)" content="([^"]+)">', html))
    assert translate(content.PROFILE["role"], lang) in tags["title"]
    assert translate(content.PROFILE["focus"], lang) in tags["description"]
    assert tags["url"] == content.SITE_URL + page
    assert tags["locale"] == {"en": "en_US", "pt": "pt_BR"}[lang]

    # O endereço da imagem precisa ser completo, com https.
    path = tags["image"].removeprefix(content.SITE_URL)
    assert path == f"/static/og/{lang}.jpg"
    file = Path(app.root_path, path.lstrip("/"))
    with Image.open(file) as image:
        assert image.size == (1200, 630)
        assert (tags["image:width"], tags["image:height"]) == ("1200", "630")
        assert not image.getexif()
    assert file.stat().st_size <= 300 * 1024


def test_no_full_width_in_vw():
    """100vw conta a barra de rolagem: a página fica mais larga que a tela e rola de lado."""
    css = Path(app.static_folder, "css", "style.css").read_text(encoding="utf-8")
    assert not re.search(r"\b(50|100)vw", css)


def contrast(first, second):
    """Razão de contraste da WCAG entre duas cores #rrggbb (de 1 a 21)."""

    def luminance(color):
        channels = [int(color[i : i + 2], 16) / 255 for i in (1, 3, 5)]
        r, g, b = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
        return 0.2126 * r + 0.7152 * g + 0.0722 * b

    light, dark = sorted((luminance(first), luminance(second)), reverse=True)
    return (light + 0.05) / (dark + 0.05)


@pytest.mark.parametrize(
    "text, background",
    [("ink", "bg"), ("ink", "roll"), ("ink", "surface"), ("muted", "bg"), ("muted", "surface"),
     ("cancel", "bg"), ("cancel", "roll"), ("cancel", "surface"), ("enter", "bg"), ("bg", "enter")],
)
def test_colors_are_readable(text, background):
    css = Path(app.static_folder, "css", "style.css").read_text(encoding="utf-8")
    colors = dict(re.findall(r"--([\w-]+): (#[0-9a-f]{6});", css))
    assert contrast(colors[text], colors[background]) >= 4.5


@pytest.mark.parametrize("page", PAGES)
def test_trips_say_what_they_were(client, page):
    html = client.get(page).text
    lang = "pt" if page == "/pt/" else "en"
    for trip in content.TRIPS:
        assert translate(trip["what"], lang) in html


@pytest.mark.parametrize("page, lang", [("/", "en"), ("/pt/", "pt")])
def test_skills_and_email_are_written_out(client, page, lang):
    html = client.get(page).text
    for skill in content.SKILLS:
        assert translate(skill["list"], lang) in html
    assert re.search(r'href="mailto:([^"]+)">\1</a>', html), "o e-mail precisa estar escrito"


def test_search_engines_find_every_page(client):
    assert f"Sitemap: {content.SITE_URL}/sitemap.xml" in client.get("/robots.txt").text
    pages = re.findall(r"<loc>([^<]+)</loc>", client.get("/sitemap.xml").text)
    assert [page.removeprefix(content.SITE_URL) for page in pages] == PAGES
    for page in PAGES:
        assert client.get(page).status_code == 200


@pytest.mark.parametrize("page, lang", [("/", "en"), ("/pt/", "pt")])
def test_other_sites_open_in_a_new_tab(client, page, lang):
    links = re.findall(r"<a ([^>]*)>(.*?)</a>", client.get(page).text, re.S)
    notice = translate(content.UI["new_tab"], lang)
    external = [link for link in links if 'href="http' in link[0]]
    assert external
    for attributes, text in links:
        opens_new = 'target="_blank"' in attributes
        assert opens_new == ('href="http' in attributes), attributes
        assert opens_new == (notice in text), text


@pytest.mark.parametrize("page, lang", [("/", "en"), ("/pt/", "pt")])
def test_google_knows_who_the_page_is_about(client, page, lang):
    html = client.get(page).text
    data = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)[1])
    assert data["@type"] == "ProfilePage"
    assert data["url"] == content.SITE_URL + page
    person = data["mainEntity"]
    assert person["name"] == content.PROFILE["name"]
    assert person["jobTitle"] == translate(content.PROFILE["role"], lang)
    assert {"LinkedIn", "GitHub"} <= {link["label"] for link in content.PROFILE["links"] if link["url"] in person["sameAs"]}
    assert client.get(person["image"].removeprefix(content.SITE_URL)).status_code == 200


def test_german_page(client):
    html = client.get("/de/").text
    assert '<html lang="de">' in html
    text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html))
    for line in ["Ach nee!", "Achtung, Baustelle: Mein Deutsch ist noch im Bau.", "Niveau: A1",
                 "Fortschritt: langsam, aber pünktlich", "Status: Bitte warten",
                 "Eltern haften für ihre Kinder."]:
        assert line in text
    # O que não está em alemão precisa dizer em que idioma está.
    assert re.search(r'<p lang="en">Vinicius[^<]+still under construction', html)
    assert re.search(r'<a [^>]*lang="en" href="/">Continue in English</a>', html)
    assert re.search(r'<a [^>]*lang="pt-BR" href="/pt/">Continuar em português</a>', html)
    assert '<header class="topbar" lang="en">' in html
    assert html.count("aria-current") == 1


def test_german_page_stays_out_of_search(client):
    german = client.get("/de/").text
    assert '<meta name="robots" content="noindex">' in german
    assert 'rel="canonical"' not in german and 'rel="alternate"' not in german
    assert "/de/" not in client.get("/sitemap.xml").text
    for page in PAGES:
        html = client.get(page).text
        assert "noindex" not in html
        assert not re.search(r'hreflang="de', html)
        assert 'aria-label="DE, Deutsch (under construction)"' in html


@pytest.mark.parametrize("page", PAGES)
def test_images_reserve_their_space(client, page):
    """Com largura e altura no HTML, a página não pula quando a foto chega."""
    images = re.findall(r"<img[^>]*>", client.get(page).text)
    assert images
    for image in images:
        path = re.search(r'src="/([^"]+)"', image)[1]
        with Image.open(Path(app.root_path, path)) as photo:
            assert f'width="{photo.width}"' in image and f'height="{photo.height}"' in image
    urgent = [image for image in images if 'fetchpriority="high"' in image]
    assert len(urgent) == 1 and "portrait" in urgent[0]


@pytest.mark.parametrize("page", PAGES)
def test_fonts_are_requested_early(client, page):
    tags = re.findall(r'<link rel="preload"[^>]*>', client.get(page).text)
    assert len(tags) == 2
    for tag in tags:
        assert 'as="font"' in tag and "crossorigin" in tag
        assert client.get(re.search(r'href="([^"]+)"', tag)[1]).status_code == 200
