import json
import os

ARQUIVOS_TAREFAS = "tarefas.json"

def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")

def carregar_tarefas():
    if not os.path.exists(ARQUIVOS_TAREFAS):
        return[]
    try:
        with open(ARQUIVOS_TAREFAS, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except (json.JSONDecodeError, IOError):
        return[]
    
def salvar_tarefas(tarefas):
    try:
        with open(ARQUIVOS_TAREFAS, "w", encoding="utf-8") as arquivo:
            json.dump(tarefas, arquivo, indent=4, ensure_ascii=False)
    except IOError as e:
        print(f"Erro ao salvar tarefas: {e}")

def adicionar_tarefa(tarefas):
    descricao = input("Digite a descrição da tarefa: ").strip()
    if descricao:
        nova_tarefa = {
            "descricao": descricao,
            "concluida": False
        }
        tarefas.append(nova_tarefa)
        salvar_tarefas(tarefas)
        print("Tarefa adiciona com sucesso!")
    else:
        print("A descrição não pode ser vazia.")

def listar_tarefas(tarefas):
    print("\n--- SUAS TAREFAS ---")
    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
        return
    for i, tarefa in enumerate(tarefas, start=1):
        status = "[x]" if tarefa["concluida"] else "[ ]"
        print(f"{i}. {status} {tarefa['descricao']}")
    print("--------------------")

def marcar_concluida(tarefas):
    listar_tarefas(tarefas)
    if not tarefas:
        return
    
    try:
        numero = int(input("Digite o número da tarefa para concluir: "))
        if 1 <= numero <= len(tarefas):
            tarefas[numero - 1]["concluida"] = True
            salvar_tarefas(tarefas)
            print("Tarefa marcada como concluida!")
        else:
            print("Número inválido.")
    except ValueError:
        print("Por favor, digite um número válido.")

def remover_tarefa(tarefas):
    listar_tarefas(tarefas)
    if not tarefas:
        return
    
    try:
        numero = int(input("\nDigite o número da tarefa para remover: "))
        if 1 <= numero <= len(tarefas):
            tarefa_removida = tarefas.pop(numero - 1)
            salvar_tarefas(tarefas)
            print(f"Tarefa '{tarefa_removida["descricao"]}' removida com sucesso!")
        else:
            print("Número inválido")
    except ValueError:
        print("Por favor, digite um número válido.")

def editar_tarefa(tarefas):
    listar_tarefas(tarefas)
    if not tarefas:
        return
    
    try:
        numero = int(input("\nDigite o número da tarefa para editar: "))
        if 1 <= numero <= len(tarefas):
            nova_descricao = input("Digite a nova descrição: ").strip()
            if nova_descricao:
                tarefas[numero - 1]["descricao"] = nova_descricao
                salvar_tarefas(tarefas)
                print("Tarefa atualizada com sucesso!")
            else:
                print("A descrição não pode ser vazia.")
        else:
            print("Número inválido.")
    except ValueError:
        print("Por favor, digite um número válido.")

def menu():
    tarefas = carregar_tarefas()

    while True:
        print("\n ==== ToDo-CLI-Python ====")
        print("1. Adicionar Tarefa")
        print("2. Listar Tarefas")
        print("3. Marcar como Concluída")
        print("4. Editar Tarefa")
        print("5. Remover Tarefa")
        print("6. Sair")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            adicionar_tarefa(tarefas)
        elif opcao == "2":           
            listar_tarefas(tarefas)
        elif opcao == "3":
            marcar_concluida(tarefas)
        elif opcao == "4":
            editar_tarefa(tarefas)
        elif opcao == "5":
            remover_tarefa(tarefas)
        elif opcao == "6":
            print("Saindo... Até mais!")
            break
        else:
            print("Opção inválida, tente novamente.")
    
if __name__ == "__main__":
    menu()
