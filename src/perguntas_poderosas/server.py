"""Servidor local: só 127.0.0.1:1340, só biblioteca padrão."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from . import core
from .web import PAGINA

PORTA = 1340


class Manipulador(BaseHTTPRequestHandler):
    def _json(self, status, corpo):
        dados = json.dumps(corpo, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("content-type", "application/json; charset=utf-8")
        self.send_header("content-length", str(len(dados)))
        self.end_headers()
        self.wfile.write(dados)

    def do_GET(self):
        if self.path == "/":
            dados = PAGINA.encode("utf-8")
            self.send_response(200)
            self.send_header("content-type", "text/html; charset=utf-8")
            self.send_header("content-length", str(len(dados)))
            self.end_headers()
            self.wfile.write(dados)
        elif self.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara134", "porta": PORTA})
        elif self.path == "/api/demo":
            self._json(200, core.demo())
        else:
            self._json(404, {"erro": "rota não encontrada"})

    def do_POST(self):
        try:
            tamanho = int(self.headers.get("content-length") or 0)
            if tamanho > 1_000_000:
                raise ValueError("corpo grande demais (limite 1 MB)")
            corpo = json.loads(self.rfile.read(tamanho) or b"{}")
            if self.path == "/api/perguntas":
                self._json(200, core.gerar(
                    corpo.get("tema", ""),
                    nivel=corpo.get("nivel", "todos"),
                    quantidade=corpo.get("quantidade", 12),
                    contexto=corpo.get("contexto", "o seu dia a dia")))
            elif self.path == "/api/avaliar":
                self._json(200, core.avaliar_pergunta(corpo.get("pergunta", "")))
            elif self.path == "/api/plano":
                self._json(200, core.plano_estudo(
                    corpo.get("tema", ""), dias=corpo.get("dias", 6),
                    contexto=corpo.get("contexto", "o seu dia a dia")))
            else:
                self._json(404, {"erro": "rota não encontrada"})
        except (ValueError, TypeError, json.JSONDecodeError) as erro:
            self._json(400, {"erro": str(erro)})

    def log_message(self, *args):  # silêncio no terminal
        pass


def criar_servidor(porta=PORTA):
    return ThreadingHTTPServer(("127.0.0.1", porta), Manipulador)


def servir(porta=PORTA):
    servidor = criar_servidor(porta)
    print(f"ARA 134 Perguntas Poderosas em http://127.0.0.1:{porta}")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        pass
