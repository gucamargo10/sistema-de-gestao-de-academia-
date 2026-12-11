from database import criar_tabelas, inserir_dados_teste
from crud import *
from analise import mostrar_analise

MENU = """
===== ACADEMIA =====
1 - Cadastrar aluno
2 - Listar alunos
3 - Buscar aluno por nome
4 - Atualizar aluno
5 - Excluir aluno
6 - Cadastrar atividade
7 - Listar atividades
8 - Atualizar atividade
9 - Excluir atividade
10 - Registrar frequência
11 - Consultar frequências
12 - Lançar mensalidade
13 - Pagar mensalidade
14 - Consultar mensalidades
15 - Análise e gráficos
0 - Sair
"""

def mostrar(linhas):
    if not linhas:
        print("Nada encontrado.")
        return
    for linha in linhas:
        print(" | ".join(str(x) for x in linha))

def dados_aluno():
    return input("Nome: "), input("CPF: "), input("E-mail: "), input("Telefone: ")

def dados_atividade():
    return input("Nome: "), input("Instrutor: "), input("Dia da semana: "), input("Horário: ")

def main():
    criar_tabelas()
    inserir_dados_teste()

    while True:
        print(MENU)
        op = input("Escolha: ").strip()

        try:
            if op == "1":
                cadastrar_aluno(*dados_aluno())
                print("Aluno cadastrado.")
            elif op == "2":
                mostrar(listar_alunos())
            elif op == "3":
                mostrar(buscar_aluno_nome(input("Nome: ")))
            elif op == "4":
                aluno_id = int(input("ID: "))
                ok = atualizar_aluno(aluno_id, *dados_aluno())
                print("Atualizado." if ok else "ID não existe.")
            elif op == "5":
                ok = excluir_aluno(int(input("ID: ")))
                print("Excluído (frequências e mensalidades dele também)." if ok else "ID não existe.")
            elif op == "6":
                cadastrar_atividade(*dados_atividade())
                print("Atividade cadastrada.")
            elif op == "7":
                mostrar(listar_atividades())
            elif op == "8":
                atividade_id = int(input("ID: "))
                ok = atualizar_atividade(atividade_id, *dados_atividade())
                print("Atualizada." if ok else "ID não existe.")
            elif op == "9":
                ok = excluir_atividade(int(input("ID: ")))
                print("Excluída." if ok else "ID não existe.")
            elif op == "10":
                registrar_frequencia(
                    int(input("ID do aluno: ")),
                    int(input("ID da atividade: "))
                )
                print("Presença registrada.")
            elif op == "11":
                mostrar(consultar_frequencias())
            elif op == "12":
                lancar_mensalidade(
                    int(input("ID do aluno: ")),
                    input("Mês (AAAA-MM): "),
                    float(input("Valor: "))
                )
                print("Mensalidade lançada.")
            elif op == "13":
                ok = pagar_mensalidade(int(input("ID da mensalidade: ")))
                print("Pagamento registrado." if ok else "ID não existe ou já está paga.")
            elif op == "14":
                mostrar(consultar_mensalidades())
            elif op == "15":
                mostrar_analise()
            elif op == "0":
                print("Programa encerrado.")
                break
            else:
                print("Opção inválida.")
        except ValueError as erro:
            print("Verifique os dados informados:", erro)
        except Exception as erro:
            print("Ocorreu um erro:", erro)

if __name__ == "__main__":
    main()
