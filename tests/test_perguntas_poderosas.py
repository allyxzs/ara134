import json
import os
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from perguntas_poderosas import core  # noqa: E402
from perguntas_poderosas.server import criar_servidor  # noqa: E402


class TestGerar(unittest.TestCase):
    def test_todos_distribui_pela_escada(self):
        d = core.gerar("gravidade", quantidade=12)
        self.assertEqual(d["total"], 12)
        self.assertEqual(d["por_nivel"], {n: 2 for n in core.NIVEIS})
        self.assertEqual([p["nivel"] for p in d["perguntas"][:6]], core.NIVEIS)

    def test_nivel_unico(self):
        d = core.gerar("gravidade", nivel="criar", quantidade=4)
        self.assertTrue(all(p["nivel"] == "criar" for p in d["perguntas"]))
        self.assertIn("gravidade", d["perguntas"][0]["pergunta"])

    def test_contexto_entra_na_pergunta(self):
        d = core.gerar("juros compostos", nivel="aplicar", quantidade=5,
                       contexto="orçamento da família")
        self.assertTrue(any("orçamento da família" in p["pergunta"]
                            for p in d["perguntas"]))

    def test_deterministico(self):
        self.assertEqual(core.gerar("xadrez"), core.gerar("xadrez"))

    def test_tema_vazio_e_nivel_invalido(self):
        with self.assertRaises(ValueError):
            core.gerar("  ")
        with self.assertRaises(ValueError):
            core.gerar("tema", nivel="voar")

    def test_quantidade_limitada(self):
        self.assertEqual(core.gerar("tema", quantidade=999)["total"], 60)
        self.assertEqual(core.gerar("tema", quantidade=0)["total"], 1)

    def test_toda_pergunta_termina_com_interrogacao(self):
        for p in core.gerar("clima", quantidade=30)["perguntas"]:
            self.assertTrue(p["pergunta"].endswith("?"))


class TestAvaliar(unittest.TestCase):
    def test_pergunta_alta_aberta(self):
        a = core.avaliar_pergunta(
            "Quais são as causas profundas da inflação e que evidências "
            "mudariam sua opinião?")
        self.assertTrue(a["aberta"])
        self.assertGreaterEqual(a["qualidade"], 80)
        self.assertIn(a["nivel_provavel"], ("analisar", "avaliar"))

    def test_pergunta_fechada(self):
        a = core.avaliar_pergunta("É verdade que a Terra é redonda?")
        self.assertFalse(a["aberta"])
        self.assertLess(a["qualidade"], 80)

    def test_criar_detectado(self):
        a = core.avaliar_pergunta("Que projeto você criaria do zero com isso?")
        self.assertEqual(a["nivel_provavel"], "criar")

    def test_vazia(self):
        with self.assertRaises(ValueError):
            core.avaliar_pergunta("")


class TestPlanoDemoGrafico(unittest.TestCase):
    def test_plano_seis_dias_um_por_nivel(self):
        p = core.plano_estudo("frações")
        self.assertEqual([d["nivel"] for d in p["plano"]], core.NIVEIS)
        self.assertTrue(all(len(d["perguntas"]) == 3 for d in p["plano"]))
        self.assertTrue(all(d["missao"] for d in p["plano"]))

    def test_demo_deterministica(self):
        self.assertEqual(core.demo(), core.demo())
        self.assertIn("fotossíntese", core.demo_texto())

    def test_grafico_deterministico(self):
        svg = core.grafico_svg()
        self.assertEqual(svg, core.grafico_svg())
        self.assertTrue(svg.startswith("<svg "))
        self.assertIn("escada de Bloom", svg)


class TestServidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.servidor = criar_servidor(0)
        cls.porta = cls.servidor.server_address[1]
        cls.fio = threading.Thread(target=cls.servidor.serve_forever,
                                   daemon=True)
        cls.fio.start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()

    def _get(self, caminho):
        with urllib.request.urlopen(
                f"http://127.0.0.1:{self.porta}{caminho}") as r:
            return r.status, r.read().decode("utf-8")

    def _post(self, caminho, corpo):
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.porta}{caminho}",
            data=json.dumps(corpo).encode("utf-8"),
            headers={"content-type": "application/json"}, method="POST")
        try:
            with urllib.request.urlopen(req) as r:
                return r.status, json.loads(r.read())
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read())

    def test_health(self):
        status, corpo = self._get("/api/health")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(corpo),
                         {"ok": True, "agente": "ara134", "porta": 1340})

    def test_pagina_cartao_pergunta(self):
        status, html = self._get("/")
        self.assertEqual(status, 200)
        self.assertIn("Perguntas Poderosas", html)
        self.assertIn("cartao", html)

    def test_demo_api(self):
        status, corpo = self._get("/api/demo")
        self.assertEqual(json.loads(corpo)["total"], 12)

    def test_post_perguntas(self):
        status, d = self._post("/api/perguntas",
                               {"tema": "vulcões", "quantidade": 6})
        self.assertEqual(status, 200)
        self.assertEqual(d["total"], 6)

    def test_post_sem_tema_400(self):
        status, d = self._post("/api/perguntas", {"tema": ""})
        self.assertEqual(status, 400)
        self.assertIn("erro", d)

    def test_rota_404(self):
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            self._get("/nada")
        self.assertEqual(ctx.exception.code, 404)


if __name__ == "__main__":
    unittest.main()
