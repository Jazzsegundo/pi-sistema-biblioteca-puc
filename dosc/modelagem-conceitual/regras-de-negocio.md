Regras de negócio

RN01 — Limite de empréstimos: cada leitor poderá manter no máximo 3 empréstimos ativos simultaneamente.

RN02 — Empréstimos de títulos repetidos: um leitor não poderá manter dois empréstimos ativos do mesmo título ao mesmo tempo. Após devolver o livro, poderá realizar um novo empréstimo do mesmo título.

RN03 — Disponibilidade: um livro somente poderá ser emprestado quando houver pelo menos uma unidade disponível no acervo.

RN04 — Controle de quantidade: o sistema deverá controlar a quantidade total de exemplares e a quantidade de exemplares emprestados, permitindo identificar quantos estão disponíveis.

RN05 — Registro de empréstimo: todo empréstimo deverá registrar a data e a hora da retirada e a data prevista para devolução.

RN06 — Registro de devolução: toda devolução deverá registrar a data e a hora em que o livro foi efetivamente devolvido.

RN07 — Histórico: o sistema deverá preservar o histórico de empréstimos e devoluções dos leitores.

RN08 — Integridade dos registros: o sistema deverá impedir operações que gerem inconsistências, como empréstimos sem disponibilidade ou registros associados a leitores e livros inexistentes.

RN09 — Identificação: livros, autores, categorias e leitores deverão possuir identificadores próprios para facilitar consultas e evitar ambiguidades.

Observações: A disponibilidade dos livros será calculada considerando a quantidade total de exemplares e os empréstimos ainda não devolvidos.
O sistema será desenvolvido inicialmente para operar em terminal, utilizando Python e MySQL. Os dados utilizados durante os testes serão fictícios.
