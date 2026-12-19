"""Exemplo intencionalmente vulnerável. Use apenas com os dados de lab.contas."""

import sqlite3

from lab.contas import conferir_senha


def login(banco: sqlite3.Connection, nome: str, senha: str) -> bool:
    """Reproduz o defeito original para comparar as duas consultas."""
    consulta = "SELECT salt, resumo FROM contas WHERE nome = '" + nome + "'"
    conta = banco.execute(consulta).fetchone()
    return conferir_senha(conta, senha)
