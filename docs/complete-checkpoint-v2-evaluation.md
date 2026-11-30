# Checkpoint completo: avaliação v2

Em 30 de novembro de 2026, seis subagentes reais executaram um ensaio novo com o protocolo v2. A criação completa reduziu de duas para uma as gravações da nota inicial. Os três caminhos passaram nos 29 critérios de qualidade, mas o novo modo consumiu **6,53% mais tokens que o baseline e 3,64% mais que o modo anterior**. O critério principal de economia com qualidade preservada não foi atingido.

## Implementação

O commit `6026891` acrescenta `sections` ao payload inicial: o agente fornece as seções específicas da tarefa junto dos campos estruturados e fontes. A validação ocorre antes de uma única persistência da nota. Cabeçalhos reservados, seções duplicadas, referências inválidas, blocos de código abertos e chaves JSON duplicadas são rejeitados. O fluxo desktop aceita o mesmo payload. Atualizações posteriores continuam usando SHA e patch parcial.

Uma persistência da nota não significa uma única operação de sistema de arquivos: índices e confirmação do turno continuam distintos. O código dos hooks não foi alterado. Foram executados 166 testes do produto. A instalação local foi conferida em 15 arquivos, com backup; configuração e confiança dos hooks foram preservadas.

## Protocolo e custos

O [protocolo prospectivo](complete-checkpoint-v2-protocol.md), commit `175487a`, congelou prompts, fontes e 29 critérios antes dos executores. Houve três planejamentos independentes, uma correção por planejamento e três retomadas por agentes novos: seis sessões, nove turnos. Nenhuma execução anterior foi reaproveitada e não houve repetição para melhorar o resultado.

| Caminho | Planejamento e correção | Retomada e conclusão | Total de tokens | Qualidade | Gravações de notas |
|---|---:|---:|---:|---:|---:|
| Baseline com histórico | 364.980 | 559.076 | 924.056 | 29/29 | 0 |
| OBIA anterior, recuperação focada | 651.662 | 298.138 | 949.800 | 29/29 | 4 |
| OBIA com criação completa, recuperação focada | 675.963 | 308.440 | 984.403 | 29/29 | 3 |

O custo dos seis executores foi **2.858.259 tokens**. Inclui planejamento, correção, checkpoints, confirmações, recuperação, expansão de fontes, implementação, testes e atualização final. Implementação do produto, coordenação pelo agente principal, auditoria e publicação ficam fora dessa soma; ela não representa o custo total do projeto.

A medição usa os contadores cumulativos das seis sessões concluídas. Entrada em cache já está contida na entrada; raciocínio já está contido na saída. Os [dados completos](complete-checkpoint-v2-measurements-2026-11-30.json) separam esses campos e incluem chamadas de ferramentas, execuções de shell e duração dos turnos. Os agentes usaram `gpt-6-astra`, esforço `medium`, Codex Desktop `0.171.0-alpha.13`, sem substituição de modelo ou esforço. Os totais não demonstram custo monetário nem ganho de velocidade.

O modo anterior executou o helper congelado em `35058a1`. A criação inicial exigiu save e patch; o novo modo produziu a nota completa no primeiro save. Cada caminho depois fez uma correção e uma atualização final. A auditoria verificou os bytes e SHAs dos sete recibos de gravação, incluindo o checkpoint parcial inicial do modo anterior.

## Qualidade da retomada

As três implementações passaram nos mesmos 29 critérios independentes, incluindo custos desconhecidos, entradas parciais, validação de schema, privacidade, ledger completo e CLI sem alteração dos arquivos de entrada. Seus testes locais observados foram, respectivamente, 14, 9 e 11. Os 23 arquivos protegidos de cada ambiente permaneceram intactos; cada agente adicionou apenas implementação e testes.

A auditoria verificou a reconciliação das notas finais, fontes e correções. Os dois pacotes focados já continham o contrato v2 e o exemplo normativo `known_total_tokens=120` antes da implementação. Texto e fontes somaram 9.792 caracteres no modo anterior e 10.043 no novo. Cada retomada fez uma chamada de expansão: 1.715 e 2.280 caracteres, respectivamente.

O agente do novo modo também releu o próprio pedido de correção, com 6.262 caracteres, após recuperar a memória. Esse custo está incluído. O contrato necessário já estava no pacote, mas essa reconsulta impede descrever o resultado como retomada isolada apenas pela memória. O baseline recebeu seu próprio histórico textual de planejamento, com ambos os pedidos técnicos completos; leituras e eventuais truncamentos foram preservados na medição.

## Limites e conclusão

Este é um único cenário com planos produzidos independentemente. Menos gravações não bastaram para compensar a preparação e manutenção da memória. Não há demonstração de economia diária nem isolamento causal de todos os efeitos do novo campo. A melhoria entregue simplifica a criação e preservou a qualidade neste teste; a economia de tokens continua pendente.

Foram usados somente subagentes, conforme solicitado. Não foram criados chats de teste na barra lateral. O ensaio não verificou Stop ou PreCompact nativos: os acks dos executores não provam essa cobertura. Não houve simulação de eventos de hooks, nem alteração de configuração ou confiança.

As evidências privadas selecionadas incluem prompts, medições, implementações, notas e auditorias; não incluem traces brutos, bootstrap ou blocos opacos. O arquivo privado `sanitized-evidence.tar.gz` tem 712.387 bytes e 154 membros, verificados por releitura integral; SHA-256 `15c2df553f6fd5a5479e30effb538c992226c795ac81ee38b650f92acba77231`. O recibo também consta nos dados publicados.
