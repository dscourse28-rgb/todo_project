def save_tasks(tasks, filename="tasks.txt"):
    with open(filename, "w") as f:
        for task in tasks:
            line = f"{task.title}|{task.completed}|{task.priority}\n"
            f.write(line)


def load_tasks(filename="tasks.txt"):
    tasks = []
    try:
        with open(filename, "r") as f:
            for line in f:
                parts = line.strip().split("|")

                # Handle old data safely
                if len(parts) == 2:
                    title, completed = parts
                    priority = "Low"
                else:
                    title, completed, priority = parts

                tasks.append((title, completed == "True", priority))
    except FileNotFoundError:
        pass

    return tasks