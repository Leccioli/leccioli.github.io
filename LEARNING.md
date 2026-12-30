# LEARNING.md

Diário do que aprendi construindo este site. Um resumo curto e um exemplo por conceito.

---

## Etapa 1: Ambiente

### Interpretador e o launcher `py`
O Python é interpretado: o `python.exe` lê e executa o código, sem um passo de compilação como `dart compile`.
No Windows, o `py` é um seletor de versões que funciona mesmo sem o Python no `PATH`.

```powershell
py --version        # versão padrão
py -3.14 --version  # uma versão específica (o hífen é obrigatório)
```

### `PATH` é uma cópia por processo
Cada processo recebe uma cópia das variáveis de ambiente quando é criado.
Depois de instalar algo, é preciso abrir um terminal novo para enxergar o `PATH` atualizado.
O Windows procura o executável percorrendo o `PATH` em ordem, e o primeiro que encontrar vence.

```powershell
where.exe python    # lista todos, em ordem de prioridade
# no PowerShell, "where" sozinho é Where-Object, não este comando
```

### `python -m <módulo>`
Executa um módulo como programa. Vários utilitários vêm embutidos assim.
Em Dart, o parecido é `dart run pacote:comando`.

### venv (ambiente virtual)
O `pip` instala no Python global por padrão. Um venv é um Python "particular" do projeto, dentro da pasta `.venv/`.
Ativar o venv coloca `.venv\Scripts` no início do `PATH` **só do terminal atual**. O `deactivate` desfaz.
Em Dart, o `pub` já isola as dependências por projeto. No Python, você faz isso explicitamente.

```powershell
py -3.14 -m venv .venv          # cria
.\.venv\Scripts\Activate.ps1    # ativa (prompt mostra "(.venv)")
deactivate                      # desativa
```

### pip e `requirements.txt`
`python -m pip` garante que o pip usado é o do Python que você está chamando.
O `requirements.txt` com versões fixas (`==`) é o equivalente ao `pubspec.lock`.
Instalar um pacote traz as dependências transitivas dele: o Flask trouxe 6 outros.
Cada dependência é código de terceiros, ou seja, superfície de ataque.

```powershell
python -m pip install flask
python -m pip freeze > requirements.txt   # salva o estado exato
python -m pip install -r requirements.txt # recria em outra máquina
```

### Codificação de arquivos
O Windows PowerShell 5.1 grava com `>` em UTF-16 (2 bytes por letra, começa com `FF FE`).
O PowerShell 7 grava em UTF-8 sem BOM, o formato esperado por Git, GitHub e Linux.
BOM é uma assinatura no início do arquivo (`EF BB BF` em UTF-8).

### Git: identidade por repositório
O e-mail do commit é público em repos públicos.
Em repos pessoais, uso o e-mail noreply do GitHub, configurado sem `--global`.

```powershell
git config user.email "ID+usuario@users.noreply.github.com"
```

### Fim de linha e `.gitattributes`
Windows usa CRLF (`\r\n`), Linux usa LF (`\n`). O CI roda em Linux.
A linha abaixo guarda tudo em LF no repositório:

```
* text=auto eol=lf
```

Lição prática: um erro de digitação (`eol=ld`) **não gera erro**, o Git só ignora o valor.
Arquivos de configuração falham em silêncio. Sempre confira se surtiram efeito.

### `.gitignore`
Padrões de arquivos que o Git não deve versionar: `.venv/`, `__pycache__/`, `build/`, `.env`.
O `!` cria uma exceção: `!.env.example` volta a incluir um arquivo que outra regra ignorou.

---

## Etapa 2: Flask

### Rota
O `@app.route("/")` é um decorator: registra a função logo abaixo como resposta para aquele endereço.
Uma parte variável vai entre `<>` e chega como argumento da função.

```python
@app.route("/case-studies/<slug>/", defaults={"lang": "en"})
def case_study(slug, lang): ...
```

### Uma função, dois idiomas
Duas rotas apontam para a mesma função `home`, e o `defaults` diz o idioma de cada uma: `/` em inglês, `/pt/` em português.
Cada idioma tem endereço próprio para o Google indexar os dois e para eu poder mandar o link certo.

### `url_for` em vez de endereço escrito à mão
`url_for("home", lang="pt")` devolve `/pt/`. Se a rota mudar, os links acompanham.

