import threading

counter = 0
sem = threading.Semaphore(1)

def increment():
    global counter
    for i in range(100000):
        sem.acquire()
        counter += 1
        sem.release()

t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)

t1.start()
t2.start()

t1.join()
t2.join()

print("Final Counter:", counter)
