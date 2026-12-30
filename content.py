"""Todo o conteúdo do site. Para atualizar um texto, edite só este arquivo.

- Texto traduzido: {"en": "...", "pt": "..."}
- Datas: "AAAA-MM"; end=None significa "até hoje"
- draft=True: só aparece no seu computador, com `flask --app app run --debug`

Atenção: o repositório pode ser público. Rascunho não aparece no site,
mas aparece aqui. Não escreva neste arquivo nada que seja privado.
"""

SITE_URL = "https://leccioli.github.io"

PROFILE = {
    "name": "Vinicius Leccioli",
    "role": {"en": "Mobile Developer", "pt": "Desenvolvedor mobile"},
    "focus": {
        "en": "Flutter, Payment Apps, Application Security",
        "pt": "Flutter, apps de pagamento, segurança de aplicações",
    },
    "location": {"en": "Rio de Janeiro, Brazil", "pt": "Rio de Janeiro, Brasil"},
    "photo": "retrato.webp",
    # O botão aparece sozinho quando o arquivo existe em static/cv.
    "cv": {"en": "Vinicius-Leccioli-CV-EN.pdf", "pt": "Vinicius-Leccioli-CV-PT.pdf"},
    "now": {
        "en": "Now at TOTVS, based in Rio de Janeiro, Brazil",
        "pt": "Hoje na TOTVS, no Rio de Janeiro",
    },
    "tagline": {
        "en": "I like the hard bugs, the ones you only solve by looking at the app, the API "
              "and the database together.",
        "pt": "Gosto dos bugs difíceis, aqueles que só se resolvem olhando o app, a API e o "
              "banco de dados juntos.",
    },
    "github": "https://github.com/Leccioli",
    "languages": {
        "en": "Portuguese (native), English (fluent), German (basic, A1)",
        "pt": "Português (nativo), inglês (fluente), alemão (básico, A1)",
    },
    "links": [
        {"label": "LinkedIn", "url": "https://www.linkedin.com/in/vinicius-leccioli/"},
        {"label": "GitHub", "url": "https://github.com/Leccioli"},
        # O endereço escrito serve para quem prefere copiar.
        {"label": "viniciusleccioli@hotmail.com", "url": "mailto:viniciusleccioli@hotmail.com"},
    ],
}

# Experiência internacional, no topo. Diz o que foi, onde e quando:
# só o nome da cidade faria parecer que eu morei nesses lugares.
TRIPS = [
    {
        "what": {"en": "English exchange program, one month", "pt": "Intercâmbio de inglês, um mês"},
        "place": {"en": "Cambridge, England", "pt": "Cambridge, Inglaterra"},
        "date": "2018-01",
    },
    {
        "what": {
            "en": "International science competition for students",
            "pt": "Competição internacional de ciências para estudantes",
        },
        "place": {"en": "Lucknow, India", "pt": "Lucknow, Índia"},
        "date": "2018-11",
    },
    {
        "what": {
            "en": "International competition for young entrepreneurs",
            "pt": "Competição internacional para jovens empreendedores",
        },
        "place": {"en": "Haifa, Israel", "pt": "Haifa, Israel"},
        "date": "2019-07",
    },
]

