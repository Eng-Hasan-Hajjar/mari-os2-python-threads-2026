import threading
import time

read_count = 0
mutex = threading.Lock()
wrt = threading.Semaphore(1)

def reader(name):
    global read_count

    mutex.acquire()
    read_count += 1
    if read_count == 1:
        wrt.acquire()
    mutex.release()

    print(f"{name} is reading")
    time.sleep(1)

    mutex.acquire()
    read_count -= 1
    if read_count == 0:
        wrt.release()
    mutex.release()

def writer(name):
    wrt.acquire()

    print(f"{name} is writing")
    time.sleep(2)

    wrt.release()

# إنشاء Threads
threads = []

for i in range(3):
    t = threading.Thread(target=reader, args=(f"Reader {i}",))
    threads.append(t)

for i in range(2):
    t = threading.Thread(target=writer, args=(f"Writer {i}",))
    threads.append(t)

for t in threads:
    t.start()

for t in threads:
    t.join()
