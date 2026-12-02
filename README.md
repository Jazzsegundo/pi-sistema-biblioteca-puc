# pi-sistema-biblioteca-puc
Projeto Integrador (PI) — Sistema de Gerenciamento de Biblioteca desenvolvido com Python e MySQL - PUC GO

# Sistema de Gerenciamento de Biblioteca

Projeto Integrador (PI) desenvolvido para a
PUC - Curso de Big Data e Inteligência Artificial.

## Sobre o projeto

Desenvolvimento de um sistema de gerenciamento
de biblioteca utilizando Python e MySQL.

O sistema tem como objetivo administrar livros,
autores, usuários, categorias e empréstimos
permitindo operações de cadastro, consulta,
atualização e exclusão de informações.

## Tecnologias

- Python
- MySQL
- SQL
- Git e GitHub

## Funcionalidades

- Cadastro de livros
- Cadastro de autores
- Cadastro de usuários
- Consulta de informações
- Atualização de registros
- Exclusão de registros
- Registro de empréstimos
- Registro de devoluções

# Sistema de Gerenciamento de Biblioteca

Projeto desenvolvido para o **Projeto Integrador**, contemplando modelagem conceitual e lógica de banco de dados relacional, implementação física em MySQL e aplicação CRUD em Python via terminal.

## Estrutura do Repositório

- **Modelagem e Banco de Dados (SQL):** Script completo de criação do banco `sistema_biblioteca`, tabelas, chaves estrangeiras, povoamento inicial e consultas analíticas.
- **`python/`:** Aplicação de terminal integrada ao MySQL:
  - `requirements.txt` — Dependência do conector MySQL (`mysql-connector-python`).
  - `conexao.py` — Configuração e abertura de conexão com o banco `sistema_biblioteca`.
  - `crud.py` — Operações de cadastro, listagem com `JOIN`, atualização, empréstimo, devolução e exclusão.
  - `main.py` — Menu interativo em linha de comando.
- **`CHANGELOG.md`:** Histórico de versões e evolução do projeto.

## Modelo Relacional

O banco de dados `sistema_biblioteca` é composto por 6 tabelas normalizadas:

1. **`categoria`** — Categorias literárias dos livros.
2. **`autor`** — Autores cadastrados no acervo.
3. **`leitor`** — Usuários habilitados a realizar empréstimos.
4. **`livro`** — Títulos do acervo, ano de publicação, quantidade total e vínculo com `categoria`.
5. **`livro_autor`** — Tabela associativa que resolve o relacionamento N:N entre livros e autores.
6. **`emprestimo`** — Controle de retirada, prazo previsto e devolução de exemplares por leitor.

## Como Executar o Projeto

### 1. Banco de Dados (MySQL)
1. Abra o **MySQL Workbench** conectado ao seu servidor local.
2. Execute o script SQL do repositório para criar o banco `sistema_biblioteca`, as tabelas e os registros de teste.

### 2. Aplicação Python
1. Instale a dependência necessária:
   ```bash
   pip install -r python/requirements.txt