# "layout" escolhe o formato do cartão: "featured" (destaque), "half" ou "wide".
PROJECTS = [
    {
        "title": "Self Checkout",
        "layout": "featured",
        "org": "TOTVS",
        "start": "2026-08",
        "end": None,
        "summary": {
            "en": "A self-service kiosk where hotel guests check themselves out. It was "
                  "the team's first app for the end customer rather than a trained operator.",
            "pt": "Um totem de autoatendimento em que o hóspede faz o próprio checkout. Foi "
                  "o primeiro app do time para o cliente final, e não para um operador treinado.",
        },
        "points": [
            {
                "en": "Built the first version on top of the suite's self-service app, using AI "
                      "as a development tool, with support from the tech lead and an analyst.",
                "pt": "Construí a primeira versão sobre o app de autoatendimento da suíte, usando "
                      "IA como ferramenta de desenvolvimento, com apoio do tech lead e de um analista.",
            },
            {
                "en": "Structured the full module: guest identification, reservation, payment, "
                      "invoice and digital signature.",
                "pt": "Estruturei o módulo completo: identificação do hóspede, reserva, pagamento, "
                      "nota fiscal e assinatura digital.",
            },
            {
                "en": "Shown at Equipotel 2026 and now being prepared for a pilot.",
                "pt": "Apresentado na Equipotel 2026 e agora em preparação para um piloto.",
            },
        ],
        "tags": ["Flutter", {"en": "Kiosk", "pt": "Totem"}, {"en": "Payments", "pt": "Pagamentos"}],
        "links": [
            {
                "label": {
                    "en": "About the event: Revista Hotéis (in Portuguese)",
                    "pt": "Sobre o evento: Revista Hotéis",
                },
                "url": "https://revistahoteis.com.br/totvs-traz-evolucao-das-plataformas-e-novidades-na-63a-equipotel/",
            }
        ],
    },
    {
        "title": "Meu Checkout",
        "layout": "half",
        "org": "TOTVS",
        "start": "2025-09",
        "end": None,
        "summary": {
            "en": "Lets front desk staff check guests out on a payment terminal or phone.",
            "pt": "Permite que a recepção faça o checkout do hóspede em um terminal de "
                  "pagamento ou no celular.",
        },
        "points": [
            {
                "en": "Followed the app from first validation to production.",
                "pt": "Acompanhei o app da primeira validação até a produção.",
            },
            {
                "en": "Adapted the reservation screen to SmartPOS and built standalone "
                      "payments end to end.",
                "pt": "Adaptei a tela de reserva para SmartPOS e construí o pagamento avulso "
                      "de ponta a ponta.",
            },
        ],
        "tags": ["Flutter", "SmartPOS", {"en": "Payments", "pt": "Pagamentos"}],
    },
    {
        "title": "Minha Comanda Eletrônica",
        "layout": "half",
        "org": "TOTVS",
        "start": "2025-07",
        "end": None,
        "summary": {
            "en": "Electronic ordering for hotel restaurants and bars, on SmartPOS "
                  "terminals, tablets and iOS.",
            "pt": "Comanda eletrônica para restaurantes e bares de hotéis, em terminais "
                  "SmartPOS, tablets e iOS.",
        },
        "points": [
            {
                "en": "Redesigned the ordering flow.",
                "pt": "Redesenhei o fluxo de pedidos.",
            },
            {
                "en": "Added PIN re-authentication after inactivity and built NFC card reading.",
                "pt": "Adicionei reautenticação por PIN após inatividade e construí a leitura "
                      "de cartão por NFC.",
            },
        ],
        "tags": ["Flutter", "SmartPOS", "NFC"],
    },
    {
        "title": "Bible App",
        "layout": "wide",
        "image": "bible-app.webp",
        "image_alt": {
            "en": "Two Bible App screens: the list of chapters in Psalms and the reader open at Psalm 23",
            "pt": "Duas telas do Bible App, em inglês: a lista de capítulos de Salmos e a leitura do Salmo 23",
        },
        "org": {"en": "Personal project", "pt": "Projeto pessoal"},
        "summary": {
            "en": "I started it to learn Flutter and API requests, with help from AI. I'm a "
                  "Christian, so I chose the Bible. It's not finished yet.",
            "pt": "Comecei para aprender Flutter e requisições a uma API, com ajuda de IA. Sou "
                  "cristão, então escolhi a Bíblia. Ainda não terminei.",
        },
        "points": [
            {
                "en": "Reader with navigation between chapters.",
                "pt": "Leitor com navegação entre capítulos.",
            },
            {
                "en": "Keyword search and a verse of the day.",
                "pt": "Busca por palavra e versículo do dia.",
            },
            {
                "en": "Cubit, a repository layer and tests.",
                "pt": "Cubit, camada de repositório e testes.",
            },
        ],
        "tags": ["Flutter", "Cubit", {"en": "Tests", "pt": "Testes"}],
        "links": [
            {
                "label": {"en": "Bible App source code", "pt": "Código do Bible App"},
                "url": "https://github.com/Leccioli/bible-app",
            }
        ],
    },
    {
        "title": "Extrato",
        "layout": "wide",
        "image": "extrato.webp",
        "image_alt": {
            "en": "Extrato home screen with sample data: how much is left to spend this week "
                  "and a bar for each day",
            "pt": "Tela inicial do Extrato com dados de exemplo: quanto ainda dá para gastar na "
                  "semana e uma barra para cada dia",
        },
        "org": {"en": "Personal project", "pt": "Projeto pessoal"},
        "summary": {
            "en": "I pay for a lot in installments, and no app gave me a clear view of my "
                  "cash flow. So I made my own.",
            "pt": "Parcelo muita coisa no cartão e nenhum app me mostrava bem o fluxo de caixa. "
                  "Então fiz um para mim.",
        },
        "points": [
            {
                "en": "Does not send your data over the network: its Content Security Policy "
                      "blocks background requests and form submissions.",
                "pt": "Não envia seus dados pela rede: a política de segurança da página (CSP) "
                      "bloqueia requisições em segundo plano e envio de formulários.",
            },
            {
                "en": "Compares card statements (PDF or CSV) with your records, all on the device.",
                "pt": "Compara a fatura do cartão (PDF ou CSV) com os seus registros, no próprio aparelho.",
            },
            {
                "en": "Installs on the phone and works offline.",
                "pt": "Pode ser instalado no celular e funciona offline.",
            },
            {
                "en": "Claude wrote the code. I set the requirements, tested it and reported the bugs.",
                "pt": "O Claude escreveu o código. Eu defini os requisitos, testei e apontei os bugs.",
            },
        ],
        "tags": ["JavaScript", "PWA", "CSP"],
        "links": [
            {
                "label": {"en": "Open Extrato (in Portuguese)", "pt": "Abrir o Extrato"},
                "url": "https://leccioli.github.io/extrato_app/",
            },
            {
                "label": {"en": "Extrato source code", "pt": "Código do Extrato"},
                "url": "https://github.com/Leccioli/extrato_app",
            },
        ],
    },
]

