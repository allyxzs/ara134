#!/usr/bin/env python3
"""Gera assets/logo.svg, assets/print.png e assets/demo.gif com PIL.

Cena: roxo escuro, vidro fosco, neon roxo claro — cartão-pergunta
grande no centro, escada de Bloom em pílulas acima. Dados da demo.
"""
import os
import sys
import textwrap

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from PIL import Image, ImageDraw, ImageFont  # noqa: E402
from perguntas_poderosas import core  # noqa: E402

RAIZ = os.path.join(os.path.dirname(__file__), "..")
L, A = 1100, 640
FUNDO = (21, 15, 32)
VIDRO = (42, 33, 56)
BORDA = (96, 82, 130)
TEXTO = (241, 235, 255)
MUTED = (179, 168, 204)
NEON = (167, 139, 250)
CLARO = (196, 181, 253)


def fonte(tamanho, negrito=False):
    nome = "DejaVuSans-Bold.ttf" if negrito else "DejaVuSans.ttf"
    for pasta in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/"):
        caminho = pasta + nome
        if os.path.exists(caminho):
            return ImageFont.truetype(caminho, tamanho)
    return ImageFont.load_default()


def cena(d, indice=3):
    img = Image.new("RGB", (L, A), FUNDO)
    dr = ImageDraw.Draw(img, "RGBA")
    dr.ellipse([300, -320, 860, 160], fill=(76, 42, 133, 130))
    dr.text((48, 34), "134", font=fonte(40, True), fill=CLARO)
    dr.text((148, 38), "Perguntas Poderosas", font=fonte(36, True), fill=TEXTO)
    dr.text((48, 90), "perguntas que destravam o aprendizado — escada de Bloom",
            font=fonte(19), fill=MUTED)
    # Escada de pílulas
    x = 48
    atual = d["perguntas"][indice]
    for nivel in core.NIVEIS:
        rotulo = core.ROTULOS[nivel]
        w = 34 + len(rotulo) * 11
        ativo = nivel == atual["nivel"]
        dr.rounded_rectangle([x, 132, x + w, 176], 22,
                             fill=NEON if ativo else (255, 255, 255, 14),
                             outline=None if ativo else BORDA, width=2)
        dr.text((x + 17, 143), rotulo, font=fonte(17, ativo),
                fill=(28, 15, 61) if ativo else (207, 196, 238))
        x += w + 12
    # Cartão-pergunta grande
    dr.rounded_rectangle([48, 204, 1052, 500], 26, fill=VIDRO,
                         outline=BORDA, width=2)
    dr.text((900, 196), "?", font=fonte(190, True), fill=(167, 139, 250, 36))
    tag = atual["rotulo"].upper() + f" · PERGUNTA {atual['numero']}"
    dr.rounded_rectangle([88, 238, 88 + 30 + len(tag) * 11, 280], 21,
                         fill=(167, 139, 250, 40), outline=NEON, width=1)
    dr.text((104, 248), tag, font=fonte(16, True), fill=(214, 201, 255))
    y = 306
    for linha in textwrap.wrap(atual["pergunta"], 46)[:3]:
        dr.text((88, y), linha, font=fonte(34, True), fill=TEXTO)
        y += 46
    dr.text((88, 452), "Seguimento socrático: " + atual["seguimento"],
            font=fonte(18), fill=MUTED)
    # Navegação + números
    dr.rounded_rectangle([88, 528, 248, 576], 24, outline=BORDA, width=2)
    dr.text((112, 541), "← Anterior", font=fonte(17), fill=TEXTO)
    dr.text((492, 541), f"{indice + 1} / {d['total']}",
            font=fonte(18, True), fill=MUTED)
    dr.rounded_rectangle([596, 528, 736, 576], 24, outline=BORDA, width=2)
    dr.text((620, 541), "Próxima →", font=fonte(17), fill=TEXTO)
    dr.text((800, 536), "127.0.0.1:1340", font=fonte(18, True), fill=CLARO)
    dr.text((48, 602), "ARA 134 · geração local e determinística · tema: "
            + d["tema"], font=fonte(14), fill=MUTED)
    return img


LOGO = """<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256" role="img" aria-label="ARA 134 Perguntas Poderosas">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#c4b5fd"/><stop offset="1" stop-color="#7c5cf0"/></linearGradient></defs>
<rect width="256" height="256" rx="56" fill="#150f20"/>
<g fill="#2a2138" stroke="#605282" stroke-width="3">
<rect x="34" y="176" width="44" height="44" rx="12"/><rect x="86" y="140" width="44" height="80" rx="12"/>
<rect x="138" y="104" width="44" height="116" rx="12"/></g>
<rect x="190" y="64" width="44" height="156" rx="12" fill="#3b2a63" stroke="#a78bfa" stroke-width="3"/>
<text x="128" y="86" font-family="sans-serif" font-size="72" font-weight="bold" fill="url(#g)" text-anchor="middle">?</text>
</svg>
"""


def main():
    d = core.demo()
    os.makedirs(os.path.join(RAIZ, "assets"), exist_ok=True)
    cena(d, 3).save(os.path.join(RAIZ, "assets", "print.png"))
    quadros = [cena(d, i) for i in range(6)] + [cena(d, 5)] * 4
    quadros[0].save(os.path.join(RAIZ, "assets", "demo.gif"),
                    save_all=True, append_images=quadros[1:],
                    duration=650, loop=0)
    with open(os.path.join(RAIZ, "assets", "logo.svg"), "w") as f:
        f.write(LOGO)
    print("assets gerados: logo.svg print.png demo.gif")


if __name__ == "__main__":
    main()
