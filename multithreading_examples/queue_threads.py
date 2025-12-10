import threading
import queue

qs = {
    1: queue.Queue(),
    2: queue.Queue(),
    3: queue.Queue()
}

def worker(n, q):
    while True:
        msg = q.get()
        print(f"Thread {n}: {msg}")
        q.task_done()

def controller():
    while True:
        try:
            n = int(input("Thread number (1-3): "))
            if n not in qs:
                print("No such thread.")
                continue
            txt = input("Message: ")
            qs[n].put({"n": n, "t": txt})
        except:
            print("Wrong input.")

for i in range(1, 4):
    threading.Thread(target=worker, args=(i, qs[i]), daemon=True).start()

threading.Thread(target=controller, daemon=True).start()

threading.Event().wait()