# As mesmas três linhas do CV. Ao mudar aqui, mude também no PDF.
SKILLS = [
    {
        "title": {"en": "Mobile", "pt": "Mobile"},
        "list": {
            "en": "Flutter, Dart, MVVM, DDD, BLoC/Cubit, NFC, payment integrations",
            "pt": "Flutter, Dart, MVVM, DDD, BLoC/Cubit, NFC, integração de pagamentos",
        },
    },
    {
        "title": {"en": "Security", "pt": "Segurança"},
        "list": {
            "en": "OWASP Top 10, OWASP MASVS, access control, safe logging",
            "pt": "OWASP Top 10, OWASP MASVS, controle de acesso, proteção de dados em logs",
        },
    },
    {
        "title": {"en": "Engineering", "pt": "Engenharia"},
        "list": {
            "en": "REST APIs, Git, Azure DevOps, CI/CD, automated tests, Datadog, Crashlytics",
            "pt": "APIs REST, Git, Azure DevOps, CI/CD, testes automatizados, Datadog, Crashlytics",
        },
    },
]

# Modelo de estudo de caso. Para criar um novo: copie o bloco, mude o slug
# (vira o endereço da página), escreva os textos e apague a linha "draft".
CASE_STUDIES = [
    {
        "slug": "template",
        "draft": True,
        "title": {"en": "Case study title", "pt": "Título do estudo de caso"},
        "summary": {
            "en": "One sentence: what was studied and what came out of it.",
            "pt": "Uma frase: o que foi estudado e o que saiu disso.",
        },
        "date": "2027-01",
        "tags": ["Flutter", "OWASP MASVS"],
        "sections": [
            {
                "title": {"en": "Context", "pt": "Contexto"},
                "paragraphs": [
                    {
                        "en": "What the app does, who uses it and why this matters.",
                        "pt": "O que o app faz, quem usa e por que isso importa.",
                    }
                ],
            },
            {
                "title": {"en": "The question", "pt": "A pergunta"},
                "paragraphs": [
                    {
                        "en": "The problem or hypothesis, in one or two sentences.",
                        "pt": "O problema ou a hipótese, em uma ou duas frases.",
                    }
                ],
            },
            {
                "title": {"en": "Investigation", "pt": "Investigação"},
                "paragraphs": [
                    {
                        "en": "What you tried, in order, including what did not work.",
                        "pt": "O que você tentou, em ordem, incluindo o que não funcionou.",
                    }
                ],
            },
            {
                "title": {"en": "Outcome", "pt": "Resultado"},
                "paragraphs": [
                    {
                        "en": "What you found or changed, and how you checked it.",
                        "pt": "O que você achou ou mudou, e como verificou.",
                    }
                ],
            },
            {
                "title": {"en": "What I learned", "pt": "O que aprendi"},
                "paragraphs": [
                    {
                        "en": "What you would do differently next time.",
                        "pt": "O que você faria diferente da próxima vez.",
                    }
                ],
            },
        ],
    },
]

