import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "kit"))
import gestor  # noqa: E402

EX = RAIZ / "kit" / "exemplo"


def rodar(*args):
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        return gestor.main([str(a) for a in args])


class TestGestor(unittest.TestCase):
    def test_boa_passa_e_errada_reprova(self):
        c = EX / "criterios-orcamento.json"
        self.assertEqual(rodar("conferir", c, EX / "resposta-boa.txt"), 0)
        self.assertEqual(rodar("conferir", c, EX / "resposta-convincente-errada.txt"), 1)

    def test_aponta_a_soma(self):
        falhas = gestor.conferir({"conferir_soma": True}, "- a: R$ 10,00\n- b: R$ 5,00\nTotal: R$ 20,00")
        self.assertIn("soma errada", falhas[0])

    def test_soma_com_ponto_final(self):
        self.assertEqual(gestor.conferir({"conferir_soma": True}, "- a: R$ 10.\nTotal: R$ 10."), [])

    def test_criterio_vazio_ou_digitado_errado_nao_passa(self):
        with tempfile.TemporaryDirectory() as d:
            for i, conteudo in enumerate(['{}', '{"precisa_te": ["x"]}']):
                c = Path(d) / f"{i}.json"
                c.write_text(conteudo)
                self.assertEqual(rodar("conferir", c, EX / "resposta-boa.txt"), 2)

    def test_mapa_ordena_e_classifica(self):
        linhas = gestor.mapa(EX / "processos.csv")
        self.assertEqual(linhas[0][1], "responder orçamento")
        destinos = {nome: destino for _, nome, destino in linhas}
        self.assertEqual(destinos["negociar com fornecedor"], "fica com você")
        self.assertEqual(destinos["conciliar pagamentos"], "IA faz, você aprova um por um")
        self.assertEqual(destinos["decidir desconto para cliente antigo"], "escreva a regra primeiro")

    def test_falha_anota(self):
        with tempfile.TemporaryDirectory() as d:
            arq = Path(d) / "falhas.md"
            rodar("falha", "total | errado", "--correcao", "conferir a soma", "--arquivo", arq)
            self.assertIn("total / errado | conferir a soma", arq.read_text(encoding="utf-8"))

    def test_troca_conta_quem_passou(self):
        c = EX / "criterios-orcamento.json"
        self.assertEqual(rodar("troca", c, EX / "resposta-boa.txt", EX / "resposta-convincente-errada.txt"), 0)


if __name__ == "__main__":
    unittest.main()
