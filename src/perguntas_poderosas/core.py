"""ARA 134 — Perguntas Poderosas: núcleo local.

Gera perguntas por nível da taxonomia de Bloom revisada a partir de um
tema, avalia perguntas escritas pela pessoa (nível provável, abertura,
qualidade) e monta um plano de estudo socrático. Sem rede, sem nuvem.
"""
import re
import unicodedata

NIVEIS = ["lembrar", "entender", "aplicar", "analisar", "avaliar", "criar"]

ROTULOS = {
    "lembrar": "Lembrar",
    "entender": "Entender",
    "aplicar": "Aplicar",
    "analisar": "Analisar",
    "avaliar": "Avaliar",
    "criar": "Criar",
}

DESCRICOES = {
    "lembrar": "recuperar fatos, termos e definições",
    "entender": "explicar com as próprias palavras",
    "aplicar": "usar em situação nova e concreta",
    "analisar": "separar partes, causas e relações",
    "avaliar": "julgar com critérios e evidências",
    "criar": "combinar ideias e produzir algo novo",
}

# Modelos com {tema} e {contexto}. Determinísticos: rotação por índice.
MODELOS = {
    "lembrar": [
        "Quais são os termos-chave de {tema} e o que cada um significa?",
        "Que fatos essenciais sobre {tema} você listaria de memória?",
        "Qual é a definição mais precisa de {tema} que você consegue dar sem consultar nada?",
        "Quais são as datas, nomes ou números que estruturam {tema}?",
        "Se tivesse de recitar o mapa de {tema} em um minuto, o que entraria?",
    ],
    "entender": [
        "Como você explicaria {tema} para alguém de 12 anos, sem usar jargão?",
        "Qual é a ideia central de {tema} em uma única frase?",
        "Que exemplo do cotidiano ilustra {tema} melhor do que a definição?",
        "O que em {tema} costuma ser confundido com outra coisa — e qual é a diferença?",
        "Se {tema} fosse uma história, quem seriam os personagens e qual seria o conflito?",
    ],
    "aplicar": [
        "Como você usaria {tema} para resolver um problema real de {contexto}?",
        "Que passo a passo você seguiria para aplicar {tema} amanhã, com o que já tem?",
        "Em que situação de {contexto} {tema} muda a decisão que você tomaria?",
        "Que erro comum aparece ao aplicar {tema} pela primeira vez — e como evitá-lo?",
        "Se o cenário mudasse (menos tempo, menos recursos), como adaptaria {tema}?",
    ],
    "analisar": [
        "Quais são as partes de {tema} e como elas se influenciam mutuamente?",
        "Que causas profundas explicam o comportamento de {tema}, além dos sintomas?",
        "Onde {tema} funciona bem e onde quebra — o que muda entre os dois casos?",
        "Que pressupostos escondidos sustentam {tema} sem serem ditos?",
        "Como {tema} se relaciona com o que você já sabe de {contexto}?",
    ],
    "avaliar": [
        "Com que critérios você julgaria se uma aplicação de {tema} foi boa ou ruim?",
        "Qual é a objeção mais forte contra {tema} — e ela se sustenta?",
        "Que evidências fariam você mudar de opinião sobre {tema}?",
        "Entre duas abordagens de {tema}, qual você defenderia em {contexto} e por quê?",
        "O que {tema} promete, o que entrega de fato e onde está a diferença?",
    ],
    "criar": [
        "Que projeto novo você criaria combinando {tema} com {contexto}?",
        "Como seria uma versão de {tema} desenhada do zero, sem as limitações atuais?",
        "Que pergunta sobre {tema} ninguém fez ainda — e como você a investigaria?",
        "Se fosse ensinar {tema} em 15 minutos, que experiência você inventaria?",
        "Que regra de {tema} você quebraria de propósito para ver o que acontece?",
    ],
}

SEGUIMENTO = [
    "Por quê? (repita três vezes, aprofundando)",
    "Que exemplo concreto prova isso?",
    "O que aconteceria se o contrário fosse verdade?",
    "Como você saberia se estivesse errado?",
    "Qual é a parte disso que você ainda não entende?",
]