CATEGORIES = {
    "work": {"en": "Work", "pt": "Trabalho"},
    "study": {"en": "Education", "pt": "Estudos"},
    "international": {"en": "International", "pt": "Internacional"},
}

# highlight=True: continua visível quando a trajetória está resumida.
TIMELINE = [
    # --- Trabalho ---
    {
        "category": "work",
        "start": "2026-05",
        "end": None,
        "highlight": True,
        "title": "Mobile Software Developer",
        "org": "TOTVS",
        "photo": "2026-equipotel.webp",
        "points": [
            {
                "en": "Suite of four Flutter apps for hotels, on SmartPOS terminals.",
                "pt": "Suíte de quatro apps Flutter para hotelaria, em terminais SmartPOS.",
            },
            {
                "en": "First version of a kiosk app for guests to check themselves out, "
                      "shown at Equipotel 2026.",
                "pt": "Primeira versão de um app de totem para o hóspede fazer o próprio "
                      "checkout, apresentada na Equipotel 2026.",
            },
            {
                "en": "NFC card reading and payment integrations.",
                "pt": "Leitura de cartão por NFC e integrações de pagamento.",
            },
            {
                "en": "Security and privacy review guided by LGPD (Brazil's data protection "
                      "law) and OWASP MASVS.",
                "pt": "Revisão de segurança e privacidade guiada por LGPD e OWASP MASVS.",
            },
            {
                "en": "Code review and releases on Google Play, the App Store and payment "
                      "acquirers' portals.",
                "pt": "Revisão de código e release na Google Play, na App Store e em portais "
                      "de adquirentes.",
            },
        ],
    },
    {
        "category": "work",
        "start": "2025-05",
        "end": "2026-04",
        "highlight": True,
        "title": {"en": "Mobile Development Intern", "pt": "Estagiário de desenvolvimento mobile"},
        "org": "TOTVS",
        "points": [
            {
                "en": "Redesigned the main flow of the electronic ordering app.",
                "pt": "Redesenho do fluxo principal do app de comanda eletrônica.",
            }
        ],
    },
    {
        "category": "work",
        "start": "2023-09",
        "end": "2024-05",
        "highlight": True,
        "title": "Marketing Automation Trainee",
        "org": "Instituto Infnet",
        "points": [
            {
                "en": "Modular chatbots, integrated with HubSpot and Google Sheets through webhooks.",
                "pt": "Chatbots modulares, integrados a HubSpot e Google Sheets por webhooks.",
            },
            {
                "en": "Joined as an intern in August 2023 and was promoted.",
                "pt": "Entrei como estagiário em agosto de 2023 e fui promovido.",
            },
        ],
    },
    {
        "category": "work",
        "start": "2022-06",
        "end": "2022-10",
        "highlight": True,
        "title": {
            "en": "Governance and Internal Controls Intern",
            "pt": "Estagiário de governança e controles internos",
        },
        "org": {
            "en": "PROOF, a cybersecurity company",
            "pt": "PROOF, empresa de cibersegurança",
        },
        "points": [
            {
                "en": "Coordinated communication between the Red Team, who test security by "
                      "simulating attacks, and clients.",
                "pt": "Coordenei a comunicação entre o Red Team, que testa a segurança simulando "
                      "ataques, e os clientes.",
            }
        ],
    },
    {
        "category": "work",
        "start": "2020-10",
        "end": "2024-05",
        "title": {"en": "Earlier experience", "pt": "Experiências anteriores"},
        "org": {
            "en": "Marketing, finance and real estate",
            "pt": "Marketing, finanças e imóveis",
        },
        "points": [
            {
                "en": "Festival do Café: performance marketing, freelance (2022–2024).",
                "pt": "Festival do Café: marketing de performance, freelance (2022–2024).",
            },
            {
                "en": "Leccioli Mídias: digital consulting, self-employed (2022–2023).",
                "pt": "Leccioli Mídias: consultoria digital, autônomo (2022–2023).",
            },
            {
                "en": "RMR Turismo: digital marketing internship (2022).",
                "pt": "RMR Turismo: estágio em marketing digital (2022).",
            },
            {
                "en": "Hurb: rotational program and financial planning internship (2021–2022).",
                "pt": "Hurb: programa rotacional e estágio em planejamento financeiro (2021–2022).",
            },
            {
                "en": "Brasil Brokers: commercial real estate agent (2020–2021).",
                "pt": "Brasil Brokers: corretor de imóveis comerciais (2020–2021).",
            },
        ],
    },
    # --- Estudos ---
    {
        "category": "study",
        "start": "2026-01",
        "end": "2026-11",
        "highlight": True,
        "title": {
            "en": "Postgraduate degree (MBA) in Cybersecurity",
            "pt": "MBA em Cibersegurança",
        },
        "org": "Descomplica",
    },
    {
        "category": "study",
        "start": "2025-04",
        "end": "2025-12",
        "title": {
            "en": "Postgraduate program in Cross-platform Mobile Development",
            "pt": "Pós em Desenvolvimento Mobile Multiplataforma",
        },
        "org": "Descomplica",
    },
    {
        "category": "study",
        "start": "2024-06",
        "end": "2025-03",
        "title": {
            "en": "Postgraduate program in AI for Marketing and Growth",
            "pt": "Pós em IA Aplicada a Marketing e Growth",
        },
        "org": "Descomplica",
    },
    {
        "category": "study",
        "start": "2023-11",
        "end": "2024-05",
        "title": {
            "en": "Postgraduate program in Business Intelligence",
            "pt": "Pós em Business Intelligence",
        },
        "org": "Descomplica",
    },
    {
        "category": "study",
        "start": "2022-07",
        "end": "2026-06",
        "highlight": True,
        "title": {
            "en": "Bachelor's degree in Computer Science",
            "pt": "Bacharelado em Ciência da Computação",
        },
        "org": "Descomplica",
    },
    {
        "category": "study",
        "start": "2021-01",
        "end": "2023-07",
        "title": {
            "en": "Bachelor's degree in Communication and Marketing",
            "pt": "Bacharelado em Comunicação e Marketing",
        },
        "org": "IBMR",
    },
    {
        "category": "study",
        "start": "2018-03",
        "end": "2020-06",
        "title": {"en": "High school, taught in English", "pt": "Ensino médio em inglês"},
        "org": "Rio International School",
        "photo": "2020-formatura.webp",
        "points": [
            {
                "en": "AP courses, the SAT and Model United Nations.",
                "pt": "AP, SAT e simulações da ONU.",
            }
        ],
    },
    # --- Internacional ---
    {
        "category": "international",
        "start": "2019-07",
        "end": "2019-07",
        "highlight": True,
        "title": "HaifaTeenTech",
        "org": {"en": "Haifa, Israel", "pt": "Haifa, Israel"},
        "photo": "2019-haifa-teentech.webp",
        "photo_caption": {
            "en": "With participants at HaifaTeenTech 2019",
            "pt": "Com participantes do HaifaTeenTech 2019",
        },
        "points": [
            {
                "en": "International competition for young entrepreneurs.",
                "pt": "Competição internacional para jovens empreendedores.",
            },
            {
                "en": "My team pitched an idea for travel groups: an app where the leader could "
                      "follow everyone by GPS, with a set area and alerts.",
                "pt": "Meu time propôs uma ideia para grupos de viagem: um app em que o líder "
                      "acompanharia todos por GPS, com área de passeio definida e alertas.",
            },
        ],
    },
    {
        "category": "international",
        "start": "2018-11",
        "end": "2018-11",
        "highlight": True,
        "title": "QUANTA 2018",
        "org": {"en": "Lucknow, India", "pt": "Lucknow, Índia"},
        "photo": "2018-india-quanta.webp",
        # A foto é de antes da viagem: a legenda evita parecer que foi na Índia.
        "photo_caption": {
            "en": "Members of the team in 2018, before the trip",
            "pt": "Integrantes da equipe em 2018, antes da viagem",
        },
        "links": [
            {
                "label": {
                    "en": "O Globo newspaper: the team raises money for the trip (in Portuguese)",
                    "pt": "O Globo: a vaquinha da equipe para a viagem",
                },
                "url": "https://oglobo.globo.com/rio/alunos-do-ensino-medio-fazem-vaquinha-para-arrecadar-dinheiro-ir-competicao-na-india-23141493",
            }
        ],
        "points": [
            {
                "en": "International science competition for students. I was part of the Brazilian "
                      "team Return 0, with four other high school students from Rio.",
                "pt": "Competição internacional de ciências para estudantes. Integrei a equipe "
                      "brasileira Return 0, com outros quatro alunos do ensino médio do Rio.",
            },
            {
                "en": "I took part in the science quiz and in the English debate on how technology "
                      "affects people's lives, arguing the side of its negative impacts.",
                "pt": "Participei do quiz de ciências e do debate em inglês sobre o impacto da "
                      "tecnologia na vida das pessoas, defendendo o lado dos impactos negativos.",
            },
            {
                "en": "Two of my teammates placed first among foreign students in the math quiz.",
                "pt": "Dois colegas da equipe ficaram em 1º lugar no quiz de matemática entre os "
                      "estudantes estrangeiros.",
            },
        ],
    },
    {
        "category": "international",
        "start": "2018-01",
        "end": "2018-01",
        "highlight": True,
        "title": {"en": "English exchange program", "pt": "Intercâmbio de inglês"},
        "org": {
            "en": "Studio Cambridge, Cambridge, England",
            "pt": "Studio Cambridge, Cambridge, Inglaterra",
        },
        "photo": "2018-cambridge.webp",
        # "Visita": estudei na Studio Cambridge, não na universidade.
        "photo_caption": {
            "en": "Visiting Trinity College during the exchange program",
            "pt": "Visita ao Trinity College durante o intercâmbio",
        },
        "points": [
            {
                "en": "A one-month course, living with a host family.",
                "pt": "Um mês de curso, morando com uma família anfitriã.",
            },
            {
                "en": "Reached C2 (CEFR) on the school's own English test.",
                "pt": "Nível C2 (CEFR) no teste de inglês da própria escola.",
            },
        ],
    },
]

