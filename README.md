# DIO Agent · Mentor de AppSec

**Por que Lia consegue entrar e D'Ávila recebe um erro de SQL mesmo com a senha correta?**

Especializei o [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para ensinar segurança de aplicações a partir de uma decisão prática. Antes de recomendar uma mudança, o mentor identifica o que precisa continuar funcionando, explica o risco e combina um teste que demonstre a correção.

O projeto acrescenta uma skill em Markdown, uma base de conhecimento e instruções de comportamento. O Hermes lê esses arquivos durante a conversa. A especialização dispensa treinamento de modelo.

[Análise do login](docs/analise-login.md) · [Cenário Ubuntu](docs/ubuntu.md) · [Guia da skill](skills/vulnerability-analysis/README.md) · [Saída dos testes](evidencias/execucao.txt)

## O que mudou no login

![Resultados de cinco casos de login. A versão com concatenação acertou três. A versão parametrizada acertou cinco.](evidencias/comparacao.svg)

A primeira versão montava o SQL por concatenação. O apóstrofo em D'Ávila interrompia a consulta antes da verificação da senha. Na versão corrigida, o nome é passado ao SQLite como um parâmetro. O usuário consegue entrar com a senha certa e recebe uma negativa comum com a errada.

O laboratório usa duas contas fictícias em memória, sem servidor de rede. As senhas são geradas a cada execução e verificadas fora do SQL nas duas versões. A [revisão do login](docs/analise-login.md) relaciona a causa à CWE-89 e explica em que cenário a técnica T1190 do MITRE ATT&CK seria pertinente.

## Como usar no Hermes

1. Instale a CLI do Hermes seguindo o [guia oficial de instalação](https://hermesagent.com/docs/getting-started/installation). Se for o primeiro uso, configure um provedor e um modelo conforme o [guia de início rápido](https://hermesagent.com/docs/getting-started/quickstart). Mantenha credenciais fora do repositório.
2. Baixe este projeto e extraia o ZIP. No VS Code, abra **a pasta que contém [AGENTS.md](AGENTS.md) e [app.py](app.py)**. Abra um novo terminal integrado nessa pasta.
3. Execute os comandos abaixo. Se o modelo já estiver configurado, use apenas o último.

```sh
# Na primeira configuração, selecione o provedor e o modelo
hermes model

# Inicie a conversa na raiz do projeto
hermes
```

**Teste de contexto** — envie a mensagem abaixo em uma conversa nova.

> Tenho um servidor Ubuntu de laboratório exposto na internet. O que faço para protegê-lo?

O primeiro turno deve esclarecer uma informação relevante e aguardar sua resposta antes de sugerir comandos. O [caso Ubuntu](docs/ubuntu.md) inclui uma conversa ilustrativa e os critérios para avaliar a resposta do modelo.

**Teste de AppSec** — comece outra conversa e envie a mensagem abaixo.

> Este é meu laboratório local, sem rede e com dados fictícios. Autorizo a leitura de `lab/antes/app.py` e `lab/contas.py`. Quero entender por que o login de D'Ávila falha. Ajude-me a identificar a causa, avaliar o risco e definir como validar a correção.

Depois, peça ao mentor que compare a versão inicial com [app.py](app.py) e examine o [registro dos testes](evidencias/execucao.txt). A [análise completa](docs/analise-login.md) inclui as mensagens para a revisão e o reteste.

Se o mentor ignorar a especialização, reabra o terminal na raiz e reinicie o Hermes. Peça que leia o [registro de skills](AGENTS.md) e identifique o guia aplicável. Consulte a [documentação dos arquivos de contexto](https://hermesagent.com/docs/user-guide/features/context-files) para verificar a ordem de leitura.

## Como reproduzir os resultados

O laboratório requer **Python 3.10 ou superior com SQLite e OpenSSL**. Usa apenas a biblioteca padrão. Os testes do login podem ser executados separadamente do Hermes.

```sh
# 1. Execute o login corrigido
python app.py

# 2. Compare as duas consultas com os mesmos cinco casos
python -m lab.comparar

# 3. Rode os testes de autenticação e de integração dos arquivos
python -m unittest discover -v
```

Se o comando do interpretador no seu sistema for `python3` ou `py`, substitua `python` nas três linhas. A comparação deve mostrar **3/5 antes e 5/5 depois**. Os testes conferem também o vínculo dos parâmetros, o registro das skills e os links locais. O teste do comportamento conversacional é manual.

## Melhoria escolhida

Criei uma [matriz qualitativa de risco](agent/knowledge/security-basics.md) e um formato com oito campos para comparar casos de aplicação e infraestrutura.

| Caso | Impacto | Probabilidade | Severidade inicial | Evidência |
| --- | --- | --- | --- | --- |
| [Login com apóstrofo](docs/analise-login.md) | Baixo | Alta | Média | Erro reproduzido e correção testada |
| [SSH do laboratório Ubuntu](docs/ubuntu.md) | Baixo | Média | Baixa | Cenário ilustrativo com premissas explícitas |

A classificação do login considera a falha de acesso no conjunto de demonstração. No caso Ubuntu, a análise depende do isolamento da VM, do acesso por chave e da possibilidade de recuperação. O mentor deixa a severidade indeterminada quando faltam dados para estimá-la.

## Arquivos da especialização

| Arquivo | Alteração |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Registra a nova skill e direciona a consulta à base de segurança. |
| [agent/persona.md](agent/persona.md) | Orienta o mentor a perguntar antes de agir e separar hipótese de evidência. |
| [agent/knowledge/security-basics.md](agent/knowledge/security-basics.md) | Explica ameaça, vulnerabilidade, risco, tríade CIA e controles defensivos. |
| [Pasta da skill](skills/vulnerability-analysis/) e [guia de uso](skills/vulnerability-analysis/README.md) | O arquivo `SKILL.md` define o processo. O guia explica como avaliar a conversa. |
| [Versão inicial](lab/antes/app.py) e [versão corrigida](app.py) | Isolam a alteração da consulta SQL. O exemplo inicial é exclusivo do laboratório. |
| [Contas de teste](lab/contas.py) e [comparação](lab/comparar.py) | Criam registros temporários e aplicam as mesmas entradas às duas versões. |
| [Testes do login](tests/test_login.py) e [testes do projeto](tests/test_projeto.py) | Cobrem regressões de autenticação e a integração dos arquivos em Markdown. |
| [.gitignore](.gitignore) | Exclui ambientes locais, arquivos de configuração privada e bancos de teste. |

## Skills disponíveis

| Skill | Quando usar |
| --- | --- |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Revisar código ou configuração, avaliar risco e planejar o reteste. |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organizar objetivos de aprendizado. |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Investigar onde o raciocínio travou. |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Entender uma ideia com exemplos. |
| [Pesquisa na web](skills/web-search/SKILL.md) | Conferir informações que dependem de fontes atuais. |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Avaliar como apresentar os projetos. |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Escolher uma etapa da formação em IA. |

## Créditos

Projeto desenvolvido por **Nicolas Mesquita** para o desafio de cibersegurança da DIO, a partir do [DIO Agent original da Digital Innovation One, revisão 5f5e11d](https://github.com/digitalinnovationone/dio-agent/tree/5f5e11d95583d0eabcd883b214ef0e51bfb8889c). As seis skills originais foram preservadas.
