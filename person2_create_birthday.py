"""
Модуль для Людини 2: "Логіка Контактів (Create + Birthday)"

Відповідальність:
- Додавання нових контактів (add_contact)
- Пошук найближчих днів народження (get_upcoming_birthdays)

"""

from datetime import datetime, timedelta


def input_error(func):
    """
    Декоратор для централізованої обробки помилок введення.
    
    Перехоплює виключення та повертає зрозумілі повідомлення українською мовою:
    - ValueError: проблеми з валідацією (телефон, email, дата)
    - KeyError: контакт не знайдено
    - IndexError: неправильний формат команди
    - Exception: інші помилки
    
    Args:
        func: Функція для декорування
        
    Returns:
        function: Обгорнута функція з обробкою помилок
    """
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError as e:
            return f"Помилка: {str(e)}"
        except KeyError:
            return "Помилка: Контакт не знайдено."
        except IndexError:
            return "Помилка: Неправильний формат команди."
        except Exception as e:
            return f"Помилка: {str(e)}"
    return inner


@input_error
def add_contact(args, book):
    """
    Додає новий контакт або телефон до існуючого контакту.
    
    Функція реалізує команду створення контакту. Якщо контакт з таким ім'ям
    вже існує, функція додає новий телефон до існуючого контакту.
    
    ВАЖЛИВО: Ця функція НЕ працює з нотатками. Нотатки додаються окремо
    через функції Людини 5.
    
    Args:
        args (list): Список аргументів команди [ім'я, телефон]
        book (AddressBook): Об'єкт адресної книги для збереження контакту
        
    Returns:
        str: Повідомлення про результат операції
        
    Examples:
        >>> add_contact(['Іван', '0671234567'], book)
        'Контакт додано.'
        
        >>> add_contact(['Іван', '0509876543'], book)  # контакт вже існує
        'Контакт оновлено.'
        
    Raises:
        ValueError: Якщо телефон не валідний (через клас Contact від Людини 1)
        IndexError: Якщо не вказано ім'я або телефон
        
    """
    # Перевірка мінімальної кількості аргументів
    if len(args) < 2:
        return "❌ Помилка: Потрібно вказати ім'я та телефон.\n💡 Формат: додати [ім'я] [телефон]\n💡 Наприклад: додати Іван 0671234567"
    
    name, phone, *_ = args
    
    # Шукаємо існуючий контакт через API Людини 1
    record = book.find(name)
    message = "Контакт оновлено."
    
    # Якщо контакт не існує, створюємо новий
    if record is None:
        # Тут ми просто викликаємо конструктор
        record = book.create_record(name)  # або Record(name) залежно від API Людини 1
        message = "Контакт додано."
    
    if phone:
        try:
            # Валідація відбувається всередині класу Phone (Людина 1)
            # Ми просто викликаємо метод і ловимо ValueError
            
            # Використовуємо API контакту для додавання телефону
            # Валідація відбудеться автоматично всередині методу
            record.add_phone(phone)
            
            # Додаємо запис до книги якщо він новий
            if message == "Контакт додано.":
                book.add_record(record)
            
        except ValueError as e:
            return f"❌ {str(e)}\n💡 Телефон повинен містити 10 цифр (наприклад: 0671234567)"
    
    # Збереження відбувається через функцію save_data() (Людина 1)
    # яку викличе Людина 6 в main loop після цієї функції
    
    return message


@input_error
def get_upcoming_birthdays(args, book):
    """
    Повертає список користувачів, яких потрібно привітати з днем народження наступного тижня.
    
    Логіка роботи:
    1. Шукає дні народження на наступні 7 днів від поточної дати
    2. Якщо день народження припадає на вихідні (субота/неділя),
       переносить привітання на наступний понеділок
    3. Враховує перенесення року якщо день народження вже минув цього року
    
    Args:
        args (list): Аргументи команди (не використовуються)
        book (AddressBook): Об'єкт адресної книги з контактами
        
    Returns:
        str: Форматований список найближчих днів народження або повідомлення
             що немає днів народження на наступному тижні
        
    Examples:
        >>> get_upcoming_birthdays([], book)
        'Найближчі дні народження:
        Іван: 2024.11.15
        Марія: 2024.11.18'
        
    Algorithm:
        - Поточна дата: сьогодні
        - Діапазон: сьогодні + 7 днів
        - Якщо ДН в суботу (5) або неділю (6) -> перенести на понеділок
        - Сортування за датою привітання
    """
    # Викликаємо метод get_upcoming_birthdays() з AddressBook
    upcoming = book.get_upcoming_birthdays()
    
    # Якщо немає найближчих днів народження
    if not upcoming:
        return "Немає днів народження на наступному тижні."
    
    # Форматуємо результат для виводу користувачеві
    result = ["Найближчі дні народження:"]
    for birthday_info in upcoming:
        result.append(f"{birthday_info['name']}: {birthday_info['congratulation_date']}")
    
    return '\n'.join(result)


