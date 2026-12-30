"""Rotas do site: qual função responde a cada endereço."""

from pathlib import Path

from flask import Flask, Response, abort, render_template, url_for

import content
from helpers import (
    find_by_slug,
    format_period,
    photo_exists,
    photo_size,
    sort_timeline,
    translate,
)

app = Flask(__name__)


def visible(items):
    """Esconde rascunhos (draft=True). Com --debug eles aparecem, com um selo."""
    return [item for item in items if app.debug or not item.get("draft")]


def cv_url(lang):
    """Endereço do CV naquele idioma, ou None enquanto o PDF não existir."""
    name = content.PROFILE["cv"][lang]
    if Path(app.static_folder, "cv", name).is_file():
        return url_for("static", filename=f"cv/{name}")
    return None


def both_languages(endpoint, **values):
    """O endereço da mesma página em cada idioma."""
    return {code: url_for(endpoint, lang=code, **values) for code in ("en", "pt")}


def profile_data(lang):
    """Dados estruturados (schema.org): ligam o nome ao site, ao LinkedIn e ao GitHub."""
    profile = content.PROFILE
    page_url = content.SITE_URL + url_for("home", lang=lang)
    photo = url_for("static", filename=f"img/{profile['photo']}")
    return {
        "@context": "https://schema.org",
        "@type": "ProfilePage",
        "url": page_url,
        "inLanguage": "pt-BR" if lang == "pt" else "en",
        "mainEntity": {
            "@type": "Person",
            "name": profile["name"],
            "jobTitle": translate(profile["role"], lang),
            "description": translate(profile["focus"], lang),
            "image": content.SITE_URL + photo,
            "url": content.SITE_URL + "/",
            "worksFor": {"@type": "Organization", "name": "TOTVS"},
            "sameAs": [link["url"] for link in profile["links"] if link["url"].startswith("https")],
        },
    }


def page_context(lang):
    """Tudo que qualquer página precisa, já no idioma certo."""

    def t(value):
        return translate(value, lang)

    def period(item):
        return format_period(item["start"], item["end"], lang)

    return {
        "lang": lang,
        "html_lang": "pt-BR" if lang == "pt" else "en",
        "t": t,
        "period": period,
        "visible": visible,
        "ui": content.UI,
        "profile": content.PROFILE,
        "cv_url": cv_url(lang),
        "site_url": content.SITE_URL,
        "has_photo": lambda name: photo_exists(app.static_folder, name),
        "photo_size": lambda name: photo_size(app.static_folder, name),
        # Páginas com tradução trocam este valor pelo próprio endereço.
        "language_urls": both_languages("home"),
    }


# Duas rotas, uma função: "defaults" diz qual idioma cada endereço representa.
@app.route("/", defaults={"lang": "en"})
@app.route("/pt/", defaults={"lang": "pt"})
def home(lang):
    return render_template(
        "home.html",
        **page_context(lang),
        profile_data=profile_data(lang),
        trips=content.TRIPS,
        projects=visible(content.PROJECTS),
        skills=content.SKILLS,
        case_studies=visible(content.CASE_STUDIES),
        timeline=sort_timeline(visible(content.TIMELINE)),
        categories=content.CATEGORIES,
        certifications=visible(content.CERTIFICATIONS),
        highlights=visible(content.HIGHLIGHTS),
        awards=visible(content.AWARDS),
        volunteering=visible(content.VOLUNTEERING),
        beyond=content.BEYOND,
    )


# <slug> é uma parte variável do endereço: ela chega como argumento da função.
@app.route("/case-studies/<slug>/", defaults={"lang": "en"})
@app.route("/pt/case-studies/<slug>/", defaults={"lang": "pt"})
def case_study(slug, lang):
    study = find_by_slug(visible(content.CASE_STUDIES), slug)
    if study is None:
        abort(404)

    context = page_context(lang)
    context["language_urls"] = both_languages("case_study", slug=slug)
    return render_template("case_study.html", **context, study=study)


# O menu desta página continua em inglês; só o miolo está em alemão.
@app.route("/de/")
def german():
    context = page_context("en")
    context["html_lang"] = "de"
    return render_template("german.html", **context, german=content.GERMAN)


# Para os buscadores: o robots.txt aponta para o sitemap, que lista as páginas.
@app.route("/sitemap.xml")
def sitemap():
    pages = [both_languages("home")]
    pages += [both_languages("case_study", slug=s["slug"]) for s in visible(content.CASE_STUDIES)]
    xml = render_template("sitemap.xml", pages=pages, site_url=content.SITE_URL)
    return Response(xml, mimetype="text/xml")


@app.route("/robots.txt")
def robots():
    text = f"User-agent: *\nAllow: /\nSitemap: {content.SITE_URL}/sitemap.xml\n"
    return Response(text, mimetype="text/plain")


# O GitHub Pages mostra este arquivo quando o endereço não existe.
@app.route("/404.html")
def not_found():
    return render_template("404.html", **page_context("en"))
