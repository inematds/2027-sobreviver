# Sobrevivir a 2027

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![Sobrevivir a 2027](guia/assets/banner-es.jpg)](https://inematds.github.io/2027-sobreviver/guia/es/)

## Qué es

Usar IA todos los días no te asegura el puesto en 2027. El conocimiento ya lo entrega la IA; lo que falta es saber si es verdad y si hizo lo que le pediste. Esta guía gratuita cuenta ese cambio en tres tiempos (ayer, saber; hoy, validar; mañana, delegar), trae dos fichas para verificar y para conocer cada IA, y muestra por dónde empezar a construir tus propios sistemas. No necesitas programar para empezar. Nadie puede prometer empleo, y este proyecto no lo promete.

## Guía de uso

**https://inematds.github.io/2027-sobreviver/guia/es/**

- 🎬 Video: [La IA leyó el contrato y se equivocó: cómo detectar el error antes que tu cliente](https://www.youtube.com/watch?v=Aa4Z4GyIFts) (4 min 8 s, en portugués)
- 🎬 Video: [¿Le darías la caja a la IA? Qué puedes dejar en sus manos y dónde se detiene](https://www.youtube.com/watch?v=zKXOk-sVQl8) (3 min 58 s, en portugués)

## Pídeselo a tu IA

> Lee el repositorio https://github.com/inematds/2027-sobreviver (README.es.md y la carpeta kit/es) y explícame en lenguaje sencillo para qué sirven las dos fichas. Después entrevístame, una pregunta a la vez, y completa la ficha de validación con una tarea mía. No inventes ninguna regla que yo no haya dicho.

## Cuánto cuesta

La guía y las fichas son gratis, sin cobro por uso. Solo gastas la IA que ya usas. Algunos proyectos del camino requieren una suscripción de IA o una cuenta de servicio; cada página indica lo que se necesita (consulta el precio en el sitio oficial).

## Qué incluye el kit

Este kit sirve para que verifiques lo que la IA dice y hace, y sepas cuánto puedes dejar en manos de cada una. Para ello, recibes:

- **[Ficha de validación](kit/es/ficha-de-validacao.md)**: ¿es verdad? ¿hizo lo que pedí? Una por tarea.
- **[Ficha del equipo de IA](kit/es/ficha-da-equipe-de-ia.md)**: dónde acierta cada IA, dónde se equivoca y en qué peldaño está.
- **[Ejemplo completado](kit/es/exemplo-preenchido.md)**: un caso armado, con las dos fichas.
- **El camino de los proyectos**: la lista de abajo.
- **[PLAYBOOK.md](PLAYBOOK.md)** (en portugués): el paso a paso para incorporar esto a tu rutina.

## El camino de los proyectos

| Orden | Proyecto | Qué construyes |
|---|---|---|
| 1 | [OSWork](https://inematds.github.io/oswork/) | la IA como sistema de trabajo |
| 2, uno de los dos | [Jarvis Start](https://inematds.github.io/jarvis-start/guia/) | un asistente que habla contigo, sin programar |
| 2, uno de los dos | [Jarvis v5 INTELECTO](https://inematds.github.io/jarvis-v5-intelecto/guia/) | un asistente que recibe tareas y muestra todo en un panel (Linux y suscripción) |
| 3 | [Do chat ao agente](https://inematds.github.io/do-chat-ao-agente-v72/) | la visión del camino completo, en 6 clases |
| 4 | [Filas](https://inematds.github.io/do-chat-ao-agente-filas-v72/) con [inemaccbot](https://inematds.github.io/inemaccbot/guia/) | varias tareas en espera, con tu aprobación |

Después de eso, la escalera AL indica cuánto hace la IA por sí sola: [Visão AL6](https://inematds.github.io/visao-al6/guia/) y [Controle AL6](https://inematds.github.io/controle-al6/guia/).

## Basado en

- [Entrevista de Jack Clark a Sky News](https://www.youtube.com/watch?v=4JYEDaWYfY0) (15/12/2026): 2027 "va a parecer diez veces" 2026 y la automejora recursiva es más probable en 2027. Es una predicción suya.
- [Stanford Digital Economy Lab](https://digitaleconomy.stanford.edu/news/canariesaug26/) (12/08/2026): brecha de cerca del 19% en el empleo de personas de 22 a 25 años en las ocupaciones más expuestas, frente a las menos expuestas. Entre profesionales con experiencia no hay una brecha parecida. Es descriptivo, no causal.
- [SHL](https://www.shl.com/about/news-and-events/press-releases/workers-replaced-by-ai-would-demand-higher-pay-and-greater-job-security-to-return-shl-research-finds/) (29/10/2026): lo que desearían los trabajadores reemplazados y llamados a volver.

Proyectos vecinos: [Teste dos 30 dias](https://github.com/inematds/2027-transformacao) profundiza en la pregunta "¿qué se rompería sin ti?"; [Prompt, Pasta, Terminal](https://github.com/inematds/2027-10x) enseña a pedir y organizar.

---

## Instalación técnica

No hay instalación: son archivos de texto. Para tener tu propia copia (necesitas Git):

```bash
git clone https://github.com/inematds/2027-sobreviver
ls 2027-sobreviver/kit
```

Deben aparecer tres archivos (`exemplo-preenchido.md`, `ficha-da-equipe-de-ia.md` y `ficha-de-validacao.md`, en portugués) y las carpetas `en` y `es` con las fichas traducidas.

La primera versión traía un verificador de presupuestos en Python. Se retiró porque podía aprobar una cuenta equivocada cuando el descuento venía con otro nombre.

## El proceso, de principio a fin

| # | Paso | Con qué | Quién |
|---|---|---|---|
| 1 | Encontrar el error que solo tú evitas y elegir la tarea | pedido de la guía | 🧠 tú |
| 2 | Escribir lo que piensas antes de pedir | ficha de validación | 🧠 tú |
| 3 | Pedir el borrador con fuente y fragmento | tu chat | 🤖 IA |
| 4 | Abrir la fuente: ¿es verdad? | ficha, parte 1 | 🧠 tú |
| 5 | Abrir el resultado: ¿hizo lo que pedí? | ficha, parte 2 | 🧠 tú |
| 6 | Decidir y responder por ello | ficha, parte 3 | 🧠 tú |
| 7 | Anotar el error y ajustar el peldaño | ficha del equipo de IA | 🧠 tú |
| 8 | Construir el siguiente proyecto del camino | tabla de arriba | 🧠 tú y 🤖 IA |

## Licencia

MIT. Gratis en [inema.club](https://inema.club).
