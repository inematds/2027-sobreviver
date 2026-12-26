# Gestor de IA 2027

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![Gestor de IA 2027](guia/assets/banner-es.jpg)](https://inematds.github.io/2027-sobreviver/guia/es/)

## Qué es

Un kit gratuito para quien ya usa IA en el trabajo y quiere dejar de limitarse a pedir y aceptar. Escribes qué significa "terminado" en una tarea que se repite, revisas la entrega antes de enviarla, anotas cada fallo y comparas otra IA con los mismos criterios. Incluye un ejemplo de presupuesto que suena bien y tiene la suma mal. Necesita Python 3; las tres decisiones también funcionan en papel.

## Guía de uso

**https://inematds.github.io/2027-sobreviver/guia/es/**

## Pídeselo a tu IA

> Lee el repositorio https://github.com/inematds/2027-sobreviver (README y PLAYBOOK.md) y explícame en lenguaje sencillo qué hace el kit y qué no hace. No instales ni cambies nada antes de que yo te diga que sí. Cuando te diga que sí: descárgalo en una carpeta mía, ejecuta las pruebas y los dos ejemplos, y después ayúdame a rellenar la ficha de una tarea mía, sin inventar reglas.

## Cuánto cuesta

La guía y el kit son gratis. Mapear, revisar, anotar y comparar se ejecutan en tu computadora, sin IA y sin cobro por uso. Solo se consume IA cuando le pides a una IA que escriba o explique, dentro del plan que ya tienes (consulta el precio en el sitio oficial).

## Qué incluye el kit

Este kit sirve para que pases de ser quien acepta la respuesta a ser quien decide si puede salir. Para eso, recibes:

**Qué hace el programa**
- **Mapa de tareas** (`gestor.py mapa`): ordena por horas e indica cuánta revisión pide cada una.
- **Revisor** (`gestor.py conferir`): aprueba o rechaza la entrega según tus criterios.
- **Diario de fallos** (`gestor.py falha`): guarda el error y la corrección, con fecha.
- **Comparación entre IA** (`gestor.py troca`): mide varias respuestas con la misma vara.

**Qué viene incluido**
- **[Ficha de proceso](kit/ficha-de-processo.md)**: una página por tarea, con la petición para la IA.
- **[Ejemplo de presupuesto](kit/exemplo/)**: tareas, criterios, una respuesta correcta y otra convincente pero equivocada.
- **Pruebas** (`tests/`) y **[PLAYBOOK.md](PLAYBOOK.md)**.

## Basado en

- [Entrevista de Jack Clark en Sky News](https://www.youtube.com/watch?v=4JYEDaWYfY0) (15/12/2026): 2027 "va a parecer diez veces" 2026 y la automejora recursiva es más probable en 2027. Es su predicción.
- [Stanford Digital Economy Lab](https://digitaleconomy.stanford.edu/news/canariesaug26/) (12/08/2026): un rezago de cerca del 19% en el empleo de personas de 22 a 25 años en las ocupaciones más expuestas, frente a las menos expuestas. Entre profesionales con experiencia no hay un rezago parecido. Es descriptivo, no causal.
- [SHL](https://www.shl.com/about/news-and-events/press-releases/workers-replaced-by-ai-would-demand-higher-pay-and-greater-job-security-to-return-shl-research-finds/) (29/10/2026): lo que desearían los trabajadores reemplazados a quienes se les pidiera volver.

Proyecto vecino: [Prompt, Pasta, Terminal](https://github.com/inematds/2027-10x) enseña a pedir y organizar; este enseña a decidir si el resultado puede salir.

---

## Instalación técnica

Python 3, solo biblioteca estándar. Sin red y sin clave de API.

```bash
git clone https://github.com/inematds/2027-sobreviver
cd 2027-sobreviver
python3 -m unittest discover -s tests
python3 kit/gestor.py mapa kit/exemplo/processos.csv
python3 kit/gestor.py conferir kit/exemplo/criterios-orcamento.json kit/exemplo/resposta-convincente-errada.txt
```

Criterios (JSON): `precisa_ter`, `nao_pode_ter`, `maximo_de_palavras`, `conferir_soma`. Una clave desconocida o un archivo sin criterios es un error. La suma lee líneas `- item ... R$ 10,00` y la línea `Total: R$ 10,00`.

Código de salida: `0` aprobado, `1` rechazado, `2` error de archivo o de criterio.

## El proceso, de principio a fin

| # | Paso | Comando | Quién |
|---|---|---|---|
| 1 | Hacer una lista de las tareas que se repiten | copiar `kit/exemplo/processos.csv` | 🧠 tú |
| 2 | Ver qué delegar | `python3 kit/gestor.py mapa minhas.csv` | ⚙️ script |
| 3 | Rellenar la ficha de una tarea | `kit/ficha-de-processo.md` | 🧠 tú |
| 4 | Escribir los criterios | copiar `criterios-orcamento.json` | 🧠 tú |
| 5 | Pedir la entrega a tu IA | pegar la ficha y los datos | 🤖 IA |
| 6 | Revisar | `python3 kit/gestor.py conferir criterios.json resposta.txt` | ⚙️ script |
| 7 | Leer lo que el programa no ve y decidir | | 🧠 tú |
| 8 | Anotar el fallo | `python3 kit/gestor.py falha "o que" --correcao "como"` | 🧠 tú |
| 9 | Comparar otra IA | `python3 kit/gestor.py troca criterios.json a.txt b.txt` | ⚙️ script |

## Licencia

MIT. Gratis en [inema.club](https://inema.club).
