Requisitos Funcionais (RF)
RF01 — Interface de menu em modo texto: O sistema deve apresentar um menu interativo no terminal permitindo navegar entre as operações de cadastro, consulta, atualização, exclusão, empréstimo, devolução, histórico e encerramento da aplicação.

RF02 — Gerenciamento de Categorias (CRUD): O sistema deve permitir cadastrar, consultar, atualizar e excluir categorias de livros.

RF03 — Gerenciamento de Autores (CRUD): O sistema deve permitir cadastrar, consultar, atualizar e excluir autores.

RF04 — Gerenciamento de Livros (CRUD): O sistema deve permitir cadastrar, consultar (com filtros por título, autor ou categoria), atualizar e excluir livros, mantendo o controle da quantidade total de exemplares.

RF05 — Gerenciamento de Leitores (CRUD): O sistema deve permitir cadastrar, consultar, atualizar e excluir leitores no sistema.

RF06 — Registro de Empréstimo: O sistema deve permitir registrar o empréstimo de um livro para um leitor, gravando data/hora de retirada e data prevista de devolução, validando automaticamente.
se existe pelo menos 1 exemplar disponível no acervo (RN03/RN04);
se o leitor possui menos de 3 empréstimos ativos simultâneos (RN01);
se o leitor já não possui empréstimo ativo do mesmo título (RN02).

RF07 — Registro de Devolução: O sistema deve permitir registrar a devolução de um empréstimo ativo a partir de seu identificador (ou busca por leitor/livro), gravando a data e a hora efetiva da devolução e liberando a disponibilidade do exemplar (RN06).

RF08 — Consulta de Disponibilidade e Histórico: O sistema deve exibir a quantidade de exemplares totais, emprestados e disponíveis de cada livro, além de permitir consultar o histórico completo de empréstimos e devoluções por leitor ou por obra (RN04/RN07).

Requisitos Não Funcionais (RNF)
RNF01 — Persistência em SGBD Relacional: Todos os dados devem ser armazenados e consultados diretamente em um banco de dados MySQL, sem depender de estruturas voláteis apenas em memória.

RNF02 — Linguagem e Interface: A aplicação deve ser desenvolvida em Python e operar via interface em modo texto (CLI/terminal).

RNF03 — Integridade e Consistência: O banco de dados e a aplicação devem garantir integridade referencial por meio de chaves primárias, chaves estrangeiras e restrições de domínio, impedindo registros órfãos ou inconsistentes (RN08/RN09).

RNF04 — Massa de Dados para Testes: O banco deve contar com um script de carga inicial contendo dados fictícios para validação das operações e consultas.
