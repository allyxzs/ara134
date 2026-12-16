"""CLI do ARA 134 — Perguntas Poderosas."""
import argparse
import json
import sys

from . import core
from .server import PORTA, servir

VERSAO = "1.0.0"


def _imprimir_perguntas(d):
    print(f"Tema: {d['tema']} · contexto: {d['contexto']} · {d['total']} perguntas")
    for p in d["perguntas"]:
        print(f"{p['numero']:>2}. [{p['rotulo']}] {p['pergunta']}")
        print(f"    ↳ {p['seguimento']}")


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="ara134",
        description="ARA 134 Perguntas Poderosas — perguntas que destravam "
                    "o aprendizado, por nível de Bloom, sem sair da máquina.")
    parser.add_argument("--version", action="version",
                        version=f"ara134 {VERSAO}")
    sub = parser.add_subparsers(dest="comando")
    sub.add_parser("demo", help="demonstração offline determinística")
    p_gerar = sub.add_parser("gerar", help="gera perguntas de um arquivo JSON")
    p_gerar.add_argument("arquivo", help="{tema, contexto, nivel, quantidade}")
    p_tema = sub.add_parser("tema", help="gera perguntas para um tema")
    p_tema.add_argument("tema")
    p_tema.add_argument("--nivel", default="todos")
    p_tema.add_argument("--quantidade", type=int, default=12)
    p_tema.add_argument("--contexto", default="o seu dia a dia")
    p_av = sub.add_parser("avaliar", help="avalia uma pergunta sua")
    p_av.add_argument("pergunta")
    p_plano = sub.add_parser("plano", help="plano de estudo de 6 dias")
    p_plano.add_argument("tema")
    p_plano.add_argument("--dias", type=int, default=6)
    p_graf = sub.add_parser("grafico", help="gera o grafico.svg")
    p_graf.add_argument("arquivo", nargs="?")
    p_serve = sub.add_parser("serve", help=f"interface web em 127.0.0.1:{PORTA}")
    p_serve.add_argument("--porta", type=int, default=PORTA)
    args = parser.parse_args(argv)
    try:
        if args.comando in (None, "demo"):
            if args.comando is None:
                parser.print_help()
                return 0
            print(core.demo_texto())
        elif args.comando == "gerar":
            with open(args.arquivo, encoding="utf-8") as f:
                dados = json.load(f)
            _imprimir_perguntas(core.gerar(
                dados.get("tema", ""), nivel=dados.get("nivel", "todos"),
                quantidade=dados.get("quantidade", 12),
                contexto=dados.get("contexto", "o seu dia a dia")))
        elif args.comando == "tema":
            _imprimir_perguntas(core.gerar(
                args.tema, nivel=args.nivel, quantidade=args.quantidade,
                contexto=args.contexto))
        elif args.comando == "avaliar":
            a = core.avaliar_pergunta(args.pergunta)
            print(f"Nível provável: {a['rotulo']} · "
                  f"{'aberta' if a['aberta'] else 'fechada'} · "
                  f"qualidade {a['qualidade']}/100")
            for motivo in a["motivos"]:
                print(f"  - {motivo}")
        elif args.comando == "plano":
            plano = core.plano_estudo(args.tema, dias=args.dias)
            for dia in plano["plano"]:
                print(f"Dia {dia['dia']} — {dia['rotulo']} ({dia['foco']})")
                for pergunta in dia["perguntas"]:
                    print(f"  ? {pergunta}")
                print(f"  missão: {dia['missao']}")
        elif args.comando == "grafico":
            svg = core.grafico_svg()
            if args.arquivo:
                with open(args.arquivo, "w", encoding="utf-8") as f:
                    f.write(svg)
            else:
                sys.stdout.write(svg)
        elif args.comando == "serve":
            servir(args.porta)
        return 0
    except (ValueError, OSError, json.JSONDecodeError) as erro:
        print(f"erro: {erro}", file=sys.stderr)
        return 1
