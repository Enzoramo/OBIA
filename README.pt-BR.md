# OBIA

**Memória de tarefas para agentes de IA, em notas Markdown conectadas no Obsidian.**

[English](README.md) · [Skill](skills/obia/SKILL.md) · [Comandos](skills/obia/references/commands.md)

A OBIA registra o contexto que vale preservar: objetivo, restrições, decisões,
fontes, hipóteses, dúvidas e próximos passos. Em outra sessão, o agente recupera
apenas as notas relevantes, verifica o que precisa de confirmação e continua.

O agente escolhe o que registrar e quais relações fazem sentido. Um utilitário
Python valida os dados, grava Markdown, mantém versões anteriores e limita o
contexto devolvido na recuperação. O Obsidian exibe as notas, links e grafo;
não precisa estar aberto para a gravação funcionar.

## O que esta versão entrega

- Uma nota atual por tarefa, organizada por projeto.
- Ligações com justificativa entre notas existentes.
- Separação entre fatos, decisões, hipóteses e correções, com referências às fontes.
- Busca por palavras e recuperação adaptativa: núcleo integral e detalhes sob demanda.
- Recuperação opcional por foco: seções completas pertinentes à tarefa, núcleo de restrições e incertezas preservado, fontes e SHA do mesmo snapshot.
- Leitura seletiva, fontes citadas na mesma chamada e reutilização explícita de contexto pelo SHA.
- Criação completa do checkpoint inicial, com seções específicas e fontes em uma persistência da nota.
- Confirmação de leitura após gravar, evitando chamadas rotineiras separadas de leitura/verificação.
- [Fluxo síncrono no app Codex](skills/obia/references/desktop.md): recuperação/vínculo e gravação/ack reunidos pela ferramenta de terminal existente, sem mudar configuração ou confiança dos hooks.
- [Adaptador opcional de handoff estruturado](skills/obia/references/handoff.md) para hosts que injetam memória e gravam a saída estruturada do modelo.
- Proteção contra sobrescritas concorrentes pelo utilitário e histórico local.
- Edição parcial que preserva seções humanas, propriedades e comentários YAML.
- Instalador público com um cofre separado por projeto, incluindo worktrees.
- Hooks opcionais para recuperar contexto salvo e solicitar checkpoints.
- Python 3.10+ e ruamel.yaml, sem APIs pagas ou plugins de Obsidian.
- Formato Agent Skills e instruções de instalação para Codex e Claude Code.

O [novo ensaio do protocolo v2](docs/complete-checkpoint-v2-evaluation.md) passou nos 29 critérios nos três caminhos. A criação completa reduziu as gravações iniciais de duas para uma, mas consumiu 6,53% mais tokens que o baseline e 3,64% mais que o modo focado anterior, incluindo checkpoints.

**Economia geral de tokens e redução de alucinações não estão demonstradas.**
Veja a [análise de trabalho e tokens](docs/economia-trabalho-tokens.md) para
contagens locais do contexto e cenários de poupança, separados de resultados
de uma comparação controlada. O [benchmark de recuperação progressiva](docs/progressive-retrieval.md)
acrescenta comparações sintéticas reproduzíveis, incluindo fontes e casos negativos.
Um [piloto com 18 execuções reais](docs/real-agent-evaluation.md) mediu maior consumo
total numa única retomada via CLI, incluindo criação/manutenção de checkpoints,
com todos os critérios funcionais e de retenção aprovados. Não avaliou a injeção
automática de contexto pelos hooks.
Uma [otimização posterior com 24 execuções medidas](docs/economical-checkpoints.md)
reduziu os tokens inclusivos do OBIA em 35,1% e chamadas de comando em 28,9%.
As seis retomadas finais passaram nos 16 critérios e na auditoria de memória;
ainda custaram cerca do dobro do baseline, com criação incluída. Essa validação
reutiliza explicitamente os custos anteriores de criação/baseline.
Um [estudo do adaptador integrado com 36 execuções](docs/integrated-handoff-evaluation.md)
mediu **16,9% menos tokens totais** na rodada final nova, incluindo criação e
atualização dos checkpoints, com os 16 critérios e auditoria de memória aprovados.
Históricos longos economizaram 29,6%; os curtos ainda custaram 5,3% a mais. O modo
exige integração explícita do host e não mede o fluxo padrão dos hooks. Entrada
não cacheada, saída e duração aumentaram; não há economia financeira ou ganho de
velocidade demonstrados. A primeira rodada negativa e seus custos permanecem no relatório.
Um [teste com subagentes nativos do Codex](docs/desktop-native-evaluation.md)
avalia o fluxo síncrono, incluindo todo o planejamento e os checkpoints. O
consumo medido foi menor, mas a comparação de qualidade congelada ficou
inconclusiva por ambiguidade nos requisitos dos metadados do formato. O diagnóstico
separado não substitui os placares originais. Os subagentes não exercitaram o Stop
nativo; economia diária de ponta a ponta com qualidade equivalente **não está
demonstrada**.
Um [piloto da recuperação por foco](docs/task-focused-evaluation.md) mediu 8,22%
menos tokens inclusivos que um baseline novo, mas obteve 28/29 critérios contra
29/29 do baseline e da recuperação breve. A ambiguidade restante sobre custos
parciais foi esclarecida para execuções futuras; o placar original permanece,
sem comprovação de qualidade equivalente ou cobertura do Stop nativo.
A skill não recupera o que nunca foi salvo, não amplia a janela do modelo e não
garante ativação automática antes de toda compactação. Ela mantém uma memória
externa que o agente precisa consultar e conferir.

