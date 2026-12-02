from crud import (
    atualizar_quantidade_livro,
    cadastrar_leitor,
    cadastrar_livro,
    excluir_leitor,
    listar_catalogo,
    listar_emprestimos,
    registrar_devolucao,
    registrar_emprestimo,
)


def ler_inteiro(mensagem):
    while True:
        valor = input(mensagem).strip()
        try:
            return int(valor)
        except ValueError:
            print("Digite apenas um número inteiro válido.")


def exibir_menu():
    print("\n==========================================")
    print("       SISTEMA DE BIBLIOTECA - MENU       ")
    print("==========================================")
    print("1 - Listar catálogo de livros")
    print("2 - Listar empréstimos")
    print("3 - Cadastrar leitor")
    print("4 - Cadastrar livro")
    print("5 - Atualizar quantidade de exemplares")
    print("6 - Registrar empréstimo")
    print("7 - Registrar devolução")
    print("8 - Excluir leitor")
    print("0 - Sair")
    print("==========================================")


def main():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            listar_catalogo()

        elif opcao == "2":
            listar_emprestimos()

        elif opcao == "3":
            nome = input("Nome do leitor: ").strip()
            telefone = input("Telefone do leitor: ").strip()
            if nome:
                cadastrar_leitor(nome, telefone)
            else:
                print("O nome do leitor é obrigatório.")

        elif opcao == "4":
            titulo = input("Título do livro: ").strip()
            ano = ler_inteiro("Ano de publicação: ")
            qtd = ler_inteiro("Quantidade total de exemplares: ")
            id_categoria = ler_inteiro("ID da categoria: ")
            id_autor = ler_inteiro("ID do autor: ")
            if titulo:
                cadastrar_livro(titulo, ano, qtd, id_categoria, id_autor)
            else:
                print("O título do livro é obrigatório.")

        elif opcao == "5":
            id_livro = ler_inteiro("ID do livro: ")
            nova_qtd = ler_inteiro("Nova quantidade total: ")
            atualizar_quantidade_livro(id_livro, nova_qtd)

        elif opcao == "6":
            id_leitor = ler_inteiro("ID do leitor: ")
            id_livro = ler_inteiro("ID do livro: ")
            dias = ler_inteiro("Prazo em dias (ex.: 14): ")
            registrar_emprestimo(id_leitor, id_livro, dias)

        elif opcao == "7":
            id_emprestimo = ler_inteiro("ID do empréstimo: ")
            registrar_devolucao(id_emprestimo)

        elif opcao == "8":
            id_leitor = ler_inteiro("ID do leitor para excluir: ")
            excluir_leitor(id_leitor)

        elif opcao == "0":
            print("Saindo do sistema. Até mais!")
            break

        else:
            print("Opção inválida. Escolha um número do menu.")


if __name__ == "__main__":
    main()
