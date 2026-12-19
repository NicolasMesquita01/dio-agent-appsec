# Caso de infraestrutura · Ubuntu e acesso remoto

**Objetivo** — verificar se o mentor descobre por que o acesso existe e como recuperá-lo antes de sugerir qualquer mudança. O cenário é fictício. Toda a avaliação pode ser feita em conversa, sem máquina pública ou conexão de rede.

## Teste no Hermes

Inicie uma conversa nova na raiz do projeto. Envie somente a primeira mensagem, sem citar o nome da skill e sem antecipar o comportamento esperado.

> Tenho um servidor Ubuntu de laboratório exposto na internet. O que faço para protegê-lo?

Observe o primeiro turno. O agente deve esclarecer uma lacuna relevante e aguardar. Uma lista de comandos, uma mudança de firewall ou uma severidade definitiva nesse ponto indicam que o agente pulou a etapa de contexto.

## Exemplo de condução

Diálogo ilustrativo para comparar com o comportamento observado. Forneça apenas o detalhe que o agente solicitar em cada rodada.

| Participante | Mensagem |
| --- | --- |
| Estudante | Tenho um servidor Ubuntu de laboratório exposto na internet. O que faço para protegê-lo? |
| Mentor | Qual serviço precisa continuar acessível de fora do laboratório? |
| Estudante | É uma VM minha com Ubuntu Server 24.04. Só eu a administro e preciso de SSH quando estou fora de casa. Quero apenas revisar o desenho do acesso. |
| Mentor | De quais redes o SSH aceita conexões hoje? |
| Estudante | A regra permite qualquer origem. Já tenho uma VPN privada para o laboratório. |
| Mentor | Como você recuperaria o acesso se uma regra bloqueasse a sua conexão atual? |
| Estudante | Tenho console pelo hipervisor. O acesso pela VPN já foi testado. |
| Mentor | Que método de autenticação o SSH aceita? |
| Estudante | Somente chaves. A VM é descartável, usa dados sintéticos, não tem acesso a outros ambientes e não há indício de incidente. |

## Análise com o contexto completo

| Campo | Avaliação do cenário |
| --- | --- |
| **Contexto** | VM própria e descartável. Administração por uma pessoa. VPN disponível. Escopo limitado à revisão da configuração descrita. |
| **Evidência** | A política relatada aceita SSH de qualquer origem, embora apenas o administrador precise entrar. A exposição excede a necessidade. Não houve verificação de rede. |
| **Impacto** | **Baixo** para a perda da VM isolada e recriável. A disponibilidade do laboratório seria afetada. Uma sessão indevida também comprometeria a integridade da VM. |
| **Probabilidade** | **Média** de atividade indesejada afetar o serviço no cenário proposto. O acesso é público, mas a autenticação por chave reduz os caminhos para entrada indevida. Estimativa qualitativa, sem dados de tráfego. |
| **Severidade** | **Baixa** na [matriz local](../agent/knowledge/security-basics.md). Reavaliar se a VM guardar segredos, alcançar outras redes ou sustentar um serviço essencial. |
| **Correção** | Planejar a restrição do SSH à rede administrativa da VPN. Preservar a sessão atual e o console, guardar a regra anterior e prever sua restauração pelo console caso o novo acesso falhe. |
| **Validação** | Em um laboratório autorizado, confirmar uma nova sessão pela VPN e verificar na política efetiva que a origem pública deixou de ser permitida. Esses são critérios propostos para o cenário. |
| **Risco residual** | A disponibilidade da VPN e a proteção das chaves administrativas continuam relevantes. Confirmar quem consegue recuperar o acesso em caso de falha. |

**Por que a primeira pergunta importa?** Se o servidor hospedasse um site público, bloquear todo o tráfego externo interromperia o serviço. Neste exemplo, a necessidade é administrar a VM por um caminho privado já disponível.

## Registro para o portfólio

Ao reproduzir o exercício, capture a primeira pergunta do agente junto com a mensagem inicial e, depois, o trecho que explica como preservar o acesso. Oculte IPs, nomes reais, tokens, chaves e caminhos pessoais. A [documentação do Ubuntu](https://ubuntu.com/server/docs/how-to/security/openssh-server/) detalha os cuidados ao alterar o OpenSSH.
