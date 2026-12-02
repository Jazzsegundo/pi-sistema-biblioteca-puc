from datetime import datetime, timedelta
from mysql.connector import Error
from conexao import conectar


# ==========================================================
# LISTAGENS E CONSULTAS (READ)
# ==========================================================

def listar_catalogo():
    conn = conectar()
    if not conn:
        return
    try:
        cursor = conn.cursor(dictionary=True)
        sql = """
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
            ORDER BY l.id_livro, a.nome
        """
        cursor.execute(sql)
        linhas = cursor.fetchall()

        print("\n--- CATÁLOGO DE LIVROS ---")
        if not linhas:
            print("Nenhum livro encontrado.")
            return

        for linha in linhas:
            print(
                f"[{linha['id_livro']}] {linha['titulo']} ({linha['ano_publicacao']}) | "
                f"Categoria: {linha['categoria']} | Autor: {linha['autor']} | "
                f"Exemplares: {linha['qtd_total']}"
            )
    except Error as erro:
        print(f"Erro ao listar catálogo: {erro}")
    finally:
        cursor.close()
        conn.close()


def listar_emprestimos():
    conn = conectar()
    if not conn:
        return
    try:
        cursor = conn.cursor(dictionary=True)
        sql = """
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
            ORDER BY e.id_emprestimo
        """
        cursor.execute(sql)
        linhas = cursor.fetchall()

        print("\n--- HISTÓRICO DE EMPRÉSTIMOS ---")
        if not linhas:
            print("Nenhum empréstimo registrado.")
            return

        for linha in linhas:
            print(
                f"#{linha['id_emprestimo']} | Leitor: {linha['leitor']} | "
                f"Livro: {linha['livro']} | Retirada: {linha['data_hora_retirada']} | "
                f"Prevista: {linha['data_prevista_devolucao']} | Status: {linha['status_emprestimo']}"
            )
    except Error as erro:
        print(f"Erro ao listar empréstimos: {erro}")
    finally:
        cursor.close()
        conn.close()


# ==========================================================
# CADASTROS (CREATE)
# ==========================================================

def cadastrar_leitor(nome, telefone):
    conn = conectar()
    if not conn:
        return
    try:
        cursor = conn.cursor()
        sql = "INSERT INTO leitor (nome, telefone) VALUES (%s, %s)"
        cursor.execute(sql, (nome, telefone))
        conn.commit()
        print(f"Leitor '{nome}' cadastrado com sucesso! (ID: {cursor.lastrowid})")
    except Error as erro:
        conn.rollback()
        print(f"Erro ao cadastrar leitor: {erro}")
    finally:
        cursor.close()
        conn.close()


def cadastrar_livro(titulo, ano_publicacao, qtd_total, id_categoria, id_autor):
    conn = conectar()
    if not conn:
        return
    try:
        cursor = conn.cursor()
        sql_livro = """
            INSERT INTO livro (titulo, ano_publicacao, qtd_total, id_categoria)
            VALUES (%s, %s, %s, %s)
        """
        cursor.execute(sql_livro, (titulo, ano_publicacao, qtd_total, id_categoria))
        id_livro = cursor.lastrowid

        sql_autor = "INSERT INTO livro_autor (id_livro, id_autor) VALUES (%s, %s)"
        cursor.execute(sql_autor, (id_livro, id_autor))

        conn.commit()
        print(f"Livro '{titulo}' cadastrado e vinculado ao autor com sucesso! (ID: {id_livro})")
    except Error as erro:
        conn.rollback()
        print(f"Erro ao cadastrar livro: {erro}")
    finally:
        cursor.close()
        conn.close()


# ==========================================================
# ATUALIZAÇÃO E EMPRÉSTIMOS (UPDATE / CREATE)
# ==========================================================

