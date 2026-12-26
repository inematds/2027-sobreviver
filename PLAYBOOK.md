# Playbook: pôr a validação na sua rotina

Este é o kit do guia Sobreviver a 2027. Objetivo: em poucas semanas, nenhuma entrega de IA sai sem que você tenha aberto a fonte e o resultado, e você sabe quanto deixar com cada IA.

## Árvore

```
validacao/
├── tarefas/2027-01-05-contrato-ana.md    (cópia da ficha de validação, uma por tarefa)
└── equipe/meu-chat.md                    (cópia da ficha da equipe, uma por IA)
```

## Diagrama

```
o que eu penso -> pedido -> IA faz -> é verdade? -> fez o que pedi? -> eu decido
                    ^                     | não            | não          |
                    +---------------------+----------------+              v
                                                             erro na ficha da IA -> sobe ou desce um degrau
```

## Passo 1: pasta e primeira ficha

Sem terminal: crie uma pasta chamada `validacao` no computador ou no celular, abra a [ficha de validação](kit/ficha-de-validacao.md) e a [ficha da equipe](kit/ficha-da-equipe-de-ia.md), copie o texto para dois documentos seus e guarde ali. Papel também serve.

Se você usa terminal e já baixou o projeto:

```bash
mkdir -p validacao/tarefas validacao/equipe
cp 2027-sobreviver/kit/ficha-de-validacao.md validacao/tarefas/primeira.md
cp 2027-sobreviver/kit/ficha-da-equipe-de-ia.md validacao/equipe/meu-chat.md
```

Pronto quando: a primeira ficha tem a sua ideia escrita antes do pedido.

## Passo 2: a mesma tarefa, cinco vezes

Peça sempre a fonte com o trecho exato e o resultado item por item. Abra os dois. Anote cada erro na ficha da IA.

Pronto quando: há cinco fichas da mesma tarefa, todas com as colunas "Abri?" respondidas.

## Passo 3: teste de entrada com uma segunda IA

Dê às duas uma tarefa difícil da qual você já sabe a resposta. Confira as duas do mesmo jeito.

Pronto quando: cada IA tem a sua ficha, com pelo menos um acerto e um erro vistos por você.

## Passo 4: o degrau de cada tarefa

Marque o degrau AL de cada tarefa, não de cada IA. Suba um de cada vez; erro novo desce um. Dinheiro, contrato, saúde e o que não dá para desfazer param no AL3.

Pronto quando: você sabe dizer, para cada tarefa, onde você entra.

## Passo 5: o seu primeiro sistema

Comece pelo OSWork e siga a tabela do [README](README.md), um projeto por vez. Em cada um, ponha uma checagem antes de o resultado sair.

Se já usa Claude Code ou Codex, peça:

> Neste projeto, antes de dizer que terminou, mostre o resultado e a prova de cada item que eu pedi. Se não conseguiu provar algum, diga qual. Nada é enviado para fora sem o meu sim.

Pronto quando: você provocou um erro de propósito e a checagem segurou.

## Rotina

Uma vez por semana, 15 minutos: leia os erros da semana, ajuste os degraus e escolha o que passar a conferir melhor.

## Limites

As fichas dizem onde olhar; não acham o erro sozinhas. Não medimos quantos erros elas evitam.
