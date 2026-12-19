"""Verifica separadamente o comportamento e o vínculo dos parâmetros SQL."""

import sqlite3
import unittest
from contextlib import ExitStack
from unittest.mock import Mock

from app import login
from lab.antes.app import login as anterior
from lab.contas import banco_demo


class TestLogin(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        recursos = ExitStack()
        cls.addClassCleanup(recursos.close)
        cls.banco, cls.senhas = recursos.enter_context(banco_demo())

    def test_controle_antes_e_depois(self):
        for funcao in (anterior, login):
            with self.subTest(versao=funcao.__module__):
                self.assertTrue(funcao(self.banco, "Lia", self.senhas["Lia"]))

    def test_versao_anterior_reproduz_erro_com_apostrofo(self):
        with self.assertRaises(sqlite3.OperationalError):
            anterior(self.banco, "D'Ávila", self.senhas["D'Ávila"])

    def test_nome_com_apostrofo_e_acento(self):
        self.assertTrue(login(self.banco, "D'Ávila", self.senhas["D'Ávila"]))

    def test_senha_incorreta(self):
        self.assertFalse(login(self.banco, "D'Ávila", "incorreta"))

    def test_senha_de_outra_conta(self):
        self.assertFalse(login(self.banco, "Lia", self.senhas["D'Ávila"]))

    def test_conta_ausente(self):
        self.assertFalse(login(self.banco, "Caio", self.senhas["Lia"]))

    def test_campos_vazios(self):
        self.assertFalse(login(self.banco, "", ""))
        self.assertFalse(login(self.banco, "Lia", ""))

    def test_consulta_fixa_e_parametro_separado(self):
        banco = Mock(spec=sqlite3.Connection)
        banco.execute.return_value.fetchone.return_value = None
        login(banco, "D'Ávila", "ficticia")
        banco.execute.assert_called_once_with(
            "SELECT salt, resumo FROM contas WHERE nome = ?", ("D'Ávila",)
        )

    def test_banco_em_memoria_e_somente_leitura(self):
        self.assertEqual(self.banco.execute("PRAGMA database_list").fetchone()[2], "")
        self.assertEqual(self.banco.execute("PRAGMA query_only").fetchone(), (1,))
        self.assertEqual(self.banco.execute("SELECT count(*) FROM contas").fetchone(), (2,))


if __name__ == "__main__":
    unittest.main()
