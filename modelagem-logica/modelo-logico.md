Esquema Relacional (Tabelas e Chaves)

CATEGORIA(`id_categoria` **PK**, `nome`)

AUTOR (`id_autor` **PK**, `nome`)

LIVRO (`id_livro` **PK**, `titulo`, `ano_publicacao`, `qtd_total`, `id_categoria` **FK** → `CATEGORIA.id_categoria`)

LIVRO_AUTOR (`id_livro` **PK, FK** → `LIVRO.id_livro`, `id_autor` **PK, FK** → `AUTOR.id_autor`)

LEITOR (`id_leitor` **PK**, `nome`, `telefone`)

EMPRESTIMO (`id_emprestimo` **PK**, `id_leitor` **FK** → `LEITOR.id_leitor`, `id_livro` **FK** → `LIVRO.id_livro`, `data_hora_retirada`, `data_prevista_devolucao`, `data_hora_devolucao`)

Decisões de Modelagem e Normalização

* **Resolução do relacionamento `N:N`:** O relacionamento muitos-para-muitos entre `LIVRO` e `AUTOR` foi convertido na tabela associativa `LIVRO_AUTOR`, com chave primária composta (`id_livro`, `id_autor`).
* 
* **Relacionamentos `1:N`:** As chaves estrangeiras foram posicionadas no lado `N` (`id_categoria` em `LIVRO`; `id_leitor` e `id_livro` em `EMPRESTIMO`).

* **Normalização (até 3FN):** Todos os atributos são atômicos (1FN), dependem integralmente da chave primária de suas respectivas tabelas (2FN) e não possuem dependências transitivas entre atributos não-chave (3FN).