HIGHLIGHTS = [
    {
        "value": "1520",
        "label": "SAT",
        "detail": {
            "en": "out of 1600, with 800 in Math (2019)",
            "pt": "de 1600, com 800 em Matemática (2019)",
        },
    },
    {
        "value": "115",
        "label": "TOEFL",
        "detail": {"en": "out of 120 (2019)", "pt": "de 120 (2019)"},
    },
    {
        "value": "2",
        "label": {"en": "Gold medals", "pt": "Medalhas de ouro"},
        "detail": {"en": "Kangaroo Math (2017 and 2019)", "pt": "Matemática Canguru (2017 e 2019)"},
    },
    {
        "value": {"en": "Best Delegate", "pt": "Melhor Delegado"},
        "label": "AleMUN",
        "detail": {
            "en": "UNICEF, Model United Nations at Escola Alemã Corcovado (2019)",
            "pt": "UNICEF, simulação da ONU na Escola Alemã Corcovado (2019)",
        },
    },
]

AWARDS = [
    {
        "title": "AP Scholar with Distinction",
        "result": {
            "en": "Score of 5 in Calculus BC and in Macroeconomics, 2020",
            "pt": "Nota 5 em Calculus BC e em Macroeconomics, 2020",
        },
    },
    {
        "title": "Olimpíada Brasileira do Saber",
        "result": {
            "en": "Gold and 2nd place in the English debate, 2017",
            "pt": "Ouro e 2º lugar no debate em inglês, 2017",
        },
    },
    {
        "title": {"en": "Linguistics Olympiad", "pt": "Olimpíada de Linguística"},
        "result": {"en": "Silver, 2018. Bronze, 2019", "pt": "Prata, 2018. Bronze, 2019"},
    },
    {
        "title": {"en": "Geography Olympiad", "pt": "Olimpíada de Geografia"},
        "result": {
            "en": "Silver, 2017 and 2018. Bronze, 2019",
            "pt": "Prata, 2017 e 2018. Bronze, 2019",
        },
    },
    {
        "title": {"en": "Astronomy Olympiad", "pt": "Olimpíada de Astronomia"},
        "result": {"en": "Silver, 2017", "pt": "Prata, 2017"},
    },
    {
        "title": {
            "en": "Rio de Janeiro State Math Olympiad (OMERJ)",
            "pt": "Olimpíada de Matemática do Estado do Rio (OMERJ)",
        },
        "result": {"en": "Bronze, 2016", "pt": "Bronze, 2016"},
    },
    {
        "title": "Certificate of Academic Achievement",
        "result": {
            "en": "Rio International School, for overall performance, 2019",
            "pt": "Rio International School, por desempenho geral, 2019",
        },
    },
]

