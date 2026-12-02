
-- ==========================================================
-- SISTEMA DE BIBLIOTECA - MODELAGEM FÍSICA E CONSULTAS
-- ==========================================================

DROP DATABASE IF EXISTS sistema_biblioteca;
CREATE DATABASE sistema_biblioteca;
USE sistema_biblioteca;

-- ----------------------------------------------------------
-- 1. CRIAÇÃO DAS TABELAS (DDL)
-- ----------------------------------------------------------

CREATE TABLE categoria (
    id_categoria INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(50) NOT NULL
);

CREATE TABLE autor (
    id_autor INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(50) NOT NULL
);

CREATE TABLE leitor (
    id_leitor INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(50) NOT NULL,
    telefone VARCHAR(20)
);

CREATE TABLE livro (
    id_livro INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(80) NOT NULL,
    ano_publicacao INT,
    qtd_total INT NOT NULL,
    id_categoria INT,
    FOREIGN KEY (id_categoria) REFERENCES categoria(id_categoria)
);

CREATE TABLE livro_autor (
    id_livro INT,
    id_autor INT,
    PRIMARY KEY (id_livro, id_autor),
    FOREIGN KEY (id_livro) REFERENCES livro(id_livro),
    FOREIGN KEY (id_autor) REFERENCES autor(id_autor)
);

CREATE TABLE emprestimo (
    id_emprestimo INT AUTO_INCREMENT PRIMARY KEY,
    id_leitor INT NOT NULL,
    id_livro INT NOT NULL,
    data_hora_retirada DATETIME NOT NULL,
    data_prevista_devolucao DATE NOT NULL,
    data_hora_devolucao DATETIME NULL,
    FOREIGN KEY (id_leitor) REFERENCES leitor(id_leitor),
    FOREIGN KEY (id_livro) REFERENCES livro(id_livro)
);

-- ----------------------------------------------------------
-- 2. INSERÇÃO DE DADOS DE EXEMPLO (DML - INSERT)
-- ----------------------------------------------------------

INSERT INTO categoria (nome) VALUES
    ('Ficção Científica'),
    ('Fantasia'),
    ('Programação'),
    ('Terror'),
    ('História');

INSERT INTO autor (nome) VALUES
    ('Isaac Asimov'),
    ('J.R.R. Tolkien'),
    ('Robert C. Martin'),
    ('Stephen King'),
    ('Yuval Noah Harari');

INSERT INTO leitor (nome, telefone) VALUES
    ('João Silva', '62999998888'),
    ('Maria Oliveira', '62998887777'),
    ('Carlos Souza', '62991112222'),
    ('Ana Paula', '62995554444'),
    ('Lucas Mendes', '62994443333');

INSERT INTO livro (titulo, ano_publicacao, qtd_total, id_categoria) VALUES
    ('Eu, Robô', 1950, 3, 1),
    ('O Senhor dos Anéis: A Sociedade do Anel', 1954, 4, 2),
    ('Código Limpo', 2008, 2, 3),
    ('O Iluminado', 1977, 2, 4),
    ('Sapiens', 2011, 5, 5);

INSERT INTO livro_autor (id_livro, id_autor) VALUES
    (1, 1),
    (2, 2),
    (3, 3),
    (4, 4),
    (5, 5),
    (1, 2); -- Exemplo de relacionamento N:N (livro com mais de um autor)

INSERT INTO emprestimo (id_leitor, id_livro, data_hora_retirada, data_prevista_devolucao, data_hora_devolucao) VALUES
    (1, 1, '2026-12-02 19:00:00', '2026-12-16', NULL),
    (2, 2, '2026-12-01 10:30:00', '2026-12-15', NULL),
    (3, 3, '2026-11-20 14:15:00', '2026-12-04', '2026-12-01 16:00:00'),
    (4, 4, '2026-11-10 09:00:00', '2026-11-24', NULL),
    (5, 5, '2026-11-28 17:40:00', '2026-12-12', NULL);

-- ----------------------------------------------------------
-- 3. CONSULTAS PARA CONFERÊNCIA E APRESENTAÇÃO (SELECT)
-- ----------------------------------------------------------

-- A) Catálogo completo (Livro + Categoria + Autor)
SELECT
    l.id_livro,
    l.titulo,
    l.ano_publicacao,
    c.nome AS categoria,
    a.nome AS autor,
    l.qtd_total
FROM livro l
INNER JOIN categoria c ON l.id_categoria = c.id_categoria
INNER JOIN livro_autor la ON l.id_livro = la.id_livro
INNER JOIN autor a ON la.id_autor = a.id_autor
ORDER BY l.id_livro;

-- B) Histórico geral de empréstimos com status
SELECT
    e.id_emprestimo,
    le.nome AS leitor,
    l.titulo AS livro,
    e.data_hora_retirada,
    e.data_prevista_devolucao,
    e.data_hora_devolucao,
    CASE
        WHEN e.data_hora_devolucao IS NULL AND e.data_prevista_devolucao < CURDATE() THEN 'Atrasado'
        WHEN e.data_hora_devolucao IS NULL THEN 'Em aberto'
        ELSE 'Devolvido'
    END AS status_emprestimo
FROM emprestimo e
INNER JOIN leitor le ON e.id_leitor = le.id_leitor
INNER JOIN livro l ON e.id_livro = l.id_livro
ORDER BY e.id_emprestimo;

-- C) Empréstimos pendentes (ainda não devolvidos)
SELECT
    e.id_emprestimo,
    le.nome AS leitor,
    l.titulo AS livro,
    e.data_prevista_devolucao
FROM emprestimo e
INNER JOIN leitor le ON e.id_leitor = le.id_leitor
INNER JOIN livro l ON e.id_livro = l.id_livro
WHERE e.data_hora_devolucao IS NULL
ORDER BY e.data_prevista_devolucao ASC;

-- D) Total de empréstimos por leitor
SELECT
    le.nome AS leitor,
    COUNT(e.id_emprestimo) AS total_emprestimos
FROM leitor le
LEFT JOIN emprestimo e ON le.id_leitor = e.id_leitor
GROUP BY le.id_leitor, le.nome
ORDER BY total_emprestimos DESC;

-- E) Total de títulos e exemplares por categoria
SELECT
    c.nome AS categoria,
    COUNT(l.id_livro) AS qtd_titulos,
    COALESCE(SUM(l.qtd_total), 0) AS soma_exemplares
FROM categoria c
LEFT JOIN livro l ON c.id_categoria = l.id_categoria
GROUP BY c.id_categoria, c.nome;
