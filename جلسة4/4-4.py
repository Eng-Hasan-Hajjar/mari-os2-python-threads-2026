import threading
import time

counter = 0
lock = threading.Lock()

def increment():
    global counter
    for i in range(5):
        with lock:
            counter += 1

start = time.time()

threads = []
for i in range(2):
    t = threading.Thread(target=increment)
    t.start()
    threads.append(t)

for t in threads:
    t.join()

end = time.time()

print("Time:", end - start)
