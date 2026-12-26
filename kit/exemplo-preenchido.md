# Exemplo preenchido (caso montado)

A pessoa, o contrato e os erros abaixo foram inventados para mostrar as fichas em uso.

## Ficha de validação

- **Tarefa:** responder à cliente se ela pode cancelar o serviço
- **O que eu penso, antes de pedir:** acho que tem multa depois de um tempo
- **O que eu pedi à IA:** ler o contrato, escrever a resposta, salvar na pasta da cliente e enviar a ela por e-mail (esta IA tem acesso à pasta e ao e-mail)
- **Nunca pode:** prometer cancelamento sem multa
- **Exceções do meu negócio, e o que o cliente já reclamou:** ela já reclamou de resposta demorada
- **Quem responde se der errado:** eu

| O que a IA afirmou | Fonte que ela deu | Abri? | O trecho diz isso mesmo? |
|---|---|---|---|
| "O contrato permite cancelar sem multa" | contrato, cláusula 8 | sim | **não**: "sem multa nos primeiros 7 dias" |

| O que eu pedi | Onde está o resultado | Abri? | Está certo? |
|---|---|---|---|
| salvar a resposta na pasta | pasta da cliente | sim | sim |
| enviar por e-mail | e-mails enviados | sim | **não**: nenhuma mensagem saiu |

**Decisão:** volta para a IA, com o prazo de 7 dias na resposta. O e-mail eu mesmo envio.

## Ficha da equipe de IA

- **IA:** a do meu chat
- **Em que ela é boa, nas minhas tarefas:** escrever com educação e rapidez
- **Onde ela já errou:** hoje, contrato: deixou de fora o prazo; disse que enviou o e-mail e não enviou
- **O que eu sempre confiro nela:** prazo, valor e se a mensagem saiu
- **O que nunca entrego a ela:** cancelamento e devolução de dinheiro

| Tarefa | Degrau hoje | Conferidas em seguida sem erro | Próximo passo |
|---|---|---|---|
| rascunho de e-mail | AL4 | 12 | seguir conferindo por amostra |
| responder sobre contrato | AL3 | 0 | pedir sempre o trecho exato; contrato não passa do AL3 |