VERBOS = {
    "lembrar": ["liste", "defina", "cite", "nomeie", "recite", "identifique",
                "qual", "quais", "quando", "quem", "onde"],
    "entender": ["explique", "resuma", "descreva", "compare", "ilustre",
                 "por que", "como funciona"],
    "aplicar": ["aplique", "use", "resolva", "demonstre", "calcule",
                "como você usaria", "passo a passo"],
    "analisar": ["analise", "diferencie", "relacione", "causas", "partes",
                 "pressupostos", "quebre"],
    "avaliar": ["avalie", "julgue", "defenda", "critérios", "evidências",
                "melhor", "vale a pena", "objeção"],
    "criar": ["crie", "invente", "projete", "desenhe", "imagine",
              "que projeto", "do zero"],
}

DATA_REFERENCIA = "2026-12-16"
TEMA_DEMO = "fotossíntese"
CONTEXTO_DEMO = "horta da escola"


def _sem_acento(texto):
    return "".join(c for c in unicodedata.normalize("NFD", texto.lower())
                   if unicodedata.category(c) != "Mn")


def gerar(tema, nivel="todos", quantidade=12, contexto="o seu dia a dia"):
    """Gera perguntas determinísticas sobre o tema.

    nivel: um dos NIVEIS ou "todos" (distribui em rodízio pela escada).
    """
    tema = (tema or "").strip()
    if not tema:
        raise ValueError("informe um tema")
    contexto = (contexto or "o seu dia a dia").strip()
    quantidade = max(1, min(int(quantidade), 60))
    if nivel != "todos" and nivel not in NIVEIS:
        raise ValueError(f"nível desconhecido: {nivel} (use {', '.join(NIVEIS)} ou todos)")
    perguntas = []
    contadores = {n: 0 for n in NIVEIS}
    for i in range(quantidade):
        n = NIVEIS[i % len(NIVEIS)] if nivel == "todos" else nivel
        modelos = MODELOS[n]
        modelo = modelos[contadores[n] % len(modelos)]
        contadores[n] += 1
        perguntas.append({
            "numero": i + 1,
            "nivel": n,
            "rotulo": ROTULOS[n],
            "pergunta": modelo.format(tema=tema, contexto=contexto),
            "seguimento": SEGUIMENTO[i % len(SEGUIMENTO)],
        })
    por_nivel = {n: contadores[n] for n in NIVEIS if contadores[n]}
    return {
        "tema": tema,
        "contexto": contexto,
        "nivel_pedido": nivel,
        "total": len(perguntas),
        "por_nivel": por_nivel,
        "perguntas": perguntas,
    }


def avaliar_pergunta(texto):
    """Classifica uma pergunta: nível provável, abertura e qualidade."""
    bruto = (texto or "").strip()
    if not bruto:
        raise ValueError("informe o texto da pergunta")
    plano = _sem_acento(bruto)
    pontos = {n: 0 for n in NIVEIS}
    for nivel, verbos in VERBOS.items():
        for verbo in verbos:
            if _sem_acento(verbo) in plano:
                pontos[nivel] += 1
    nivel = max(NIVEIS, key=lambda n: (pontos[n], NIVEIS.index(n)))
    if pontos[nivel] == 0:
        nivel = "entender"
    aberta = not re.match(
        r"^(e verdade|e possivel|foi|era|tem|pode|deve|existe|ha|voce sabe se)\b", plano)
    palavras = len(bruto.split())
    qualidade = 0
    motivos = []
    if bruto.endswith("?"):
        qualidade += 20
        motivos.append("termina com ponto de interrogação")
    if aberta:
        qualidade += 30
        motivos.append("pergunta aberta (não se responde com sim/não)")
    else:
        motivos.append("pergunta fechada (sim/não) — tente começar com como/por quê")
    if 6 <= palavras <= 30:
        qualidade += 25
        motivos.append("tamanho ideal: específica sem ser longa demais")
    elif palavras < 6:
        motivos.append("curta demais: falta contexto para destravar")
    else:
        motivos.append("longa demais: quebre em duas perguntas")
    if NIVEIS.index(nivel) >= 3:
        qualidade += 25
        motivos.append(f"nível alto de Bloom ({ROTULOS[nivel]})")
    elif NIVEIS.index(nivel) >= 1:
        qualidade += 12
        motivos.append(f"nível intermediário de Bloom ({ROTULOS[nivel]})")
    else:
        motivos.append("nível de memória — suba a escada com um 'por quê?'")
    return {
        "pergunta": bruto,
        "nivel_provavel": nivel,
        "rotulo": ROTULOS[nivel],
        "aberta": aberta,
        "palavras": palavras,
        "qualidade": min(qualidade, 100),
        "motivos": motivos,
    }