### Templates (Jinja)
`{% %}` executa (laço, condição) e `{{ }}` escreve um valor.
O `base.html` tem o que se repete, e as outras páginas usam `{% extends %}` e preenchem os blocos.
O Jinja escapa HTML por padrão, o que protege contra XSS quando o texto vem de fora.

## Etapa 3: Organização

### Conteúdo separado do código
Os textos ficam em `content.py`, como listas e dicionários. Atualizar o site não exige mexer em rota nem em HTML.
É um arquivo Python, e não um banco de dados, porque só eu edito e o Git já guarda o histórico.

### Rascunhos
Um item com `"draft": True` só aparece com `--debug`. Mas o arquivo está no repositório: **rascunho não é segredo**.

### Funções puras em `helpers.py`
Recebem dados e devolvem dados, sem depender do Flask. Por isso são fáceis de testar.

## Etapa 4: Testes e site estático

### pytest
Uma função que começa com `test_` e usa `assert`. A `fixture` prepara algo que vários testes usam.
Os testes daqui também protegem regras: rascunho não vaza, foto não tem GPS, todo texto existe nos dois idiomas.

### Frozen-Flask
Visita cada rota e salva a resposta como arquivo em `build/`. O GitHub Pages só serve arquivos, não roda Python.
Vantagem: não há servidor meu no ar para manter ou para ser atacado.

## Etapa 5: Publicação

### GitHub Actions
O `.github/workflows/deploy.yml` roda a cada `git push` na `main`: instala, testa, gera e publica.
Se um teste falha, os passos seguintes não rodam e o site no ar não muda.

## Etapa 6: Segunda versão, movimento

### Conteúdo primeiro, animação depois
O HTML sai do Flask completo e visível. O JavaScript só acrescenta: esconde o que está abaixo da tela e mostra na hora certa.
Se ele não carregar, a página continua inteira. Isso se chama melhoria progressiva.

### `IntersectionObserver`
Avisa quando um elemento entra na tela. Substitui conferir a posição de tudo a cada rolagem, que é lento.
Eu o usava para as seções surgirem aos poucos. Depois tirei: o conteúdo aparece na hora, e a linha vermelha já dá o movimento.

### Desenhar uma linha com `stroke-dashoffset`
O traço vira um tracejado com um único traço do tamanho da linha. O `dashoffset` empurra esse traço para fora.
Reduzir o valor até zero faz a linha parecer que está sendo desenhada.

### `requestAnimationFrame`
Pede ao navegador para rodar uma função antes do próximo quadro. A cada quadro, a linha anda uma parte do que falta.

### Por que só `transform` e `opacity`
Mudar altura ou margem obriga o navegador a recalcular a página. Essas duas propriedades não, então a animação fica lisa.

### `prefers-reduced-motion`
Algumas pessoas passam mal com movimento e ligam essa opção no sistema. O site respeita: tudo aparece pronto.

### `loop` do Jinja e `{% include %}`
Dentro de um `for`, `loop.index0` é a posição do item. Mas um arquivo incluído com `include` não enxerga o `loop` de fora.

### Entrada em sequência
O CSS calcula a espera com `calc(var(--i, 0) * 75ms)`, e cada item do topo diz a sua posição:

```html
<p class="tagline in" style="--i: 3">
```

### Botão "ver tudo"
`classList.toggle("collapsed")` devolve `true` se a classe ficou e `false` se saiu. Com isso atualizo o texto e o `aria-expanded`, que avisa leitores de tela.
Quem esconde os itens é o JavaScript: se ele falhar, o botão não aparece, mas a lista fica completa.

### Um teste que prova outro teste
Um teste que nunca falha não prova nada. `test_confirm_check_really_fails` coloca um `[CONFIRMAR]` de propósito e confere se o teste principal reclama.
O deploy roda os testes antes de publicar, então um `[CONFIRMAR]` esquecido bloqueia a publicação.

## Etapa 7: Acessibilidade

### HTML certo resolve a maior parte
`button`, `nav`, `h1` a `h3` e listas já dizem ao leitor de tela o que cada coisa é e funcionam no teclado. Uma `div` com clique não.
`role="list"` parece repetido, mas o Safari deixa de anunciar a lista quando o CSS tira os marcadores.

### Estados que não se veem
`aria-expanded` diz se o menu está aberto, e `aria-pressed` diz qual filtro está ativo.

### Topo que some e volta
Quando o foco do teclado entra no topo, ele reaparece: ninguém pode navegar por links que não vê.
O `scroll-padding` reserva espaço para o topo fixo não cobrir o título da seção.

