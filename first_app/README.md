# Звіт до роботи

## Тема: Перша програма на Python

## Мета роботи:
Навчитися організовувати структуру репозиторію, створювати та запускати перші програми на Python у вигляді `.py`-скриптів та інтерактивних Jupyter Notebook (`.ipynb`), використовувати розмітку Markdown для документування коду, взаємодіяти з AI для аналізу й написання коду, а також фіксувати результати роботи у Git-репозиторії.

---

## Виконання роботи

### Результати виконання завдання 1: Організація структури та запуск `.py` файлу
- Організували структуру репозиторію та створили окрему папку `first_app/`, у якій збережено всі файли цієї роботи:
  - [my_first_app.py](my_first_app.py) — перший Python-скрипт;
  - [my_first_app.ipynb](my_first_app.ipynb) — виконаний Jupyter Notebook із комірками коду та Markdown;
  - [ai_first_app.py](ai_first_app.py) — програма, запропонована AI;
  - [README.md](README.md) — звіт до роботи.
- Створили файл [my_first_app.py](my_first_app.py) і змінили змінні на власні дані (`name = "Sviatoslav Macheta"`, `location = "Lviv"`):

```python
from datetime import datetime
name = "Sviatoslav Macheta"
location = "Lviv"

print(f"{name} start programming at {datetime.now()}. {location} is the best city!")
```

- Пробували кілька способів запуску програми (через інтерпретатор `python3`, `python`, модуль `runpy`, а також у VS Code через кнопку **Run Python File** ▶️):
  1. `python3 first_app/my_first_app.py`
  2. `python first_app/my_first_app.py`
  3. `python3 -c "import runpy; runpy.run_path('first_app/my_first_app.py')"`
- **Програма вивела значення:**

```text
Sviatoslav Macheta start programming at 2026-12-01 19:36:46.606813. Lviv is the best city!
Sviatoslav Macheta start programming at 2026-12-01 19:36:46.622977. Lviv is the best city!
Sviatoslav Macheta start programming at 2026-12-01 19:36:46.645753. Lviv is the best city!
```

---

### Результати виконання завдання 2: Робота з Jupyter Notebook (`.ipynb`) та Markdown
- Створили файл [my_first_app.ipynb](my_first_app.ipynb), скопіювали код у першу комірку та виконали її за допомогою ядра `Python 3` (`ipykernel`, Python `3.14.2`).
- **Програма в першій комірці Notebook вивела значення:**

```text
Sviatoslav Macheta start programming at 2026-12-01 19:37:14.527401. Lviv is the best city!
```

- Створили другу комірку з типом **Markdown**, відредагували її та оформили опис у вигляді заголовка `# Моя перша програма` зі списком пояснень роботи коду.
- Виконали всі комірки (`Run All` / `jupyter nbconvert --to notebook --execute --inplace`), переконалися, що Markdown-комірка відображається як структурований текст із заголовком, а кодові комірки зберігають результати виконання (`execution_count` та `outputs`).

---

### Результати виконання завдання 3: Запит до AI та перевірка запропонованої програми
- Поставили запитання до AI: *«Яку першу програму на Python ти написав би для початківця та чи зміг би її пояснити?»*
- Відповідь AI та пояснення оформлено з використанням форматування Markdown у [my_first_app.ipynb](my_first_app.ipynb) та збережено окремим скриптом [ai_first_app.py](ai_first_app.py):

```python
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
```

- **Пояснення коду від AI:**
  1. Імпорти `sys` і `datetime` дають доступ до версії Python та поточного часу.
  2. Функція `greet_programmer` інкапсулює логіку привітання з типізацією аргументів.
  3. Метод `strftime("%Y-%m-%d %H:%M:%S")` форматує дату й час у читабельний вигляд.
  4. Цикл `for` із `enumerate(goals, start=1)` нумерує та виводить список навчальних цілей.
  5. Умова `if __name__ == "__main__":` запускає основний блок лише під час прямого запуску скрипту.

- **Перевірка запуску на комп'ютері** (як у терміналі `python3 first_app/ai_first_app.py`, так і в комірці `my_first_app.ipynb`):

```text
Привіт, Sviatoslav Macheta з міста Lviv!
Час запуску: 2026-12-01 19:37:10 | Версія Python: 3.14.2
Твої перші кроки у Python:
  1. Розібратися зі змінними та f-рядками
  2. Навчитися працювати з функціями та циклами
  3. Опанувати роботу з Git та Jupyter Notebook
```

- Навчились створювати й запускати `.py` та `.ipynb` файли, оформлювати документацію у Markdown і зберігати результати у Git.

---

## Висновок:
- ❓ **Що зроблено в роботі:** Організовано папку `first_app`, створено та запущено кількома способами скрипт `my_first_app.py`, створено й виконано Jupyter Notebook `my_first_app.ipynb` із комірками коду та Markdown, додано й перевірено програму, запропоновану AI (`ai_first_app.py`), а також оформлено звіт у `README.md`.
- ❓ **Чи досягнуто мети роботи:** Так, мету роботи повністю досягнуто — усі програми успішно працюють і задокументовані у репозиторії.
- ❓ **Які нові знання отримано:** Опановано базові способи запуску Python-програм, роботу з комірками коду та Markdown у Jupyter Notebook, форматування звітів у `README.md` та фіксацію виконаного ноутбука в Git.
- ❓ **Чи вдалось відповісти на всі питання задані в ході роботи:** Так, надано відповіді на всі запитання звіту та пояснено код програми від AI.
- ❓ **Чи вдалося виконати всі завдання:** Так, усі завдання виконано в повному обсязі.
- ❓ **Чи виникли складності у виконанні завдання:** Суттєвих складнощів не виникло; середовище Python `3.14.2`, `ipykernel` та `jupyter nbconvert` працювали стабільно.
- ❓ **Чи подобається такий формат здачі роботи (Feedback):** Так, формат здачі через GitHub із поєднанням коду, виконаного Jupyter Notebook та Markdown-звіту є сучасним, наочним і зручним для практики розробки.
- ❓ **Побажання для покращення (Suggestions):** Було б корисно також додати короткий приклад роботи з базовими Git-командами у терміналі або підказки щодо типових помилок під час вибору Python-інтерпретатора в VS Code.