CERTIFICATIONS = [
    {"title": "AWS Certified Cloud Practitioner", "date": "2026-12"},
    {"title": "Google Cloud Generative AI Leader", "date": "2026-12"},
    {
        "title": {"en": "Magalu Cloud Fundamentals", "pt": "Magalu Cloud Fundamentos"},
        "date": "2026-11",
    },
    {"title": "Cisco Junior Cybersecurity Analyst Career Path", "date": "2026-07"},
    {"title": "Cisco Network Technician Career Path", "date": "2026-06"},
    {"title": "Security Champions, CECyber", "in_progress": True},
]

VOLUNTEERING = [
    {
        "start": "2025-01",
        "end": None,
        "title": {
            "en": "Translation coordinator and simultaneous interpreter",
            "pt": "Coordenador de tradução e intérprete simultâneo",
        },
        "org": "OneNation Ministry",
        "detail": {"en": "Portuguese and English", "pt": "Português e inglês"},
        "photo": "2025-interprete.webp",
    },
    {
        "start": "2020-06",
        "end": "2020-12",
        "title": {"en": "Math study materials", "pt": "Apostilas de matemática"},
        "org": "explicaENEM",
        "detail": {
            "en": "Produced math workbooks",
            "pt": "Produção de apostilas",
        },
    },
    {
        "start": "2019-07",
        "end": "2019-07",
        "title": {
            "en": "Camp monitor and teaching assistant",
            "pt": "Monitor de acampamento e assistente de ensino",
        },
        "org": "OCEAN Imersão em Idiomas",
        "detail": {"en": "Language immersion camp", "pt": "Acampamento de imersão em idiomas"},
    },
]

