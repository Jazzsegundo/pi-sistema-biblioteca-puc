Requisitos Funcionais (RF)

RF01 — Menu Interativo (CLI):** O sistema deve exibir um menu em modo texto permitindo navegar entre as operações de cadastro, consulta, atualização, exclusão, empréstimo, devolução, histórico e encerramento.

RF02 — Gerenciamento de Categorias (CRUD):** O sistema deve permitir cadastrar, consultar, atualizar e excluir categorias de livros.

RF03 — Gerenciamento de Autores (CRUD):** O sistema deve permitir cadastrar, consultar, atualizar e excluir autores.

RF04 — Gerenciamento de Livros (CRUD):** O sistema deve permitir cadastrar, consultar (com filtros por título, autor ou categoria), atualizar e excluir livros, mantendo o controle da quantidade total de exemplares.

RF05 — Gerenciamento de Leitores (CRUD):** O sistema deve permitir cadastrar, consultar, atualizar e excluir leitores cadastrados.

RF06 — Registro de Empréstimo:** O sistema deve registrar o empréstimo de um livro para um leitor, gravando data/hora de retirada e data prevista de devolução, validando:
  - disponibilidade de pelo menos 1 exemplar no acervo (RN03/RN04);
  - limite máximo de 3 empréstimos ativos simultâneos por leitor (RN01);
  - proibição de empréstimo ativo duplicado do mesmo título pelo mesmo leitor (RN02).
RF07 — Registro de Devolução:** O sistema deve registrar a devolução de um empréstimo ativo, gravando a data e a hora efetiva da devolução e liberando a disponibilidade do exemplar (RN06).

RF08 — Consulta de Disponibilidade e Histórico:** O sistema deve apresentar a quantidade de exemplares totais, emprestados e disponíveis de cada obra, além de consultar o histórico completo de empréstimos e devoluções por leitor ou livro (RN04/RN07).

Requisitos Não Funcionais (RNF)

RNF01 — SGBD Relacional:** Os dados devem ser persistidos diretamente em banco de dados **MySQL**, sem depender apenas de memória volátil.

RNF02 — Linguagem e Interface:** A aplicação deve ser desenvolvida em **Python** e operar via interface em modo texto (terminal).

RNF03 — Integridade Referencial:** O sistema deve garantir consistência por meio de chaves primárias, chaves estrangeiras e restrições de domínio (RN08/RN09).

RNF04 — Dados de Teste:** O banco deve conter um script de inserção com dados fictícios para validação das funcionalidades.
