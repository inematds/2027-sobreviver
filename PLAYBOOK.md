# Playbook: construir o Gestor de IA da pasta vazia

Objetivo: um conferidor de entregas da IA com mapa de tarefas, diário de falhas e comparação entre fornecedores. Python 3, sem dependências.

## Árvore

```
gestor-ia/
├── kit/gestor.py
├── kit/ficha-de-processo.md
├── kit/exemplo/{processos.csv, criterios-orcamento.json, resposta-boa.txt, resposta-convincente-errada.txt}
├── tests/test_gestor.py
└── falhas.md            (criado no primeiro erro anotado)
```

## Diagrama

```
tarefas.csv -> mapa -> escolher 1 tarefa -> ficha + criterios.json
                                                  |
                        sua IA escreve a entrega -+
                                                  v
                                     conferir --reprovou--> falha -> corrigir ficha
                                        | passou
                                        v
                                 você lê e decide
```

## Passo 1: pasta e exemplos primeiro

```bash
mkdir -p gestor-ia/kit/exemplo gestor-ia/tests && cd gestor-ia && git init
```

Escreva os exemplos antes do código: uma entrega certa e uma que soa bem e está errada. Elas são o critério de pronto do próprio programa.

- `processos.csv`: `processo,vezes_por_semana,minutos,regra_clara,da_para_conferir,custo_do_erro` (`s`/`n`, `baixo`/`medio`/`alto`).
- `criterios-orcamento.json`: `{"precisa_ter": [...], "nao_pode_ter": [...], "maximo_de_palavras": 120, "conferir_soma": true}`.
- As duas respostas: itens `- nome: R$ 1,00` e `Total: R$ 1,00`.

## Passo 2: o conferidor

Pedido para Claude Code ou Codex:

> Crie `kit/gestor.py` em Python 3, só biblioteca padrão. `conferir criterios.json resposta.txt` lê as chaves precisa_ter, nao_pode_ter, maximo_de_palavras e conferir_soma, mostra PASSOU ou REPROVOU com cada falha e sai 0 ou 1. Chave desconhecida ou nenhum critério sai 2: nunca passar sem ter conferido. Escreva antes em `tests/test_gestor.py` os casos dos meus dois exemplos.

## Passo 3: o mapa

> Acrescente `mapa processos.csv`: horas por semana, maior primeiro. Sem regra clara: "escreva a regra primeiro". Sem como conferir: "fica com você". Custo alto: "IA faz, você aprova um por um"; médio: "você confere por amostra"; baixo: "a conferência automática decide".

## Passo 4: falhas e troca

> Acrescente `falha "o que" --correcao "como"` (linha com data em falhas.md) e `troca criterios.json a.txt b.txt` (mesmos critérios em cada resposta e quantas passaram).

## Passo 5: testar

```bash
python3 -m unittest discover -s tests
python3 kit/gestor.py conferir kit/exemplo/criterios-orcamento.json kit/exemplo/resposta-convincente-errada.txt ; echo $?
```

Esperado: `OK` nos testes; `REPROVOU`, `soma errada: itens dão 1170.00, total diz 1070.00` e `1`.

## Passo 6: usar na sua tarefa

1. Liste as tarefas e rode o mapa.
2. Escolha uma e preencha a ficha.
3. Transforme o "Está pronto quando" em critérios.
4. Confira toda entrega antes de enviar e anote cada falha.

Repetir toda semana: reveja `falhas.md` e transforme erro repetido em critério novo.

## Agendamento

Não há: a conferência roda quando existe uma entrega. Agendar só faz sentido se as entregas chegarem como arquivos numa pasta.

## Limites

Confere trechos, tamanho e soma em reais. Não julga tom nem verdade.