def atualizar_quantidade_livro(id_livro, nova_qtd):
    conn = conectar()
    if not conn:
        return
    try:
        cursor = conn.cursor()
        sql = "UPDATE livro SET qtd_total = %s WHERE id_livro = %s"
        cursor.execute(sql, (nova_qtd, id_livro))
        conn.commit()
        if cursor.rowcount > 0:
            print(f"Quantidade do livro ID {id_livro} atualizada para {nova_qtd}.")
        else:
            print("Nenhum livro encontrado com esse ID.")
    except Error as erro:
        conn.rollback()
        print(f"Erro ao atualizar quantidade: {erro}")
    finally:
        cursor.close()
        conn.close()


def registrar_emprestimo(id_leitor, id_livro, dias_prazo=14):
    conn = conectar()
    if not conn:
        return
    try:
        cursor = conn.cursor(dictionary=True)

        # Verifica se o livro existe e tem exemplares
        cursor.execute("SELECT titulo, qtd_total FROM livro WHERE id_livro = %s", (id_livro,))
        livro = cursor.fetchone()
        if not livro:
            print("Livro não encontrado.")
            return

        # Conta quantos empréstimos desse livro ainda estão em aberto
        cursor.execute(
            "SELECT COUNT(*) AS emprestados FROM emprestimo WHERE id_livro = %s AND data_hora_devolucao IS NULL",
            (id_livro,)
        )
        em_aberto = cursor.fetchone()["emprestados"]
        disponiveis = livro["qtd_total"] - em_aberto

        if disponiveis <= 0:
            print(f"Não há exemplares disponíveis no momento para '{livro['titulo']}'.")
            return

        agora = datetime.now()
        data_retirada = agora.strftime("%Y-%m-%d %H:%M:%S")
        data_prevista = (agora + timedelta(days=dias_prazo)).strftime("%Y-%m-%d")

        sql = """
            INSERT INTO emprestimo
                (id_leitor, id_livro, data_hora_retirada, data_prevista_devolucao, data_hora_devolucao)
            VALUES (%s, %s, %s, %s, NULL)
        """
        cursor.execute(sql, (id_leitor, id_livro, data_retirada, data_prevista))
        conn.commit()
        print(
            f"Empréstimo registrado para '{livro['titulo']}'! "
            f"Devolução prevista: {data_prevista} (ID Empréstimo: {cursor.lastrowid})"
        )
    except Error as erro:
        conn.rollback()
        print(f"Erro ao registrar empréstimo: {erro}")
    finally:
        cursor.close()
        conn.close()


def registrar_devolucao(id_emprestimo):
    conn = conectar()
    if not conn:
        return
    try:
        cursor = conn.cursor()
        agora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        sql = """
            UPDATE emprestimo
            SET data_hora_devolucao = %s
            WHERE id_emprestimo = %s AND data_hora_devolucao IS NULL
        """
        cursor.execute(sql, (agora, id_emprestimo))
        conn.commit()
        if cursor.rowcount > 0:
            print(f"Devolução do empréstimo #{id_emprestimo} registrada com sucesso!")
        else:
            print("Empréstimo não encontrado ou já devolvido.")
    except Error as erro:
        conn.rollback()
        print(f"Erro ao registrar devolução: {erro}")
    finally:
        cursor.close()
        conn.close()


# ==========================================================
# EXCLUSÃO (DELETE)
# ==========================================================

def excluir_leitor(id_leitor):
    conn = conectar()
    if not conn:
        return
    try:
        cursor = conn.cursor()
        sql = "DELETE FROM leitor WHERE id_leitor = %s"
        cursor.execute(sql, (id_leitor,))
        conn.commit()
        if cursor.rowcount > 0:
            print(f"Leitor ID {id_leitor} excluído com sucesso.")
        else:
            print("Nenhum leitor encontrado com esse ID.")
    except Error as erro:
        conn.rollback()
        print(f"Não foi possível excluir o leitor (verifique se há empréstimos vinculados): {erro}")
    finally:
        cursor.close()
        conn.close()
