from radius import calculate_area
from random_number import random_number
from current_time import get_current_time
from operating_system import your_system
from letters import letters
from colors import red_text
from response import request_example
from bar import progress_bar_example
from emojis import print_emoji
from big_letter import pyfiglet_example
from joke import get_joke
from ascii import create_painting
from fake_name import name
from tables import table
from url_validation import is_valid_url

def main():
    print("площа:", calculate_area(5))
    print("випадкове число:", random_number())
    print("поточний час:", get_current_time())
    print("операційна система:", your_system())
    print("літери:", letters())
    print("червоний текст:", red_text())
    print("відповідь запиту:", request_example())
    print("Приклад прогрес-бару:", progress_bar_example())
    print("Приклад емодзі:", print_emoji(":snake:"))
    print("Приклад великих літер:", pyfiglet_example("Hello, World!"))
    print("Приклад жарту:", get_joke())
    print("Приклад ASCII-картинки:", create_painting())
    print("Приклад фейкового імені:", name())
    print("Приклад таблиці:", table([["Name", "Age"], ["Alice", 30], ["Bob", 25]], headers="firstrow"))
    print("Перевірка URL:", is_valid_url("https://www.wikipedia.org"))


if __name__ == "__main__":
    main()