# O lado pessoal, no fim da página.
BEYOND = {
    "title": "Barista",
    "photo": "barista.webp",
    "photo_alt": {
        "en": "Vinicius pouring steamed milk into a cup of coffee",
        "pt": "Vinicius colocando leite vaporizado em um copo de café",
    },
    "text": {
        "en": "Some weekends I trade the keyboard for the espresso machine and work events "
              "as a freelance barista for Mizani.",
        "pt": "Em alguns fins de semana, troco o teclado pela máquina de espresso e trabalho "
              "em eventos como barista freelancer da Mizani.",
    },
    "points": [
        {
            "en": "SCA (Specialty Coffee Association) certificate: Barista Skills Intermediate.",
            "pt": "Certificado da SCA (Specialty Coffee Association): Barista Skills Intermediate.",
        },
        {
            "en": "Courses in water for coffee, multisensory perception and latte art.",
            "pt": "Cursos de água para café, percepção multissensorial e latte art.",
        },
    ],
}

# A página /de/, uma brincadeira. O alemão não tem tradução de propósito.
GERMAN = {
    "title": "Ach nee!",
    "notice": "Achtung, Baustelle: Mein Deutsch ist noch im Bau.",
    "rows": [
        ("Niveau", "A1"),
        ("Fortschritt", "langsam, aber pünktlich"),
        ("Status", "Bitte warten"),
    ],
    "warning": "Eltern haften für ihre Kinder.",
    "english": "Vinicius's German is still under construction. Level A1: slow, but punctual.",
}

