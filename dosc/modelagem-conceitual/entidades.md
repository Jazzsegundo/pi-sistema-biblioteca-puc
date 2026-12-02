Entidades e atributos do modelo conceitual

Categoria:
id_categoria (identificador único)
nome (ex.: Ficção, Banco de Dados, História)

Autor:
id_autor (identificador único)
nome
nacionalidade (opcional/útil para histórico e filtros)

Livro:
id_livro (identificador único)
titulo
ano_publicacao
qtd_total (quantidade total de exemplares no acervo, base para calcular disponíveis conforme RN03/RN04)

Leitor:
id_leitor (identificador único)
nome
email ou telefone (contato básico para cadastro do leitor)

Empréstimo:
id_emprestimo (identificador único)
data_hora_retirada (RN05)
data_prevista_devolucao (RN05)
data_hora_devolucao (fica vazia/nula enquanto ativo; preenchida na devolução conforme RN06 e RN07)

Relacionamentos e cardinalidades (para o DER)

Categoria — Livro (1:N): Uma categoria classifica vários livros (0,N ou 1,N); cada livro pertence a uma categoria (1,1).

Livro — Autor (N:N): Um livro pode ter um ou mais autores, e um autor pode escrever um ou mais livros. (No DER conceitual, entra como relacionamento N:N; no modelo lógico, vira a tabela associativa livro_autor.)

Leitor — Empréstimo (1:N): Um leitor pode realizar vários empréstimos ao longo do tempo (0,N), respeitando o limite de até 3 ativos simultâneos (RN01); cada empréstimo pertence a um único leitor (1,1).

Livro — Empréstimo (1:N): Um livro pode constar em vários empréstimos ao longo do tempo (0,N), respeitando disponibilidade e não repetição simultânea pelo mesmo leitor (RN02/RN03); cada registro de empréstimo refere-se a um livro (1,1).
