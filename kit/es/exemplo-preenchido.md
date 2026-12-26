# Ejemplo completado (caso armado)

La persona, el contrato y los errores de abajo se inventaron para mostrar cómo se usan las fichas.

## Ficha de validación

- **Tarea:** responder a la clienta si puede cancelar el servicio
- **Lo que yo pienso, antes de pedir:** creo que hay una multa después de un tiempo
- **Lo que le pedí a la IA:** leer el contrato, escribir la respuesta, guardarla en la carpeta de la clienta y enviársela por correo electrónico (esta IA tiene acceso a la carpeta y al correo)
- **Nunca puede:** prometer una cancelación sin multa
- **Excepciones de mi negocio, y de qué ya se quejó el cliente:** ella ya se quejó de una respuesta lenta
- **Quién responde si sale mal:** yo

| Lo que afirmó la IA | Fuente que dio | ¿La abrí? | ¿El texto dice eso de verdad? |
|---|---|---|---|
| "El contrato permite cancelar sin multa" | contrato, cláusula 8 | sí | **no**: "sin multa en los primeros 7 días" |

| Lo que pedí | Dónde está el resultado | ¿Lo abrí? | ¿Está bien? |
|---|---|---|---|
| guardar la respuesta en la carpeta | carpeta de la clienta | sí | sí |
| enviar por correo electrónico | correos enviados | sí | **no**: no salió ningún mensaje |

**Decisión:** vuelve a la IA, para que ponga el plazo de 7 días en la respuesta. El correo lo envío yo mismo.

## Ficha del equipo de IA

- **IA:** la de mi chat
- **En qué es buena, en mis tareas:** escribir con amabilidad y rapidez
- **Dónde ya se equivocó:** hoy, contrato: dejó fuera el plazo; dijo que envió el correo y no lo envió
- **Lo que siempre le reviso:** plazo, precio y si el mensaje salió
- **Lo que nunca le entrego:** cancelación y devolución de dinero

| Tarea | Nivel hoy | Revisadas seguidas sin error | Próximo paso |
|---|---|---|---|
| borrador de correo electrónico | AL4 | 12 | seguir revisando por muestra |
| responder sobre el contrato | AL3 | 0 | pedir siempre el texto exacto; contrato no pasa de AL3 |