## Instalar e começar

Clone o repositório fora do seu cofre privado:

```sh
git clone https://github.com/Enzoramo/OBIA.git
cd OBIA
```

Escolha uma pasta privada existente que receberá os cofres:

```sh
python3 install.py --host codex --vaults-root '/privado/Obsidian' --project '/trabalho/meu-app'
# Ou:
python3 install.py --host claude --vaults-root '/privado/Obsidian' --project '/trabalho/meu-app'
```

O instalador adiciona a skill, a dependência YAML e instruções de memória ao host.
Cada projeto novo recebe um cofre `OBIA - <projeto>`. Subpastas e worktrees reutilizam
o mesmo cofre do projeto. Abra a pasta criada como cofre no Obsidian.

Para atualizar, repita os mesmos caminhos com `--update`. A versão anterior fica
em backup; os registros de projetos, memórias e demais instruções são preservados.
Veja [instalação e migração](docs/installation.md) para configurar caminhos,
Windows e instalações existentes em `~/.codex/skills`.

Adicione `--hooks` para configurar os [eventos de retomada e checkpoint](docs/hooks.md).
O Codex exige a revisão normal dos hooks antes de ativá-los. A recuperação cobre
o contexto salvo; o agente continua responsável por escrever os checkpoints.

No Codex você pode chamar `$obia`; no Claude Code, `/obia`. O host precisa carregar
as instruções e permitir acesso aos arquivos. Outros agentes podem ler o mesmo
`SKILL.md` e usar o utilitário com acesso ao sistema de arquivos.

## Experimentar com dados fictícios

```sh
python3 -m pip install -r skills/obia/requirements.txt
python3 examples/demo.py
python3 -m unittest discover -s tests -v
```

A demonstração cria um cofre temporário, grava duas tarefas conectadas e recupera
o contexto em outro processo. Nenhuma nota pessoal é usada. Os testes verificam
o armazenamento e a recuperação; não medem a qualidade de raciocínio de uma IA.

## Como a memória fica organizada

```text
meu-cofre/OBIA/
├── index.md
├── projects/meu-app/
│   ├── index.md
│   └── tasks/
│       ├── escolha-do-armazenamento.md
│       └── cache-offline.md
└── .history/meu-app/cache-offline/<sha-anterior>.md
```

Os índices ajudam a localizar tarefas. A nota contém o estado atual e as fontes.
O histórico guarda versões anteriores, mas fica fora da busca normal. Ao retomar,
o agente começa pelo projeto e pela tarefa relevantes, em vez de ler todo o cofre.
Os hooks carregam as seções essenciais inteiras e indicam os detalhes omitidos;
notas pequenas podem ser devolvidas completas quando isso custa menos caracteres.
Um núcleo que não caiba exige leitura integral, sem truncar restrições. O comando
`recall` mantém notas completas por padrão; `--view brief` ativa a seleção adaptativa.

**O repositório da skill é público; suas memórias continuam locais.** A OBIA não
publica nem sincroniza o cofre. Quando um agente lê as notas, o conteúdo pode ser
processado pelo provedor desse agente conforme as configurações dele.

Fontes devem ser verificadas; uma memória repetida não vira evidência nova. Não
guarde segredos. O histórico também retém textos removidos de notas atuais.
Use um escritor por vez entre dispositivos sincronizados: um bloqueio local não
coordena gravações simultâneas por iCloud ou outros serviços.

Mais detalhes no [README em inglês](README.md), no
[formato das notas](skills/obia/references/memory-format.md) e nos
[cenários de avaliação](docs/evaluation.md). Licença [MIT](LICENSE).
