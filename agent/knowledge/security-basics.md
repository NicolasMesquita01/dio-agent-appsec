# Fundamentos de segurança para a mentoria

## Da falha ao risco

| Conceito | Significado | Exemplo no login |
| --- | --- | --- |
| Ativo | Algo que precisa de proteção | A identidade de cada conta. |
| Vulnerabilidade | Fraqueza de implementação ou configuração | O programa inclui o nome digitado no texto SQL. |
| Ameaça | Evento ou ação capaz de causar dano | Uma entrada pode interferir na interpretação da consulta. |
| Risco | Possibilidade de dano, considerando probabilidade e impacto no ambiente | Um erro pode impedir um usuário legítimo de entrar. Dados reais e acesso público mudariam a avaliação. |
| Controle | Medida que reduz a probabilidade ou a consequência | A consulta usa um parâmetro para o nome. |
| Risco residual | Parcela que permanece após a correção | Outras consultas ou regras de acesso ainda podem precisar de revisão. |

## Tríade CIA

- **Confidencialidade** protege a informação contra leitura indevida. Qual dado poderia ser visto e por quem?
- **Integridade** protege dados e decisões contra alterações indevidas. A aplicação continua selecionando a conta correta?
- **Disponibilidade** mantém o serviço utilizável. Uma pessoa autorizada consegue entrar quando precisa?

Um erro de consulta comprova uma falha funcional. Para afirmar que alguém leu dados, alterou registros ou acessou uma conta, exija evidência específica.

## Matriz qualitativa do projeto

Escolha a consequência plausível mais relevante **dentro do escopo**. Avalie a chance de ela ocorrer no uso previsto, considerando barreiras existentes. Não confunda a facilidade de repetir um teste com a frequência esperada de um incidente.

| Nível | Impacto | Probabilidade |
| --- | --- | --- |
| Baixo ou baixa | Falha pontual em dados descartáveis, com recuperação imediata | A consequência exige condições raras ou acesso muito restrito |
| Médio ou média | Indisponibilidade parcial ou pequena parcela de dados reais afetada | Condições plausíveis no uso comum, com barreiras parciais |
| Alto ou alta | Acesso privilegiado indevido, perda de dados sensíveis ou interrupção essencial | O caminho está amplamente acessível, com poucas barreiras efetivas |

| Impacto ↓ / Probabilidade → | Baixa | Média | Alta |
| --- | --- | --- | --- |
| Baixo | Baixa | Baixa | Média |
| Médio | Baixa | Média | Alta |
| Alto | Média | Alta | Crítica |

Esta escala define a **severidade contextual** usada no projeto. Ela não calcula CVSS. Use “indeterminada” se faltar uma das dimensões. Registre as premissas e reavalie quando exposição, dados ou controles mudarem.

- **Baixa** — corrija no ciclo normal e preserve o teste de regressão.
- **Média** — planeje a correção no próximo ciclo e confirme a responsabilidade.
- **Alta** — priorize a correção e avalie uma contenção temporária.
- **Crítica** — acione o responsável de imediato para conter o risco com segurança.

## Práticas para aplicar na revisão

- Vincule valores por parâmetros. Se a aplicação precisar escolher nomes de tabelas ou colunas, mapeie opções permitidas para identificadores fixos.
- Armazene senhas com um algoritmo próprio para senhas e um salt aleatório por conta. Não registre credenciais em logs, prompts ou capturas.
- Conceda só o acesso necessário, mantenha componentes atualizados e reduza a exposição dos serviços administrativos.
- Antes de mudar acesso remoto, confirme a recuperação por console e valide uma segunda sessão autorizada. Preserve a sessão atual até confirmar o novo caminho.
- Use dados sintéticos, mensagens de erro discretas e testes de regressão. Verifique restauração de backups e monitore eventos relevantes sem expor dados pessoais.

## Como citar uma referência

**CWE** descreve classes de fraquezas. **CVE** identifica vulnerabilidades específicas publicadas. **MITRE ATT&CK** descreve comportamentos de adversários. Uma mesma falha pode permitir comportamentos diferentes conforme a exposição e os privilégios.

Consulte as referências sobre [injeção SQL na CWE](https://cwe.mitre.org/data/definitions/89.html), [consultas parametrizadas na OWASP](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html), [armazenamento de senhas na OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), [T1190 no ATT&CK](https://attack.mitre.org/techniques/T1190/) e [OpenSSH no Ubuntu Server](https://ubuntu.com/server/docs/how-to/security/openssh-server/).