### Links que fazem sentido sozinhos
Leitores de tela listam os links fora do contexto. Dois "Código-fonte" iguais não ajudam; "Código do Extrato" ajuda.

### Verificador automático não basta
O axe acha contraste ruim e rótulo faltando, mas não sabe se o texto alternativo é bom. Por isso também testei só com o teclado.

### Contraste vira teste
A WCAG pede contraste de pelo menos 4,5 entre texto e fundo. `test_colors_are_readable` lê as cores do CSS e faz a conta.
Se eu trocar uma cor e o texto ficar difícil de ler, o site não é publicado.

## Etapa 8: Identidade

### Cores com nome
As cores ficam em `:root`, como `--roll` e `--ink`, e o resto do CSS usa `var(--roll)`. Mudar um valor ali muda o site inteiro.

### A primeira tela é menor do que parece
No meu notebook sobram uns 590 px de altura para a página. A foto estava alinhada à base do topo e só aparecia rolando.
Com `align-self: start` ela sobe para o alto da coluna.

### Máscara para o papel rasgado
A borda picotada é um `mask` com `conic-gradient` repetido a cada 24 px. Não precisa de imagem.

### `100vw` conta a barra de rolagem
A faixa amarela usava `50vw` para ir de ponta a ponta. No Windows a barra ocupa 15 px, e a página ficava mais larga que a tela.
Agora cada seção já ocupa a largura toda e a margem fica no `padding`. Meu teste não via o erro porque o navegador automático esconde a barra.

### Open Graph
As tags `og:` montam o cartão que aparece quando alguém cola o link no LinkedIn ou no WhatsApp.
A imagem tem 1200 x 630 e precisa do endereço completo, com `https://`.

### Sitemap e robots.txt
O `robots.txt` diz ao buscador onde está o `sitemap.xml`, e o sitemap lista cada página e a versão dela no outro idioma.
São rotas do Flask como as outras: só muda o `mimetype`, que avisa ao navegador que a resposta não é HTML.

### Função no lugar de código repetido
O endereço nos dois idiomas era montado em dois lugares, e o sitemap seria o terceiro e o quarto. Virou `both_languages()`.
O `**values` repassa o que a rota precisar, como o `slug` do estudo de caso.

### Cuidado com `.items` no Jinja
Em `skill.items`, o Jinja encontra o método `items()` do dicionário antes da chave "items". Por isso a chave se chama `list`.

### `:has()` escolhe pelo conteúdo
`.volunteering li:has(img)` pega só os itens que têm foto e lhes dá a linha inteira. Se eu tirar a foto, o item volta sozinho ao tamanho normal.

### Link em nova aba precisa avisar
`target="_blank"` abre outra aba. Quem usa leitor de tela não vê isso acontecer, então o link diz "(abre em nova aba)" em um texto escondido, e a seta avisa quem enxerga.
O `rel="noopener"` impede que o outro site controle a aba do meu.

### A letra provisória precisa ter a mesma largura
Enquanto a fonte baixa, o navegador usa outra. A dos títulos era uns 17% mais estreita, então o texto mudava de linha quando a definitiva chegava.
O `size-adjust` estica a provisória, e o `preload` pede as fontes antes de o navegador ler o CSS. Essa medida de "pulo" se chama CLS, e o Google considera bom até 0,1.

### Dados estruturados
O bloco `application/ld+json` descreve a página para o Google: é o perfil de uma pessoa, com este nome e estes links.
O `tojson` do Jinja transforma o dicionário do Python em JSON e troca caracteres perigosos, como o `<`.

### Largura e altura no `<img>`
Com `width` e `height`, o navegador calcula a proporção e guarda o lugar da foto antes de ela chegar. O CSS continua mandando no tamanho final.
Na trajetória isso não bastava, porque o CSS também limita a altura. Ali a proporção vai em uma variável, `--ratio`, e o CSS faz a conta da largura.
O `fetchpriority="high"` põe o retrato na frente da fila, porque ele é a maior coisa da primeira tela.

### Página fora do Google
A `/de/` é uma brincadeira, então leva `noindex` e fica fora do sitemap. Não bloqueei no `robots.txt` de propósito: bloqueado, o Google nem leria o `noindex`.
O `{% block search %}` do `base.html` deixa essa página trocar só aquele trecho do `<head>`.
