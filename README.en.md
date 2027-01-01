# Surviving 2027

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![Surviving 2027](guia/assets/banner-en.jpg)](https://inematds.github.io/2027-sobreviver/guia/en/)

## What it is

Using AI every day doesn't guarantee your job in 2027. AI already delivers the knowledge; what's missing is knowing whether it's true and whether it did what you asked. This free guide tells the story of that shift in three stages (yesterday, knowing; today, validating; tomorrow, delegating), provides two worksheets for checking AI and getting to know each one, and shows where to start building your own systems. You don't need to know how to code to get started. No one can promise you a job, and this project doesn't.

## User guide

**https://inematds.github.io/2027-sobreviver/guia/en/**

- 🎬 Video: [The AI Read the Contract and Got It Wrong: How to Find the Error Before Your Client Does](https://www.youtube.com/watch?v=Aa4Z4GyIFts) (4 min 8 s, in Portuguese)
- 🎬 Video: [Would You Hand Your Company's Cash to AI? What You Can Leave to It, and Where It Stops](https://www.youtube.com/watch?v=zKXOk-sVQl8) (3 min 58 s, in Portuguese)

## Ask your AI

> Read the repository https://github.com/inematds/2027-sobreviver (the README and the kit folder) and explain to me in plain language what the two worksheets are for. Then interview me, one question at a time, and fill in the validation worksheet with one of my tasks. Don't make up any rule I didn't state.

## How much it costs

The guide and the worksheets are free, with no usage fees. The kit runs on the AI you already have, free plan included, and counts toward that plan's limits. Some projects on the path require an AI subscription or a service account; each page says what you need (check the price on the official website).

## What's in the kit

This kit helps you check what AI says and does, and know how much you can leave to each one. You get:

- **[Validation worksheet](kit/en/ficha-de-validacao.md)**: is it true? did it do what I asked? One per task.
- **[AI team worksheet](kit/en/ficha-da-equipe-de-ia.md)**: where each AI gets it right, where it gets it wrong, and which step it's on.
- **[Filled-in example](kit/en/exemplo-preenchido.md)**: a worked case, with both worksheets.
- **The project path**: the list below.
- **[PLAYBOOK.md](PLAYBOOK.md)** (in Portuguese): the step-by-step for making this part of your routine.

## The project path

| Order | Project | What you build |
|---|---|---|
| 1 | [OSWork](https://inematds.github.io/oswork/) | AI as a work system |
| 2, one of the two | [Jarvis Start](https://inematds.github.io/jarvis-start/guia/) | an assistant that talks to you, no coding required |
| 2, one of the two | [Jarvis v5 INTELECTO](https://inematds.github.io/jarvis-v5-intelecto/guia/) | an assistant that takes tasks and shows everything on a dashboard (Linux and subscription) |
| 3 | [Do chat ao agente](https://inematds.github.io/do-chat-ao-agente-v72/) | the view of the whole path, in 6 lessons |
| 4 | [Filas](https://inematds.github.io/do-chat-ao-agente-filas-v72/) with [inemaccbot](https://inematds.github.io/inemaccbot/guia/) | several tasks waiting in line, with your approval |

After that, the AL ladder tells how much AI does on its own: [Visão AL6](https://inematds.github.io/visao-al6/guia/) and [Controle AL6](https://inematds.github.io/controle-al6/guia/).

## Based on

- [Jack Clark's interview with Sky News](https://www.youtube.com/watch?v=4JYEDaWYfY0) (December 15, 2026): 2027 "is going to feel ten times" 2026, and recursive self-improvement is more likely in 2027. This is his prediction.
- [Stanford Digital Economy Lab](https://digitaleconomy.stanford.edu/news/canariesaug26/) (August 12, 2026): a gap of about 19% in employment for 22- to 25-year-olds in the most exposed occupations, compared with the least exposed ones. There is no similar gap among experienced professionals. Descriptive, not causal.
- [SHL](https://www.shl.com/about/news-and-events/press-releases/workers-replaced-by-ai-would-demand-higher-pay-and-greater-job-security-to-return-shl-research-finds/) (October 29, 2026): what workers who were replaced and then called back would want.

Neighboring projects: [Teste dos 30 dias](https://github.com/inematds/2027-transformacao) digs into the question "what would break without you?"; [Prompt, Pasta, Terminal](https://github.com/inematds/2027-10x) teaches how to ask and organize.

---

## Technical installation

There's nothing to install: these are text files. To get your own copy (requires Git):

```bash
git clone https://github.com/inematds/2027-sobreviver
ls 2027-sobreviver/kit
```

You should see three files (`exemplo-preenchido.md`, `ficha-da-equipe-de-ia.md`, and `ficha-de-validacao.md`, in Portuguese) and the `en` and `es` folders with the translated sheets.

The first version included a budget checker in Python. It was removed because it could approve a wrong calculation when the discount appeared under a different name.

## The process, from start to finish

| # | Step | With what | Who |
|---|---|---|---|
| 1 | Find the mistake only you prevent and choose the task | the guide's prompt | 🧠 you |
| 2 | Write down what you think before asking | validation worksheet | 🧠 you |
| 3 | Ask for the draft with source and excerpt | your chat | 🤖 AI |
| 4 | Open the source: is it true? | worksheet, part 1 | 🧠 you |
| 5 | Open the result: did it do what I asked? | worksheet, part 2 | 🧠 you |
| 6 | Decide and answer for it | worksheet, part 3 | 🧠 you |
| 7 | Note the mistake and adjust the step | AI team worksheet | 🧠 you |
| 8 | Build the next project on the path | table above | 🧠 you and 🤖 AI |

## License

MIT. Free at [inema.club](https://inema.club).