# Textos fixos da interface.
UI = {
    "projects": {"en": "Projects", "pt": "Projetos"},
    "see_projects": {"en": "See projects", "pt": "Ver projetos"},
    "see_all": {"en": "See all", "pt": "Ver tudo"},
    "see_less": {"en": "See less", "pt": "Ver menos"},
    "skills": {"en": "Skills", "pt": "Competências"},
    "timeline": {"en": "My path", "pt": "Minha trajetória"},
    "achievements": {"en": "Achievements", "pt": "Conquistas"},
    "volunteering": {"en": "Volunteering", "pt": "Voluntariado"},
    "beyond": {"en": "Beyond code", "pt": "Além do código"},
    "contact": {"en": "Contact", "pt": "Contato"},
    "case_studies": {"en": "Mobile security case studies", "pt": "Estudos de caso de segurança mobile"},
    "all": {"en": "All", "pt": "Tudo"},
    "filter": {"en": "Filter the timeline", "pt": "Filtrar a linha do tempo"},
    "awards": {"en": "Exams, olympiads and school", "pt": "Provas, olimpíadas e escola"},
    "certifications": {"en": "Certifications", "pt": "Certificações"},
    "in_progress": {"en": "In progress", "pt": "Em andamento"},
    "languages": {"en": "Languages", "pt": "Idiomas"},
    "trips": {"en": "International experience", "pt": "Experiência internacional"},
    "cv": {"en": "Download CV (PDF)", "pt": "Baixar CV (PDF)"},
    "new_tab": {"en": "(opens in a new tab)", "pt": "(abre em nova aba)"},
    "skip": {"en": "Skip to content", "pt": "Pular para o conteúdo"},
    "menu": {"en": "Sections", "pt": "Seções"},
    "language": {"en": "Language", "pt": "Idioma"},
    "back": {"en": "Back to projects", "pt": "Voltar aos projetos"},
    "draft": {"en": "Draft", "pt": "Rascunho"},
    "footer": {"en": "Built with Python and Flask.", "pt": "Feito com Python e Flask."},
    "not_found": {"en": "This page does not exist", "pt": "Esta página não existe"},
    "not_found_text": {
        "en": "The address may have changed. The home page has everything.",
        "pt": "O endereço pode ter mudado. A página inicial tem tudo.",
    },
    "go_home": {"en": "Go to the home page", "pt": "Ir para a página inicial"},
}
