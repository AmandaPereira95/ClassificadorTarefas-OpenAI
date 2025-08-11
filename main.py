from verdadeiro_task_agent import read_tasks, classify_tasks


tasks = read_tasks("tasks.txt")


result = classify_tasks(tasks)

print("Resultado da classificação:")
print(result)