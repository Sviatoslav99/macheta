# Звіт до роботи

## Тема: Знайомство з ООП

## Мета роботи:
Навчитись використовувати основні принципи ООП, розглянути конструкції побудови класу та створення об'єктів, а також навчитись працювати з ними у скриптах `.py` та інтерактивних ноутбуках `.ipynb`.

---

## Виконання роботи

У папці `oop_intro/` створено всі файли роботи:
- [my_name.py](my_name.py) — Python-скрипт із допрацьованим класом `MyName`;
- [oop_intro.ipynb](oop_intro.ipynb) — виконаний Jupyter Notebook із лекційними прикладами та перевіркою всіх завдань;
- [users.txt](users.txt) та [users_notebook.txt](users_notebook.txt) — файли з результатами роботи методу `save_to_file()`;
- [classes_and_constructor.md](classes_and_constructor.md) — конспект із теорією про класи, конструктор `__init__` та прикладом класу `Car`;
- [README.md](README.md) — звіт до роботи.

---

### 1. Запуск базової програми `MyName`
Після копіювання початкового коду класу `MyName` до `.py` файлу та запуску (`python3 oop_intro/my_name.py`) програма вивела:

```text
Розпочинаємо створювати обєкти!
>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
This is object: <__main__.MyName object at 0x720e2ac306e0> 
This is object attribute: Bohdan / 1
This is <class 'property'>: My name is Bohdan / Bohdan@itcollege.lviv.ua
This is <class 'method'> call: Bohdan@itcollege.lviv.ua
This is static <class 'function'> with defaults: You say: Hello to everyone! 
This is class variable <class 'int'>: from class 4 / from object 4
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>
>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
This is object: <__main__.MyName object at 0x720e2ac24550> 
This is object attribute: Marta / 2
This is <class 'property'>: My name is Marta / Marta@itcollege.lviv.ua
This is <class 'method'> call: Marta@itcollege.lviv.ua
This is static <class 'function'> with defaults: You say: Hello to everyone! 
This is class variable <class 'int'>: from class 4 / from object 4
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>
>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
This is object: <__main__.MyName object at 0x720e2ac24690> 
This is object attribute: Anonymous / 4
This is <class 'property'>: My name is Anonymous / Anonymous@itcollege.lviv.ua
This is <class 'method'> call: Anonymous@itcollege.lviv.ua
This is static <class 'function'> with defaults: You say: Hello to everyone! 
This is class variable <class 'int'>: from class 4 / from object 4
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>
We are done. We create 4 names! ??? Why 4?
```

---

### 2. Розбір класу та відповіді на запитання
- **За що відповідають конструкції класу `MyName`:**
  - `total_names = 0` — змінна класу, спільна для всіх об'єктів `MyName`.
  - `__init__(self, name=None)` — конструктор екземпляра, який задає атрибути `self.name` і `self.my_id` та оновлює `MyName.total_names`.
  - `@property` (`whoami`, `my_email`) — властивості, що обчислюються динамічно при зверненні як до звичайних атрибутів.
  - `create_email(self)` — метод екземпляра, що працює з даними конкретного об'єкта `self`.
  - `@classmethod` (`anonymous_user(cls)`) — метод класу, який приймає клас `cls` і створює новий екземпляр `cls("Anonymous")`.
  - `@staticmethod` (`say_hello(...)`) — статичний метод, який не потребує доступу ані до `self`, ані до `cls`.

- **❓ Чому коли передаємо значення `None`, створюється об'єкт з іменем `Anonymous`?**  
  У конструкторі `__init__` використовується тернарний вираз `name if name is not None else self.anonymous_user().name`. Коли передано `None`, викликається `@classmethod` `anonymous_user()`, який створює екземпляр `MyName("Anonymous")` і повертає його ім'я `"Anonymous"`.

- **❓ Чому маємо різну кількість імен у списку `names` та в результаті `total_names`?**  
  У базовому кортежі `names = ("Bohdan", "Marta", None)` є `3` елементи (`len(names) == 3`), але `MyName.total_names` дорівнює `4`. Це відбувається тому, що при передачі `None` виклик `self.anonymous_user()` створює **додатковий тимчасовий об'єкт** `MyName("Anonymous")`, який також виконує `__init__` і збільшує `total_names` (отримуючи `my_id = 3`), а потім зовнішній конструктор для `None` ще раз збільшує `total_names` до `4` (і тому об'єкт `Anonymous` у словнику має `my_id = 4`). Аналогічно, для 4 елементів у списку `("bohdan", "Marta", "sviatoslav", None)` отримуємо `total_names = 5`.

- **❓ Як змінити текст привітання при виклику методу `say_hello()`?**  
  Достатньо передати власний аргумент `message` під час виклику:
  ```python
  me.say_hello(f"Привіт зі Львова, {me.name}!")
  ```

