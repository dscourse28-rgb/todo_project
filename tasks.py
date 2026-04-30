class Task:
    def __init__(self, title, completed=False, priority="Low"):
        self.title = title
        self.completed = completed
        self.priority = priority

    def mark_done(self):
        self.completed = True

    def __str__(self):
        status = "✔" if self.completed else "✘"
        return f"[{status}] ({self.priority}) {self.title}"