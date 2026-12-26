# Gestor de IA 2027

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![Gestor de IA 2027](guia/assets/banner-en.jpg)](https://inematds.github.io/2027-sobreviver/guia/en/)

## What it is

A free kit for people who already use AI at work and want to stop just asking and accepting. You write down what "done" means for a recurring task, check the deliverable before sending it, log each failure, and compare another AI against the same criteria. It comes with an example of a quote that sounds good and has the wrong total. It requires Python 3; the three decisions also work on paper.

## User guide

**https://inematds.github.io/2027-sobreviver/guia/en/**

## Ask your AI

> Read the repository https://github.com/inematds/2027-sobreviver (README and PLAYBOOK.md) and explain to me in plain language what the kit does and what it does not do. Do not install or change anything before I say yes. Once I say yes: download it into a folder of mine, run the tests and both examples, and then help me fill out the sheet for one of my tasks, without making up any rules.

## How much it costs

The guide and the kit are free. Mapping, checking, logging, and comparing run on your computer, with no AI and no usage fees. AI is only used when you ask an AI to write or explain something, on the plan you already have (check the price on the official website).

## What's in the kit

This kit is meant to take you from being someone who accepts the answer to being someone who decides whether it can go out. For that, you get:

**What the program does**
- **Task map** (`gestor.py mapa`): sorts by hours and says how much checking each task needs.
- **Checker** (`gestor.py conferir`): passes or fails the deliverable based on your criteria.
- **Failure log** (`gestor.py falha`): saves the error and the fix, with the date.
- **AI comparison** (`gestor.py troca`): measures several answers against the same yardstick.

**What comes with it**
- **[Process sheet](kit/ficha-de-processo.md)**: one page per task, with the request for the AI.
- **[Quote example](kit/exemplo/)**: tasks, criteria, one correct answer and one that is convincing but wrong.
- **Tests** (`tests/`) and **[PLAYBOOK.md](PLAYBOOK.md)**.

## Based on

- [Jack Clark's interview with Sky News](https://www.youtube.com/watch?v=4JYEDaWYfY0) (December 15, 2026): 2027 "will feel like ten times" 2026, and recursive self-improvement is more likely in 2027. This is his prediction.
- [Stanford Digital Economy Lab](https://digitaleconomy.stanford.edu/news/canariesaug26/) (August 12, 2026): a gap of about 19% in employment among 22- to 25-year-olds in the most exposed occupations, compared with the least exposed. No comparable gap among experienced workers. Descriptive, not causal.
- [SHL](https://www.shl.com/about/news-and-events/press-releases/workers-replaced-by-ai-would-demand-higher-pay-and-greater-job-security-to-return-shl-research-finds/) (October 29, 2026): what workers who were replaced and then asked to return would want.

Neighboring project: [Prompt, Pasta, Terminal](https://github.com/inematds/2027-10x) teaches how to ask and organize; this one teaches how to decide whether the result can go out.

---

## Technical installation

Python 3, standard library only. No network and no API key.

```bash
git clone https://github.com/inematds/2027-sobreviver
cd 2027-sobreviver
python3 -m unittest discover -s tests
python3 kit/gestor.py mapa kit/exemplo/processos.csv
python3 kit/gestor.py conferir kit/exemplo/criterios-orcamento.json kit/exemplo/resposta-convincente-errada.txt
```

Criteria (JSON): `precisa_ter`, `nao_pode_ter`, `maximo_de_palavras`, `conferir_soma`. An unknown key or a file with no criteria is an error. The sum check reads lines like `- item ... R$ 10,00` and the line `Total: R$ 10,00`.

Exit code: `0` passed, `1` failed, `2` file or criteria error.

## The process, from start to finish

| # | Step | Command | Who |
|---|---|---|---|
| 1 | List the recurring tasks | copy `kit/exemplo/processos.csv` | 🧠 you |
| 2 | See what to delegate | `python3 kit/gestor.py mapa minhas.csv` | ⚙️ script |
| 3 | Fill out the sheet for one task | `kit/ficha-de-processo.md` | 🧠 you |
| 4 | Write the criteria | copy `criterios-orcamento.json` | 🧠 you |
| 5 | Ask your AI for the deliverable | paste the sheet and data | 🤖 AI |
| 6 | Check | `python3 kit/gestor.py conferir criterios.json resposta.txt` | ⚙️ script |
| 7 | Read what the program doesn't see and decide | | 🧠 you |
| 8 | Log the failure | `python3 kit/gestor.py falha "o que" --correcao "como"` | 🧠 you |
| 9 | Compare another AI | `python3 kit/gestor.py troca criterios.json a.txt b.txt` | ⚙️ script |

## License

MIT. Free at [inema.club](https://inema.club).
