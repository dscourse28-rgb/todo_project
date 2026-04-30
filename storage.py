def save_tasks(tasks, filename="tasks.txt"):
    with open(filename, "w") as f:
        for task in tasks:
            line = f"{task.title}|{task.completed}\n"
            f.write(line)


def load_tasks(filename="tasks.txt"):
    tasks = []
    try:
        with open(filename, "r") as f:
            for line in f:
                title, completed = line.strip().split("|")
                tasks.append((title, completed == "True"))
    except FileNotFoundError:
        pass
    return tasks