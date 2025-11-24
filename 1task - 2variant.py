from queue import Queue, Empty
import random
import threading
import time

request_queue = Queue()

def generate_request():
    request_id = random.randint(1, 5)
    request = f"Request-{request_id}"
    request_queue.put(request)
    print(f"Generated and added to queue: {request}")

def process_request(request):
    print(f"Processing: {request}")
    # симуляція часу обробки
    time.sleep(random.uniform(0.5, 1.5))
    print(f"Finished: {request}")

def producer(stop_event):
    while not stop_event.is_set():
        generate_request()
        time.sleep(random.uniform(0.5, 2.0))  # інтервал між новими заявками

def consumer(stop_event):
    while not stop_event.is_set() or not request_queue.empty():
        try:
            # чекаємо заявку з таймаутом, щоб можна було коректно зупинити потік
            request = request_queue.get(timeout=0.5)
        except Empty:
            continue
        try:
            process_request(request)
        finally:
            request_queue.task_done()

if __name__ == "__main__":
    stop_event = threading.Event()

    prod_thread = threading.Thread(target=producer, args=(stop_event,), daemon=True)
    cons_thread = threading.Thread(target=consumer, args=(stop_event,), daemon=True)

    prod_thread.start()
    cons_thread.start()

    print("Auto producer and consumer running.")
    print("Press 'g' to generate a request, 'p' to process one manually, or 'q' to quit.")

    try:
        while True:
            cmd = input("> ").strip().lower()
            if cmd == 'g':
                generate_request()
            elif cmd == 'p':
                try:
                    r = request_queue.get_nowait()
                except Empty:
                    print("Queue is empty, no requests to process.")
                else:
                    process_request(r)
                    request_queue.task_done()
            elif cmd == 'q':
                print("Stopping...")
                stop_event.set()
                break
            else:
                print("Invalid input. Use 'g', 'p' or 'q'.")
    except KeyboardInterrupt:
        stop_event.set()

    # зачекаємо, поки черга і потоки закінчать роботу
    request_queue.join()
    print("Exited.")
