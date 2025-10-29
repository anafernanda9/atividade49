# Controle de Tarefas de Desenvolvimento
# Peça ao usuário quantas tarefas ele precisa realizar hoje.
# Com um for, exiba “Tarefa X concluída” até todas estarem finalizadas.

print("Controle de tarefas.")
tarefas = int(input("Quantas tarefas você tera que realizar hoje? "))
for n in range(1, tarefas+1):
    print(f"Tarefa {n} de {tarefas} concluída.")