def plano_estudo(tema, dias=6, contexto="o seu dia a dia"):
    """Um dia por nível de Bloom, com 3 perguntas e uma missão por dia."""
    dias = max(1, min(int(dias), 12))
    missoes = {
        "lembrar": "monte um mapa de termos sem consultar nada; confira depois",
        "entender": "ensine o tema em voz alta para alguém (ou para a parede)",
        "aplicar": "resolva um caso real pequeno usando o tema",
        "analisar": "desenhe as partes e as setas de causa e efeito",
        "avaliar": "escreva a objeção mais forte e responda a ela",
        "criar": "produza algo novo: projeto, texto, protótipo ou aula",
    }
    plano = []
    for dia in range(1, dias + 1):
        nivel = NIVEIS[(dia - 1) % len(NIVEIS)]
        geradas = gerar(tema, nivel=nivel, quantidade=3, contexto=contexto)
        plano.append({
            "dia": dia,
            "nivel": nivel,
            "rotulo": ROTULOS[nivel],
            "foco": DESCRICOES[nivel],
            "perguntas": [p["pergunta"] for p in geradas["perguntas"]],
            "missao": missoes[nivel],
        })
    return {"tema": (tema or "").strip(), "dias": dias, "plano": plano}


def demo():
    resultado = gerar(TEMA_DEMO, nivel="todos", quantidade=12,
                      contexto=CONTEXTO_DEMO)
    resultado["referencia"] = DATA_REFERENCIA
    resultado["niveis"] = [
        {"nivel": n, "rotulo": ROTULOS[n], "descricao": DESCRICOES[n]}
        for n in NIVEIS
    ]
    return resultado


def demo_texto():
    d = demo()
    linhas = [
        f"ARA 134 Perguntas Poderosas — demonstração offline (referência {DATA_REFERENCIA})",
        f"Tema: {d['tema']} · contexto: {d['contexto']} · {d['total']} perguntas",
        "",
    ]
    for p in d["perguntas"]:
        linhas.append(f"{p['numero']:>2}. [{p['rotulo']}] {p['pergunta']}")
    linhas += ["", "Distribuição por nível: " + ", ".join(
        f"{ROTULOS[n]} {d['por_nivel'][n]}" for n in NIVEIS)]
    return "\n".join(linhas)


def grafico_svg():
    """Gráfico determinístico: perguntas da demo por nível de Bloom."""
    d = demo()
    cores = ["#8b7cf6", "#a78bfa", "#c084fc", "#e879f9", "#f472b6", "#fbbf24"]
    maior = max(d["por_nivel"].values())
    partes = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="860" height="460" '
        'viewBox="0 0 860 460" role="img" aria-label="Perguntas por nível de Bloom">',
        '<rect width="860" height="460" fill="#17121f"/>',
        '<text x="48" y="56" font-family="sans-serif" font-size="27" '
        'font-weight="bold" fill="#f3efff">Perguntas Poderosas — a escada de Bloom</text>',
        f'<text x="48" y="86" font-family="sans-serif" font-size="16" fill="#b3a8cc">'
        f'ARA 134 · demo: {d["total"]} perguntas sobre {d["tema"]}</text>',
    ]
    for i, nivel in enumerate(NIVEIS):
        valor = d["por_nivel"].get(nivel, 0)
        y = 122 + i * 50
        w = round(valor / maior * 430) if maior else 0
        partes += [
            f'<text x="48" y="{y + 22}" font-family="sans-serif" font-size="16" '
            f'fill="#e9e2ff">{ROTULOS[nivel]}</text>',
            f'<rect x="180" y="{y}" width="430" height="28" rx="14" fill="#2a2138"/>',
            f'<rect x="180" y="{y}" width="{w}" height="28" rx="14" fill="{cores[i]}"/>',
            f'<text x="{196 + w}" y="{y + 21}" font-family="sans-serif" font-size="17" '
            f'font-weight="bold" fill="#f3efff">{valor}</text>',
            f'<text x="660" y="{y + 21}" font-family="sans-serif" font-size="13" '
            f'fill="#8f83ad">{DESCRICOES[nivel]}</text>',
        ]
    partes += [
        '<text x="48" y="438" font-family="sans-serif" font-size="13" fill="#8f83ad">'
        'Gerado localmente pelo comando grafico · nenhum dado sai da máquina</text>',
        "</svg>", "",
    ]
    return "\n".join(partes)
