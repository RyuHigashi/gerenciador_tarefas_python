def adicionar_tarefa(tasks,  name_tasks) :
    add_tasks = {"nome": name_tasks,  "completada": False}
    tasks.append(add_tasks) 
    print(f"Tarefa {name_tasks})  foi adicionada com sucesso!")
    return 

def ver_tarefas(tasks) :
    print("\nLista de tarefas:")
    for indice, tasks in enumerate(tasks, start=1):
        status = "x" if tasks ["completada"] else " "
        nome = tasks["nome"]
        print(f" {indice} - [{status}] {nome} ")


def atualizar_tarefa(tasks, num_tarefa, new_name_tarefa):
    if num_tarefa >= 0 and num_tarefa <= len(tasks):
        tasks[num_tarefa-1]["nome"] = new_name_tarefa
        print(f"Tarefa {num_tarefa} atualizada para {new_name_tarefa}")
    else:
        print("Digite a tarefa correta!")
    return

def completar_tarefas(tasks, num_tarefa):
    tasks[num_tarefa-1]["completada"] = True
    print(f"Tarefa {num_tarefa} marcada como completada!")

def deletar_tarefas_completadas(tasks):
    for task in tasks:
        if task["completada"]:
            tasks.remove(task)

    return

tasks  = []
while True:
    print("\nMenu de Gerenciador de Tarefas:")
    print("1 - Adicionar Tarefa")
    print("2 - Ver Tarefas")
    print("3 - Atualizar Tarefa")
    print("4 - Completar Tarefa")
    print("5 - Deletar Tarefas Completadas")
    print("6 - Sair")
    try:
        choice = int(input("Digite sua escolha: "))
    except ValueError:
        print("Digite um numero.")

    if choice == 1:
        name_tasks = input("Digite o nome da tarefa que deseja adicionar: ")
        adicionar_tarefa(tasks , name_tasks) 
    elif choice == 2:
        ver_tarefas(tasks)
    elif choice == 3:
        ver_tarefas(tasks)
        num_tarefa = int(input("Digite o numero da tarefa que deseja atualizar: "))
        new_name_tarefa = input("Digite o novo nome da tarefa: ")
        atualizar_tarefa(tasks, num_tarefa, new_name_tarefa)
    elif choice == 4:
        ver_tarefas(tasks)
        num_tarefa = int(input("Digite a tarefa a ser completada!"))
        completar_tarefas(tasks, num_tarefa)
    elif choice == 5:
        ver_tarefas(tasks)
        deletar_tarefas_completadas(tasks)
        print("Tarefas completadas deletadas com sucesso!")
    elif choice == 6:
        break