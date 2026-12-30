"""Gera a versão estática em build/. Uso: python freeze.py"""

import warnings

from flask_frozen import Freezer, MissingURLGeneratorWarning

import content
from app import app, visible

app.debug = False  # garante que nenhum rascunho seja publicado
freezer = Freezer(app)


# O Frozen-Flask visita cada endereço e salva a resposta como arquivo.
# Para rotas com parâmetros, precisamos dizer quais valores existem.
@freezer.register_generator
def home():
    yield {"lang": "en"}
    yield {"lang": "pt"}


@freezer.register_generator
def german():
    yield {}


@freezer.register_generator
def case_study():
    for study in visible(content.CASE_STUDIES):
        yield {"slug": study["slug"], "lang": "en"}
        yield {"slug": study["slug"], "lang": "pt"}


if __name__ == "__main__":
    # Sem estudo de caso publicado, a rota não gera páginas. Isso é esperado.
    warnings.filterwarnings("ignore", category=MissingURLGeneratorWarning)
    pages = freezer.freeze()
    print(f"{len(pages)} arquivos gerados em build/")
