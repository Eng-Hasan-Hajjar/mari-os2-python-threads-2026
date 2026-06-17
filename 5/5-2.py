import threading
import time

sem = threading.Semaphore(2)

def task(name):
    print(f"{name} is waiting")
    
    sem.acquire()
    print(f"{name} entered")
    
    time.sleep(2)
    
    print(f"{name} leaving")
    sem.release()

for i in range(5):
    t = threading.Thread(target=task, args=(f"Thread {i}",))
    t.start()