---

### 3. Виконання індивідуальних завдань
У [my_name.py](my_name.py) та [oop_intro.ipynb](oop_intro.ipynb) реалізовано та перевірено всі модифікації:
1. Додано власне ім'я `"sviatoslav"` до `names = ("bohdan", "Marta", "sviatoslav", None)`.
2. У `__init__` додано автоматичне перетворення першої літери на велику через `.capitalize()` (`"bohdan"` -> `"Bohdan"`, `"sviatoslav"` -> `"Sviatoslav"`).
3. У `__init__` додано перевірку: якщо ім'я містить цифри, пробіли чи символи (або є порожнім), піднімається `ValueError("Ім'я може містити лише літери!")`.
4. Додано метод `name_length(self) -> int`, який повертає `len(self.name)`.
5. Змінено `create_email(self, domain: str = "itcollege.lviv.ua")`, щоб можна було задавати домен після `@` (наприклад, `me.create_email("gmail.com")`).
6. Додано властивість `@property def full_name(self) -> str`, яка повертає `"User #<id>: <name> (<email>)"`.
7. Реалізовано метод `save_to_file(self, filename: str = "users.txt")`, який дописує рядок із `full_name` у файл.

**Результат виконання оновленого скрипту `my_name.py`:**
```text
Розпочинаємо створювати об'єкти!
>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
This is object: <__main__.MyName object at 0x7edb107e06e0>
This is object attribute: Bohdan / 1
Name length (len): 6
This is <class 'property'>: My name is Bohdan / Bohdan@itcollege.lviv.ua
Custom email: Bohdan@gmail.com
Full name: User #1: Bohdan (Bohdan@itcollege.lviv.ua)
Default hello: You say: Hello to everyone!
Custom hello: You say: Привіт зі Львова, Bohdan!
This is class variable <class 'int'>: from class 5 / from object 5
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>
...
This is object attribute: Sviatoslav / 3
Name length (len): 10
This is <class 'property'>: My name is Sviatoslav / Sviatoslav@itcollege.lviv.ua
Custom email: Sviatoslav@gmail.com
Full name: User #3: Sviatoslav (Sviatoslav@itcollege.lviv.ua)
...
This is object attribute: Anonymous / 5
Name length (len): 9
...
Імен у списку names: 4, створено об'єктів (total_names): 5.
Помилка для 'Sviatoslav99': Ім'я може містити лише літери!
Помилка для 'User_1': Ім'я може містити лише літери!
Помилка для '': Ім'я може містити лише літери!
```

**Вміст збереженого файлу [users.txt](users.txt):**
```text
User #1: Bohdan (Bohdan@itcollege.lviv.ua)
User #2: Marta (Marta@itcollege.lviv.ua)
User #3: Sviatoslav (Sviatoslav@itcollege.lviv.ua)
User #5: Anonymous (Anonymous@itcollege.lviv.ua)
```

---

## Висновок:
- ❓ **Що зроблено в роботі:** Створено `.py` скрипт ([my_name.py](my_name.py)) та виконано Jupyter Notebook ([oop_intro.ipynb](oop_intro.ipynb)), досліджено базовий клас `MyName`, дано відповіді на теоретичні запитання, виконано всі індивідуальні модифікації (валідація `ValueError`, `.capitalize()`, `name_length()`, кастомний домен у `create_email()`, `@property full_name`, `save_to_file()`), а також оформлено звіт.
- ❓ **Чи досягнуто мети роботи:** Так, мету роботи повністю досягнуто — опановано базові конструкції ООП у Python на практиці.
- ❓ **Які нові знання отримано:** Вивчено різницю між атрибутами класу та атрибутами екземпляра, роботу декораторів `@property`, `@classmethod`, `@staticmethod`, причину появи зайвого інкременту лічильника при виклику `cls("Anonymous")` із `__init__`, а також валідацію даних у конструкторі.
- ❓ **Чи вдалось відповісти на всі питання задані в ході роботи:** Так, надано обґрунтовані відповіді на кожне запитання.
- ❓ **Чи вдалося виконати всі завдання:** Так, усі базові та індивідуальні завдання виконано і перевірено запуском.
- ❓ **Чи виникли складності у виконанні завдання:** Складнощів не виникло; важливо було правильно розмістити перевірку `isalpha()` до інкременту `MyName.total_names`, щоб некоректні об'єкти не збільшували лічильник.
- ❓ **Чи подобається такий формат здачі роботи (Feedback):** Так, поєднання `.py` файлу, виконаного `.ipynb` ноутбука та звіту у `README.md` допомагає і протестувати код, і задокументувати висновки.
- ❓ **Побажання для покращення (Suggestions):** На наступних лабораторних роботах було б цікаво додати завдання на наслідування класів (`super()`) та магічні методи (`__str__`, `__eq__`).
