"""Compare o mesmo conjunto de entradas com python -m lab.comparar."""

import sqlite3

from app import login as corrigido
from lab.antes.app import login as anterior
from lab.contas import banco_demo


def comparar() -> list[tuple[str, str, str, str]]:
    linhas = []
    with banco_demo() as (banco, senhas):
        casos = [
            ("Conta válida", "Lia", senhas["Lia"], "Permitir"),
            ("Senha incorreta", "Lia", "erro", "Negar"),
            ("Conta ausente", "Caio", senhas["Lia"], "Negar"),
            ("D'Ávila, senha correta", "D'Ávila", senhas["D'Ávila"], "Permitir"),
            ("D'Ávila, senha incorreta", "D'Ávila", "erro", "Negar"),
        ]
        for caso, nome, senha, esperado in casos:
            try:
                antes = "Permitir" if anterior(banco, nome, senha) else "Negar"
            except sqlite3.OperationalError:
                antes = "Erro SQL"
            depois = "Permitir" if corrigido(banco, nome, senha) else "Negar"
            linhas.append((caso, antes, depois, esperado))
    return linhas


def main() -> None:
    resultados = comparar()
    formato = "{:<28} {:<12} {:<12} {}"
    print(formato.format("Caso", "Antes", "Depois", "Esperado"))
    for linha in resultados:
        print(formato.format(*linha))
    total = len(resultados)
    antes = sum(a == e for _, a, _, e in resultados)
    depois = sum(d == e for _, _, d, e in resultados)
    print(f"Conformes antes: {antes}/{total} | Conformes depois: {depois}/{total}")
    base_esperada = ["Permitir", "Negar", "Negar", "Erro SQL", "Erro SQL"]
    if depois != total or [a for _, a, _, _ in resultados] != base_esperada:
        raise SystemExit("A comparação divergiu do comportamento de referência.")


if __name__ == "__main__":
    main()
