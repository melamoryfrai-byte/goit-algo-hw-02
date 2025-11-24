# Потрібно розробити програму, 
# яка імітує приймання й обробку заявок: програма має автоматично генерувати нові заявки 
# (ідентифіковані унікальним номером або іншими даними), 
# додавати їх до черги, а потім послідовно видаляти з черги для "обробки", 
# імітуючи таким чином роботу сервісного центру.

from queue import Queue
import time
import random

from itertools import count

# Створити чергу заявок
queue = Queue()

# Функція generate_request():
# Створити нову заявку з унікальним ідентифікатором
# Додати заявку до черги
request_counter = count(1000)  # унікальний інкрементальний ідентифікатор

def generate_request():
    request_id = next(request_counter)
    request = f"Request-{request_id}"
    queue.put(request)
    print(f"Generated: {request}")
    return request

# Функція process_request():
def process_request(request):
    print(f"Processing: {request}")
    time.sleep(random.uniform(0.5, 1.5))  # симуляція часу обробки
    print(f"Finished: {request}")

def process_all_requests():
    while not queue.empty():
        req = queue.get()
        try:
            process_request(req)
        finally:
            queue.task_done()
    print("Черга пуста.")  # Вивести повідомлення, що черга пуста
def main():
    while True:
        generate_request()
        time.sleep(random.uniform(0.1, 0.5))  # Затримка між генерацією заявок
        process_all_requests()
        time.sleep(random.uniform(0.1, 0.5))  # Затримка між генерацією заявок
# Запустити головну функцію
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Exiting...")
    finally:
        queue.join()

