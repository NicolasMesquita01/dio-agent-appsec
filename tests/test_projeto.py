"""Confere a estrutura do projeto sem chamar o Hermes ou usar a rede."""

import re
import unittest
from pathlib import Path


RAIZ = Path(__file__).resolve().parents[1]
SKILL = "vulnerability-analysis"
PASTA = RAIZ / "skills" / SKILL


def ler(caminho: str) -> str:
    return (RAIZ / caminho).read_text(encoding="utf-8")


class TestProjeto(unittest.TestCase):
    def test_cabecalho_da_skill(self):
        texto = (PASTA / "SKILL.md").read_text(encoding="utf-8")
        inicio, cabecalho, corpo = texto.split("---", 2)
        self.assertEqual(inicio, "")
        campos = dict(linha.split(": ", 1) for linha in cabecalho.strip().splitlines())
        self.assertEqual(campos["name"], PASTA.name)
        self.assertTrue(campos["description"].strip())
        self.assertTrue(corpo.strip())
        self.assertTrue((PASTA / "README.md").read_text(encoding="utf-8").strip())

    def test_registro_de_todas_as_skills(self):
        for arquivo in ("AGENTS.md", "README.md"):
            linhas = [linha for linha in ler(arquivo).splitlines() if linha.startswith("|")]
            for skill in (RAIZ / "skills").glob("*/SKILL.md"):
                caminho = skill.relative_to(RAIZ).as_posix()
                with self.subTest(arquivo=arquivo, skill=caminho):
                    self.assertEqual(sum(caminho in linha for linha in linhas), 1)

    def test_integracao_com_persona_e_conhecimento(self):
        self.assertIn(SKILL, ler("agent/persona.md"))
        base = "agent/knowledge/security-basics.md"
        for arquivo in ("AGENTS.md", f"skills/{SKILL}/SKILL.md"):
            self.assertIn(base, ler(arquivo))
        for conceito in ("vulnerabilidade", "ameaça", "risco", "confidencialidade",
                         "integridade", "disponibilidade"):
            self.assertIn(conceito, ler(base).lower())

    def test_formato_comum_dos_dois_casos(self):
        campos = ("Contexto", "Evidência", "Impacto", "Probabilidade",
                  "Severidade", "Correção", "Validação", "Risco residual")
        for arquivo in (f"skills/{SKILL}/SKILL.md", "docs/analise-login.md", "docs/ubuntu.md"):
            texto = ler(arquivo).replace("**", "")
            posicoes = [texto.index(f"| {nome} |") for nome in campos]
            self.assertEqual(posicoes, sorted(posicoes))

    def test_links_locais_da_documentacao(self):
        documentos = list(RAIZ.glob("*.md"))
        for pasta in ("agent", "skills", "docs"):
            documentos.extend((RAIZ / pasta).rglob("*.md"))
        for documento in documentos:
            texto = documento.read_text(encoding="utf-8")
            for link in re.findall(r"\]\(([^)]+)\)", texto):
                if link.startswith(("http:", "https:", "#", "mailto:")):
                    continue
                alvo = (documento.parent / link.split("#")[0]).resolve()
                with self.subTest(origem=documento.name, link=link):
                    self.assertTrue(alvo.is_relative_to(RAIZ))
                    if alvo.is_dir():
                        self.assertTrue(any(alvo.iterdir()))
                    else:
                        self.assertTrue(alvo.is_file())
                        self.assertGreater(alvo.stat().st_size, 0)


if __name__ == "__main__":
    unittest.main()
