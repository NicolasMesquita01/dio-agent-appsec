# Revisão de segurança do login

**Achado APP-01 · Injeção de SQL (CWE-89) · Mitigado na consulta testada**

O teste começou com um requisito simples. Uma pessoa chamada D'Ávila precisa conseguir entrar com a senha correta e receber uma negativa comum quando digitar a senha errada. O apóstrofo faz parte do sobrenome. Removê-lo mudaria a identidade pesquisada.

## Antes da correção

Na [versão inicial](../lab/antes/app.py), o programa monta a instrução antes de chamar o SQLite.

```python
consulta = "SELECT salt, resumo FROM contas WHERE nome = '" + nome + "'"
conta = banco.execute(consulta).fetchone()
```

O mesmo caractere delimita o texto em SQL e aparece no nome. Quando D'Ávila entra na consulta, a aspa encerra o valor antes da hora. O SQLite devolve `OperationalError` antes da verificação da senha.

**Como isso poderia ser explorado?** Quem controla uma parte da instrução pode, em certas condições, mudar a lógica da seleção. Dependendo da operação e dos privilégios, isso pode levar à leitura de registros indevidos. Neste código a verificação da senha ainda acontece em Python. O erro observado não demonstra acesso indevido, desvio de autenticação ou vazamento.

### O que dizem as classificações

- [CWE-89](https://cwe.mitre.org/data/definitions/89.html) identifica a fraqueza que permite à entrada interferir na estrutura do SQL.
- [MITRE ATT&CK T1190 — Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/) se aplica como hipótese se uma aplicação exposta à internet for explorada para obter acesso inicial. O laboratório não publica serviço algum. A técnica contextualiza uma possibilidade, sem atribuir um ataque ao experimento.

## Depois da correção

Na [versão corrigida](../app.py), o SQL fica constante e a tupla de um elemento contém o valor.

```python
conta = banco.execute(
    "SELECT salt, resumo FROM contas WHERE nome = ?", (nome,)
).fetchone()
```

O driver vincula o nome ao marcador `?`. O apóstrofo permanece dentro do dado. A função compartilhada [conferir_senha](../lab/contas.py) verifica a senha fora do SQL em ambas as versões. Isso permite comparar a mudança na consulta sem alterar a regra de autenticação.

## Registro do achado

| Campo | Avaliação |
| --- | --- |
| **Contexto** | Código próprio, execução local, duas contas fictícias, SQLite em memória e somente leitura durante os testes. |
| **Evidência** | O nome é concatenado ao SQL. A versão inicial falha nas duas tentativas com apóstrofo. A revisão do código identifica a causa e o teste confirma o efeito. |
| **Impacto** | **Baixo** no laboratório. A disponibilidade do login de uma conta fictícia foi afetada. A leitura de dados e a alteração de registros não foram demonstradas. |
| **Probabilidade** | **Alta** para a falha funcional no conjunto de demonstração. Há uma conta com apóstrofo entre as duas e toda tentativa com esse nome percorre a consulta defeituosa. Essa avaliação não mede a chance de ataque externo. |
| **Severidade** | **Média** antes da correção, conforme a [matriz do projeto](../agent/knowledge/security-basics.md). Corrigir antes de reutilizar o exemplo. Uma aplicação com dados reais exige nova análise. |
| **Correção** | Passar o nome como parâmetro separado. Preservar a comparação da senha, o nome original e o comportamento dos demais logins. |
| **Validação** | O teste comparativo passou de 3 para 5 resultados corretos em 5 casos. Um teste adicional verifica os argumentos de `execute` para impedir o retorno da concatenação. |
| **Risco residual** | A consulta revisada separa a entrada do SQL. A conclusão se limita a esse ponto. Sessões, limite de tentativas, transporte e autorização de um serviço real ficam fora do escopo. |

## Evidência do reteste

| Entrada | Antes | Depois | Esperado |
| --- | --- | --- | --- |
| Lia, senha correta | Permitir | Permitir | Permitir |
| Lia, senha incorreta | Negar | Negar | Negar |
| Conta ausente | Negar | Negar | Negar |
| D'Ávila, senha correta | Erro SQL | Permitir | Permitir |
| D'Ávila, senha incorreta | Erro SQL | Negar | Negar |

O [registro de execução](../evidencias/execucao.txt) contém as saídas do programa, da [comparação](../lab/comparar.py) e dos [testes de regressão](../tests/test_login.py). A combinação de leitura do código e testes ajuda a excluir uma falsa correção que apenas capturasse a exceção e negasse todos os acessos com apóstrofo.

## Como conduzir a revisão no Hermes

Envie uma mensagem por etapa. Antes de passar à segunda, explique com suas palavras onde o nome entrou na instrução.

1. **Análise inicial** — “Este é meu laboratório local com dados fictícios e SQLite em memória. Autorizo somente a leitura de `lab/antes/app.py` e `lab/contas.py`. Como especialista em AppSec, me ajude a entender por que D'Ávila falha. Diferencie a classe CWE de uma possível técnica do MITRE ATT&CK e mostre como reescrever a consulta.”
2. **Reteste** — “Agora leia `app.py`, `tests/test_login.py` e `evidencias/execucao.txt`. Compare a consulta com a original. Use a matriz do projeto e explique o que as evidências permitem afirmar sobre a mitigação. Diferencie os resultados registrados do que você executou.”
3. **Aprendizado** — “Se eu apenas capturasse o erro do SQLite e devolvesse acesso negado, qual caso do teste continuaria falhando e por quê?”

### Referências de implementação

- [Python — passagem de valores ao sqlite3](https://docs.python.org/3/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries)
- [OWASP — prevenção de SQL Injection](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [OWASP — armazenamento de senhas](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
