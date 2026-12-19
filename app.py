"""Login didático corrigido. Execute com Python 3.10+ na raiz do projeto."""

import sqlite3

from lab.contas import banco_demo, conferir_senha


def login(banco: sqlite3.Connection, nome: str, senha: str) -> bool:
    """Busca a conta pelo nome exato e confere a senha fora da consulta."""
    conta = banco.execute(
        "SELECT salt, resumo FROM contas WHERE nome = ?", (nome,)
    ).fetchone()
    return conferir_senha(conta, senha)


if __name__ == "__main__":
    with banco_demo() as (conexao, credenciais):
        for usuario, segredo in credenciais.items():
            resultado = login(conexao, usuario, segredo)
            print(usuario, "-", "acesso permitido" if resultado else "acesso negado")
        aceitou = login(conexao, "Lia", "erro")
        print("Senha incorreta -", "acesso permitido" if aceitou else "acesso negado")
