import threading

counter = 0
lock = threading.Lock()

def increment():
    global counter
    for i in range(5):
        lock.acquire()      # قفل
        counter += 1        # Critical Section
        lock.release()      # فتح القفل

t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)

t1.start()
t2.start()

t1.join()
t2.join()

print("Final Counter:", counter)
