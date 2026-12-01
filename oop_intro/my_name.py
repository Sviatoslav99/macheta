class MyName:
    """Клас для представлення імені користувача з лічильником екземплярів."""

    total_names = 0  # Class Variable

    def __init__(self, name=None) -> None:
        """Ініціалізує об'єкт MyName, перевіряє ім'я та робить першу літеру великою."""
        raw_name = name if name is not None else self.anonymous_user().name
        if not isinstance(raw_name, str) or not raw_name.isalpha():
            raise ValueError("Ім'я може містити лише літери!")

        self.name = raw_name.capitalize()
        MyName.total_names += 1
        self.my_id = self.total_names

    @property
    def whoami(self) -> str:
        """Повертає рядок-представлення з іменем."""
        return f"My name is {self.name}"

    @property
    def my_email(self) -> str:
        """Повертає стандартний email користувача."""
        return self.create_email()

    @property
    def full_name(self) -> str:
        """Повертає повне представлення користувача у форматі User #<id>: <name> (<email>)."""
        return f"User #{self.my_id}: {self.name} ({self.my_email})"

    def create_email(self, domain: str = "itcollege.lviv.ua") -> str:
        """Формує email із можливістю змінити домен після @."""
        return f"{self.name}@{domain}"

    def name_length(self) -> int:
        """Повертає кількість літер в імені."""
        return len(self.name)

    def save_to_file(self, filename: str = "users.txt") -> None:
        """Додає рядок із записом користувача у файл."""
        with open(filename, "a", encoding="utf-8") as file:
            file.write(f"{self.full_name}\n")

    @classmethod
    def anonymous_user(cls):
        """Створює та повертає об'єкт з іменем Anonymous."""
        return cls("Anonymous")

    @staticmethod
    def say_hello(message: str = "Hello to everyone!") -> str:
        """Повертає вітальне повідомлення."""
        return f"You say: {message}"


if __name__ == "__main__":
    print("Розпочинаємо створювати об'єкти!")

    names = ("bohdan", "Marta", "sviatoslav", None)
    all_names = {name: MyName(name) for name in names}

    for _, me in all_names.items():
        print(f"""{">*<" * 20}
This is object: {me}
This is object attribute: {me.name} / {me.my_id}
Name length (len): {me.name_length()}
This is {type(MyName.whoami)}: {me.whoami} / {me.my_email}
Custom email: {me.create_email("gmail.com")}
Full name: {me.full_name}
Default hello: {me.say_hello()}
Custom hello: {me.say_hello(f"Привіт зі Львова, {me.name}!")}
This is class variable {type(MyName.total_names)}: from class {MyName.total_names} / from object {me.total_names}
{"<*>" * 20}""")
        me.save_to_file("users.txt")

    print(
        f"Імен у списку names: {len(names)}, створено об'єктів (total_names): {MyName.total_names}."
    )

    # Перевірка валідації імені з цифрами/символами
    for invalid_name in ("Sviatoslav99", "User_1", ""):
        try:
            MyName(invalid_name)
        except ValueError as err:
            print(f"Помилка для {invalid_name!r}: {err}")
