# Gestor de IA 2027

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![Gestor de IA 2027](guia/assets/banner.jpg)](https://inematds.github.io/2027-sobreviver/guia/)

## O que é

Um kit gratuito para quem já usa IA no trabalho e quer deixar de só pedir e aceitar. Você escreve o que é "pronto" numa tarefa que se repete, confere a entrega antes de enviar, anota cada falha e compara outra IA pelos mesmos critérios. Vem com um exemplo de orçamento que soa bem e tem a soma errada. Precisa de Python 3; as três decisões também funcionam no papel.

## Guia de uso

**https://inematds.github.io/2027-sobreviver/guia/**

## Peça para a sua IA

> Leia o repositório https://github.com/inematds/2027-sobreviver (README e PLAYBOOK.md) e me explique em linguagem simples o que o kit faz e o que não faz. Não instale nem mude nada antes do meu sim. Com o meu sim: baixe numa pasta minha, rode os testes e os dois exemplos, e depois me ajude a preencher a ficha de uma tarefa minha, sem inventar regra.

## Quanto custa

O guia e o kit são grátis. Mapear, conferir, anotar e comparar rodam no seu computador, sem IA e sem cobrança por uso. Só gasta IA quando você pede a uma IA que escreva ou explique, no plano que você já tem (confira o preço no site oficial).

## O que vem no kit

Este kit serve para você sair de quem aceita a resposta para quem decide se ela pode sair. Para isso, você recebe:

**O que o programa faz**
- **Mapa de tarefas** (`gestor.py mapa`): ordena por horas e diz quanta conferência cada uma pede.
- **Conferidor** (`gestor.py conferir`): aprova ou reprova a entrega pelos seus critérios.
- **Diário de falhas** (`gestor.py falha`): guarda o erro e a correção, com data.
- **Comparação entre IAs** (`gestor.py troca`): passa várias respostas pela mesma régua.

**O que vem junto**
- **[Ficha de processo](kit/ficha-de-processo.md)**: uma página por tarefa, com o pedido para a IA.
- **[Exemplo de orçamento](kit/exemplo/)**: tarefas, critérios, uma resposta certa e uma convincente e errada.
- **Testes** (`tests/`) e **[PLAYBOOK.md](PLAYBOOK.md)**.

## Baseado em

- [Entrevista de Jack Clark à Sky News](https://www.youtube.com/watch?v=4JYEDaWYfY0) (15/12/2026): 2027 "vai parecer dez vezes" 2026 e o autoaperfeiçoamento recursivo mais provável em 2027. É previsão dele.
- [Stanford Digital Economy Lab](https://digitaleconomy.stanford.edu/news/canariesaug26/) (12/08/2026): defasagem de cerca de 19% no emprego de 22 a 25 anos nas ocupações mais expostas, frente às menos expostas. Entre profissionais experientes não há defasagem parecida. Descritivo, não causal.
- [SHL](https://www.shl.com/about/news-and-events/press-releases/workers-replaced-by-ai-would-demand-higher-pay-and-greater-job-security-to-return-shl-research-finds/) (29/10/2026): o que trabalhadores substituídos e chamados de volta desejariam.

Projeto vizinho: [Prompt, Pasta, Terminal](https://github.com/inematds/2027-10x) ensina a pedir e organizar; este ensina a decidir se o resultado pode sair.

---

## Instalação técnica

Python 3, só biblioteca padrão. Sem rede e sem chave de API.

```bash
git clone https://github.com/inematds/2027-sobreviver
cd 2027-sobreviver
python3 -m unittest discover -s tests
python3 kit/gestor.py mapa kit/exemplo/processos.csv
python3 kit/gestor.py conferir kit/exemplo/criterios-orcamento.json kit/exemplo/resposta-convincente-errada.txt
```

Critérios (JSON): `precisa_ter`, `nao_pode_ter`, `maximo_de_palavras`, `conferir_soma`. Chave desconhecida ou arquivo sem critério é erro. A soma lê linhas `- item ... R$ 10,00` e a linha `Total: R$ 10,00`.

Código de saída: `0` passou, `1` reprovou, `2` erro de arquivo ou critério.

## O processo, do início ao fim

| # | Passo | Comando | Quem |
|---|---|---|---|
| 1 | Listar as tarefas que se repetem | copiar `kit/exemplo/processos.csv` | 🧠 você |
| 2 | Ver o que delegar | `python3 kit/gestor.py mapa minhas.csv` | ⚙️ script |
| 3 | Preencher a ficha de uma tarefa | `kit/ficha-de-processo.md` | 🧠 você |
| 4 | Escrever os critérios | copiar `criterios-orcamento.json` | 🧠 você |
| 5 | Pedir a entrega à sua IA | colar ficha e dados | 🤖 IA |
| 6 | Conferir | `python3 kit/gestor.py conferir criterios.json resposta.txt` | ⚙️ script |
| 7 | Ler o que o programa não vê e decidir | | 🧠 você |
| 8 | Anotar a falha | `python3 kit/gestor.py falha "o que" --correcao "como"` | 🧠 você |
| 9 | Comparar outra IA | `python3 kit/gestor.py troca criterios.json a.txt b.txt` | ⚙️ script |

## Licença

MIT. Grátis no [inema.club](https://inema.club).
