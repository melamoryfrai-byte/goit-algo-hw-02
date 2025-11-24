# Паліндром з двосторонньою чергою
from collections import deque
def is_palindrome(input_string):
    # Попередня обробка рядка: видалення пробілів та перетворення в нижній регістр
    cleaned = ''.join(input_string.split()).lower()
    # Створення двосторонньої черги
    char_deque = deque(cleaned)
    # Порівняння символів з обох кінців черги
    while len(char_deque) > 1:
        if char_deque.popleft() != char_deque.pop():
            return False
    return True
# Приклад використання
if __name__ == "__main__":
    test_strings = ["Аргентина манит негра",
                    "А роза упала на лапу Азора",
                    "Hello",
                    "Madam",
                    "Step on no pets",
                    "Was it a car or a cat I saw"]
    for s in test_strings:
        result = is_palindrome(s)
        print(f'"{s}" -> Паліндром: {result}')