# Додаткова допоміжна функція для розширеного створення контакту
# (опціонально, якщо потрібно створювати контакти з усіма полями відразу)
@input_error
def add_full_contact(args, book):
    """
    Додає повний контакт з усіма даними: ім'я, телефон, email, день народження, адреса.
    
    Це розширена версія add_contact(), яка дозволяє створити контакт
    з повною інформацією одразу. Валідація всіх полів відбувається
    всередині класу Contact.
    
    ВАЖЛИВО: Нотатки НЕ додаються тут. Нотатки додаються окремо.
    
    Args:
        args (list): [ім'я, телефон, email (опц.), день_народження (опц.), адреса (опц.)]
        book (AddressBook): Об'єкт адресної книги
        
    Returns:
        str: Повідомлення про результат операції
        
    Examples:
        >>> add_full_contact(['Іван', '0671234567', 'ivan@mail.com', '15.03.1990', 'Київ вул. Хрещатик 1'], book)
        'Повний контакт Іван створено:
        Телефон: 0671234567
        Email: ivan@mail.com
        День народження: 15.03.1990
        Адреса: Київ вул. Хрещатик 1'
        
    Raises:
        ValueError: Якщо дані не валідні 
        
    Note:
        Ця функція очікує що Людина 1 надасть:
        - Клас Record з методами add_phone(), set_email(), add_birthday(), set_address()
        - Класи Phone, Email, Birthday з вбудованою валідацією
        - AddressBook.find() та AddressBook.add_record()
    """
    if len(args) < 2:
        return "Помилка: Мінімум потрібно ім'я та телефон. Формат: ім'я телефон [email] [день_народження] [адреса]"
    
    name = args[0]
    phone = args[1]
    email = args[2] if len(args) > 2 and args[2].lower() not in ['none', 'null', '-'] else None
    birthday = args[3] if len(args) > 3 and args[3].lower() not in ['none', 'null', '-'] else None
    # Адреса може містити пробіли, тому об'єднуємо всі наступні аргументи
    address = ' '.join(args[4:]) if len(args) > 4 and args[4].lower() not in ['none', 'null', '-'] else None
    
    # Перевіряємо, чи існує контакт
    record = book.find(name)
    if record:
        return f"Контакт {name} вже існує. Використовуйте інші команди для оновлення."
    
    # Створюємо новий контакт
    # record = Record(name)
    record = book.create_record(name) 
    
    # Додаємо телефон (обов'язковий)
    try:
        # Валідація відбудеться автоматично в методі add_phone
        record.add_phone(phone)
    except ValueError as e:
        return f"Помилка телефону: {str(e)}"
    
    # Додаємо email якщо вказано
    if email:
        try:
            # Валідація відбудеться автоматично
            record.set_email(email)  # або record.email = email залежно від API
        except ValueError as e:
            return f"Помилка email: {str(e)}"
    
    # Додаємо день народження якщо вказано
    if birthday:
        try:
            # Валідація відбудеться автоматично
            record.add_birthday(birthday)
        except ValueError as e:
            return f"Помилка дня народження: {str(e)}"
    
    # Додаємо адресу якщо вказано
    if address:
        try:
            # Валідація відбудеться автоматично (якщо потрібна)
            record.set_address(address)
        except ValueError as e:
            return f"Помилка адреси: {str(e)}"
    
    # Зберігаємо контакт до адресної книги
    book.add_record(record)
    
    # Збереження викличе Людина 6 в main loop через save_data()
    
    # Формуємо повідомлення про результат
    result = [f"Повний контакт {name} створено:"]
    result.append(f"Телефон: {phone}")
    if email:
        result.append(f"Email: {email}")
    if birthday:
        result.append(f"День народження: {birthday}")
    if address:
        result.append(f"Адреса: {address}")

    return '\n'.join(result)

