import sys
from datetime import datetime


def greet_programmer(name: str, city: str, goals: list[str]) -> None:
    """Print a greeting, environment info, and a numbered list of learning goals."""
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    python_version = sys.version.split()[0]

    print(f"Привіт, {name} з міста {city}!")
    print(f"Час запуску: {current_time} | Версія Python: {python_version}")
    print("Твої перші кроки у Python:")
    for index, goal in enumerate(goals, start=1):
        print(f"  {index}. {goal}")


if __name__ == "__main__":
    learning_goals = [
        "Розібратися зі змінними та f-рядками",
        "Навчитися працювати з функціями та циклами",
        "Опанувати роботу з Git та Jupyter Notebook",
    ]
    greet_programmer("Sviatoslav Macheta", "Lviv", learning_goals)
