# cadastro
def buscar_por_matricula(alunos, matricula):
    for aluno in alunos:
        if aluno["matricula"] == matricula:
            return aluno
    return None

def cadastrar_aluno(alunos):
    print("\n--- cadastrar aluno ---")

    matricula = input("matrícula: ").strip()
    if matricula == "":
        print("a matrícula não pode ser vazia.")
        return
    if buscar_por_matricula(alunos, matricula) is not None:
        print("já existe um aluno com essa matrícula.")
        return

    nome = input("nome: ").strip()
    if nome == "":
        print("o nome não pode ser vazio.")
        return

    idade_texto = input("idade: ").strip()
    if not idade_texto.isdigit() or int(idade_texto) <= 0:
        print("idade inválida. digite um número inteiro positivo.")
        return

    turma = input("turma: ").strip()
    if turma == "":
        print("a turma não pode ser vazia.")
        return

    aluno = {
        "matricula": matricula,
        "nome": nome,
        "idade": int(idade_texto),
        "turma": turma,
    }
    alunos.append(aluno)
    print(f"aluno {nome} cadastrado com sucesso!")
# consulta

def exibir_aluno(aluno):
    print(
        f"matrícula: {aluno['matricula']} | nome: {aluno['nome']} | "
        f"idade: {aluno['idade']} | turma: {aluno['turma']}"
    )


def listar_alunos(alunos):
    print("\n--- lista de alunos ---")
    if len(alunos) == 0:
        print("nenhum aluno cadastrado.")
        return

    for aluno in alunos:
        exibir_aluno(aluno)
    print(f"\ntotal: {len(alunos)} aluno(s).")


def consultar_aluno(alunos):
    print("\n--- consultar aluno ---")
    busca = input("digite a matrícula ou parte do nome: ").strip().lower()
    if busca == "":
        print("digite algo para buscar.")
        return

    encontrados = []
    for aluno in alunos:
        if busca == aluno["matricula"].lower() or busca in aluno["nome"].lower():
            encontrados.append(aluno)

    if len(encontrados) == 0:
        print("aluno não encontrado.")
    else:
        for aluno in encontrados:
            exibir_aluno(aluno)


# remocao
def remover_aluno(alunos):
    print("\n--- remover aluno ---")
    matricula = input("matrícula do aluno a remover: ").strip()

    aluno = buscar_por_matricula(alunos, matricula)
    if aluno is None:
        print("aluno não encontrado.")
        return

    exibir_aluno(aluno)
    confirmar = input("confirmar remoção? (s/n): ").strip().lower()
    if confirmar == "s":
        alunos.remove(aluno)
        print("aluno removido com sucesso!")
    else:
        print("remoção cancelada.")


# menu
def exibir_menu():
    print("\n===== SISTEMA DE CADASTRO =====")
    print("1- cadastrar aluno")
    print("2- listar alunos")
    print("3- consultar aluno")
    print("4- remover aluno")
    print("5- sair")


def main():
    alunos = []
    opcao = 0

    while opcao != 5:
        exibir_menu()
        try:
            opcao = int(input("Escolha uma opção: "))

            if opcao == 1:
                cadastrar_aluno(alunos)
            elif opcao == 2:
                listar_alunos(alunos)
            elif opcao == 3:
                consultar_aluno(alunos)
            elif opcao == 4:
                remover_aluno(alunos)
            elif opcao == 5:
                print("Encerrando o sistema. Até logo!")
            else:
                print("Opção inválida. Escolha um número de 1 a 5.")
        except ValueError:
            print("Entrada inválida. Digite apenas números de 1 a 5.")
            opcao = 0


if __name__ == "__main__":
    main()