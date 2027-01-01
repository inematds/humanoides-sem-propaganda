import io
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from kit.__main__ import (PERGUNTAS, SITUACOES, STATUS, achar_caso, carregar, carregar_casos,
                          caso_html, main, veredito, veredito_caso)


class TestDados(unittest.TestCase):
    def test_todo_robo_tem_fonte_data_e_situacao(self):
        d = carregar()
        self.assertGreaterEqual(len(d["robos"]), 10)
        for r in d["robos"]:
            self.assertIn(r["situacao"], SITUACOES, r["nome"])
            self.assertTrue(r["fonte"].startswith("https://"), r["nome"])
            self.assertTrue(r["data"], r["nome"])
            self.assertTrue(r["preco"], r["nome"])

    def test_as_tres_situacoes_tem_robo(self):
        d = carregar()
        for s in SITUACOES:
            self.assertTrue(any(r["situacao"] == s for r in d["robos"]), s)

    def test_g1_basico_nao_programa(self):
        g1 = next(r for r in carregar()["robos"] if r["nome"] == "Unitree G1")
        self.assertIn("EDU", g1["o_que"])


class TestVeredito(unittest.TestCase):
    def test_tudo_sim(self):
        self.assertEqual(veredito([True] * 5)[0], "INFORMAÇÕES COMPLETAS")

    def test_ressalvas(self):
        self.assertEqual(veredito([True, True, True, False, False])[0], "INFORMAÇÕES PARCIAIS")

    def test_promessa_vira_propaganda(self):
        # tem fonte, mas ainda não aconteceu
        self.assertEqual(veredito([True, False, True, True, True])[0], "EVIDÊNCIA INSUFICIENTE OU PROMESSA")

    def test_explicacao_bate_com_as_respostas(self):
        rotulo, expl = veredito([True, True, False, False, False])
        self.assertEqual(rotulo, "EVIDÊNCIA INSUFICIENTE OU PROMESSA")
        self.assertNotIn("quem afirmou", expl)
        self.assertIn("3, 4, 5", expl)
        self.assertIn("pergunta 4, 5", veredito([True, True, True, False, False])[1])

    def test_tudo_nao(self):
        self.assertEqual(veredito([False] * 5)[0], "EVIDÊNCIA INSUFICIENTE OU PROMESSA")

    def test_quantidade_errada(self):
        with self.assertRaises(ValueError):
            veredito([True] * 3)


class TestCLI(unittest.TestCase):
    def rodar(self, argv):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = main(argv)
        return code, buf.getvalue()

    def test_robos_venda(self):
        code, out = self.rodar(["robos", "--situacao", "venda"])
        self.assertEqual(code, 0)
        self.assertIn("Unitree G1", out)
        self.assertNotIn("Tesla", out)

    def test_noticia_respostas_aceita_jeitos_diferentes(self):
        code, out = self.rodar(["noticia", "--respostas", "Sim,s,S,sim,s"])
        self.assertEqual(code, 0)
        self.assertIn("INFORMAÇÕES COMPLETAS", out)

    def test_noticia_resposta_invalida(self):
        code, _ = self.rodar(["noticia", "--respostas", "talvez,s,s,s,s"])
        self.assertEqual(code, 2)

    def test_perguntas_sao_cinco(self):
        self.assertEqual(len(PERGUNTAS), 5)


class TestCasos(unittest.TestCase):
    def test_toda_alegacao_tem_status_e_fonte(self):
        for c in carregar_casos():
            self.assertEqual(len(c["respostas"]), len(PERGUNTAS), c["id"])
            self.assertEqual(len(c["porques"]), len(PERGUNTAS), c["id"])
            for a in c["alegacoes"]:
                self.assertIn(a["status"], STATUS, a["video"])
                f = c["fontes"][a["fonte"]]
                if a["status"] != "simulacao":
                    self.assertTrue(f["url"].startswith("https://"))
                self.assertTrue(f["data"])

    def test_robos_montando_robos_real_mas_sem_prova_completa(self):
        c = achar_caso("robos-montando-robos")
        self.assertEqual(c["alegacoes"][0]["status"], "confirmado")
        self.assertEqual(veredito([r == "s" for r in c["respostas"]])[0], "EVIDÊNCIA INSUFICIENTE OU PROMESSA")

    def test_robos_na_obra_e_simulacao_nas_sete_cenas(self):
        c = achar_caso("robos-na-obra")
        self.assertEqual([a["status"] for a in c["alegacoes"]].count("simulacao"), 7)
        self.assertEqual(veredito_caso(c)[0], "SIMULAÇÃO")
        self.assertNotIn('href=""', caso_html(c))
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(main(["caso", "robos-na-obra"]), 0)
        self.assertIn("SIMULAÇÃO", out.getvalue())

    def test_europa_dinheiro_e_fato_e_robo_e_plano(self):
        c = achar_caso("europa-na-corrida")
        st = [a["status"] for a in c["alegacoes"]]
        self.assertEqual((st.count("confirmado"), st.count("previsao"), st.count("exagero")), (4, 3, 1))
        self.assertIn("O post diz", caso_html(c))
        self.assertNotIn("O vídeo diz", caso_html(c))
        self.assertIn("O vídeo diz", caso_html(achar_caso("robos-montando-robos")))

    def test_optimus_geracoes(self):
        c = achar_caso("optimus-geracoes")
        st = [a["status"] for a in c["alegacoes"]]
        self.assertEqual((st.count("confirmado"), st.count("errado")), (4, 1))
        self.assertEqual(veredito_caso(c)[0], "EVIDÊNCIA INSUFICIENTE OU PROMESSA")
        self.assertIn("4 a 1", caso_html(c))

    def test_linha_de_comando_lista_e_mostra(self):
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(main(["caso"]), 0)
            self.assertEqual(main(["caso", "robos-montando-robos"]), 0)
        self.assertIn("EXAGERO", out.getvalue())

    def test_caso_inexistente_sai_com_erro(self):
        with redirect_stderr(io.StringIO()) as err:
            self.assertEqual(main(["caso", "nao-existe"]), 2)
        self.assertIn("não existe", err.getvalue())

    def test_html_grava_e_escapa_marcas(self):
        c = dict(achar_caso("robos-montando-robos"), titulo="<b>x</b>")
        self.assertIn("&lt;b&gt;x&lt;/b&gt;", caso_html(c))
        with tempfile.TemporaryDirectory() as d, redirect_stdout(io.StringIO()):
            alvo = Path(d) / "caso.html"
            self.assertEqual(main(["caso", "robos-montando-robos", "--html", str(alvo)]), 0)
            self.assertIn("Sem mãos humanas", alvo.read_text(encoding="utf-8"))
            self.assertEqual(main(["caso"]), 0)


if __name__ == "__main__":
    unittest.main()
