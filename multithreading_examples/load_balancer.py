import threading
import queue
import time
import random

q = queue.Queue()

def worker(n, q):
    while True:
        x = q.get()
        print(f"Worker {n} got: {x}")
        time.sleep(x)
        print(f"Worker {n} done waiting {x}")
        q.task_done()

def controller(q):
    for _ in range(10):
        time.sleep(5)
        x = random.randint(1, 10)
        print(f"Added: {x}")
        q.put(x)

for i in range(1, 4):
    threading.Thread(target=worker, args=(i, q), daemon=True).start()

t = threading.Thread(target=controller, args=(q,))
t.start()

t.join()
q.join()
