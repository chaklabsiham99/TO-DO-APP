from flask import Flask, render_template, request, redirect
import os

app = Flask(__name__)

FILENAME = "tasks.txt"

# Charger les tâches
def load_tasks():
    if not os.path.exists(FILENAME):
        return []
    tasks = []
    with open(FILENAME, "r") as f:
        for line in f:
            parts = line.strip().split("|")
            if len(parts) == 2:
                title, done = parts
                tasks.append({"title": title, "done": done == "True"})
    return tasks

# Sauvegarder
def save_tasks(tasks):
    with open(FILENAME, "w") as f:
        for task in tasks:
            f.write(f"{task['title']}|{task['done']}\n")

# Page principale
@app.route("/")
def index():
    tasks = load_tasks()
    return render_template("index.html", tasks=tasks)

# Ajouter tâche
@app.route("/add", methods=["POST"])
def add():
    task = request.form.get("task")
    tasks = load_tasks()
    if task:
        tasks.append({"title": task, "done": False})
        save_tasks(tasks)
    return redirect("/")

# Supprimer tâche
@app.route("/delete/<int:index>")
def delete(index):
    tasks = load_tasks()
    if 0 <= index < len(tasks):
        tasks.pop(index)
        save_tasks(tasks)
    return redirect("/")

# Marquer comme terminé
@app.route("/toggle/<int:index>")
def toggle(index):
    tasks = load_tasks()
    if 0 <= index < len(tasks):
        tasks[index]["done"] = not tasks[index]["done"]
        save_tasks(tasks)
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))