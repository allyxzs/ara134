<p align="center"><img src="assets/demo.gif" alt="ARA 134 Perguntas Poderosas em ação: cartão-pergunta subindo a escada de Bloom" width="820"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo do ARA 134" width="96"></p>

<h1 align="center">ARA 134 — Perguntas Poderosas</h1>

<p align="center"><b>Formular perguntas que destravam o aprendizado, degrau a degrau.</b></p>

<p align="center">Família ARA 1xx · Fundamentos &amp; Aprendizado · Python (só biblioteca padrão) · 127.0.0.1:1340</p>

## O que faz

Dê um tema (e, se quiser, um contexto) e receba perguntas geradas para cada
nível da **taxonomia de Bloom revisada** — Lembrar, Entender, Aplicar,
Analisar, Avaliar e Criar — cada uma com um **seguimento socrático**
("Por quê?", "Que exemplo concreto prova isso?"). A geração é determinística:
o mesmo tema gera sempre as mesmas perguntas, sem rede e sem nuvem.

Além de gerar, o agente:

- **Avalia uma pergunta sua**: nível provável de Bloom, se é aberta ou
  fechada (sim/não), tamanho e uma nota de qualidade de 0 a 100 com os
  motivos;
- **Monta um plano de estudo de 6 dias**: um dia por nível, 3 perguntas e
  uma missão prática por dia (ensinar em voz alta, desenhar causas, defender
  contra a objeção mais forte…).

## Demonstração (saída real, conferida)

```text
$ ./bin/ara134 demo
ARA 134 Perguntas Poderosas — demonstração offline (referência 2026-12-16)
Tema: fotossíntese · contexto: horta da escola · 12 perguntas

 1. [Lembrar] Quais são os termos-chave de fotossíntese e o que cada um significa?
 2. [Entender] Como você explicaria fotossíntese para alguém de 12 anos, sem usar jargão?
 3. [Aplicar] Como você usaria fotossíntese para resolver um problema real de horta da escola?
 4. [Analisar] Quais são as partes de fotossíntese e como elas se influenciam mutuamente?
 5. [Avaliar] Com que critérios você julgaria se uma aplicação de fotossíntese foi boa ou ruim?
 6. [Criar] Que projeto novo você criaria combinando fotossíntese com horta da escola?
 7. [Lembrar] Que fatos essenciais sobre fotossíntese você listaria de memória?
 8. [Entender] Qual é a ideia central de fotossíntese em uma única frase?
 9. [Aplicar] Que passo a passo você seguiria para aplicar fotossíntese amanhã, com o que já tem?
10. [Analisar] Que causas profundas explicam o comportamento de fotossíntese, além dos sintomas?
11. [Avaliar] Qual é a objeção mais forte contra fotossíntese — e ela se sustenta?
12. [Criar] Como seria uma versão de fotossíntese desenhada do zero, sem as limitações atuais?

Distribuição por nível: Lembrar 2, Entender 2, Aplicar 2, Analisar 2, Avaliar 2, Criar 2
```

<p align="center"><img src="assets/print.png" alt="Interface do ARA 134: roxo escuro, vidro e cartão-pergunta grande" width="820"></p>

<p align="center"><img src="assets/grafico.svg" alt="Gráfico da escada de Bloom gerado pelo próprio código" width="820"></p>

## Como rodar

Requer Python 3.10+. Zero dependências.

```sh
./bin/ara134 demo                                  # demonstração offline
./bin/ara134 gerar exemplo/tema-exemplo.json       # perguntas de um JSON {tema, contexto, nivel, quantidade}
./bin/ara134 tema "juros compostos" --nivel aplicar --quantidade 5 --contexto "orçamento da família"
./bin/ara134 avaliar "Quais são as causas profundas da inflação?"
./bin/ara134 plano "frações"                       # plano de 6 dias
./bin/ara134 grafico assets/grafico.svg            # gráfico determinístico
./bin/ara134 serve                                 # http://127.0.0.1:1340
make check                                         # testes + diff do gráfico + demo + exemplo
```

Na interface web (roxo escuro, vidro fosco, neon roxo claro), o herói é o
**cartão-pergunta grande**: uma pergunta por vez, a escada de Bloom em
pílulas clicáveis para filtrar por nível, navegação anterior/próxima e a
lista completa logo abaixo.

## API local

| Rota | Descrição |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara134","porta":1340}` |
| `GET /api/demo` | perguntas da demonstração + níveis |
| `POST /api/perguntas` | corpo `{"tema":"…","contexto":"…","nivel":"todos","quantidade":12}` |
| `POST /api/avaliar` | corpo `{"pergunta":"…"}` → nível, abertura, qualidade e motivos |
| `POST /api/plano` | corpo `{"tema":"…","dias":6}` → plano dia a dia |

## Testes

```sh
python3 -m unittest discover -s tests -v   # ou: make test
```

Cobrem distribuição pela escada, nível único, contexto, determinismo,
limites, avaliação (aberta/fechada/criar), plano, demo/gráfico e o servidor
(health, página, demo, POSTs e erros).

## Privacidade

Local e privado por desenho: o servidor escuta só em `127.0.0.1:1340`, sem
CDN, telemetria ou chamadas externas. Temas de estudo e perguntas ficam na
sua máquina.

## Estrutura

```text
src/perguntas_poderosas/core.py    modelos por nível, gerador, avaliador, plano, demo, gráfico
src/perguntas_poderosas/web.py     interface cartão-pergunta (roxo/vidro/neon)
src/perguntas_poderosas/server.py  HTTP local 127.0.0.1:1340
src/perguntas_poderosas/cli.py     CLI
exemplo/                           tema-exemplo.json (revolução francesa)
tools/                             make_assets.py (logo, print e demo.gif com PIL)
```

## Licença

MIT © 2026 allyxzs — veja [LICENSE](LICENSE).
