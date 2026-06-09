import threading
import time

buffer = []

def producer():
    for i in range(5):
        buffer.append(i)
        print(f"Produced: {i}")
        time.sleep(1)

def consumer():
    for i in range(5):
        if buffer:
            item = buffer.pop(0)
            print(f"Consumed: {item}")
        time.sleep(1)

t1 = threading.Thread(target=producer)
t2 = threading.Thread(target=consumer)

t1.start()
t2.start()

t1.join()
t2.join()
