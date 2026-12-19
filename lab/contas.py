"""Dados fictícios e verificação de senha compartilhados pelas duas versões."""

import hashlib
import hmac
import secrets
import sqlite3
from contextlib import contextmanager
from typing import Iterator


def derivar(senha: str, salt: bytes) -> bytes:
    return hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), salt, 600_000)


def conferir_senha(conta: tuple[bytes, bytes] | None, senha: str) -> bool:
    # Mantém a derivação mesmo quando a busca não encontra uma conta.
    salt, esperado = conta if conta is not None else (bytes(16), bytes(32))
    confere = hmac.compare_digest(derivar(senha, salt), esperado)
    return conta is not None and confere


@contextmanager
def banco_demo() -> Iterator[tuple[sqlite3.Connection, dict[str, str]]]:
    """Mantém as credenciais sintéticas somente durante a execução local."""
    banco = sqlite3.connect(":memory:")
    try:
        banco.execute(
            "CREATE TABLE contas (nome TEXT PRIMARY KEY, "
            "salt BLOB NOT NULL, resumo BLOB NOT NULL)"
        )
        credenciais = {}
        for nome in ("Lia", "D'Ávila"):
            senha = secrets.token_urlsafe(18) + "'"
            salt = secrets.token_bytes(16)
            banco.execute(
                "INSERT INTO contas VALUES (?, ?, ?)",
                (nome, salt, derivar(senha, salt)),
            )
            credenciais[nome] = senha
        banco.commit()
        banco.execute("PRAGMA query_only = ON")
        yield banco, credenciais
    finally:
        banco.close()
