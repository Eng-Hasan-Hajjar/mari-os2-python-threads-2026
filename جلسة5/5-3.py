import threading
import time

printers = threading.Semaphore(3)

def print_job(name):
    print(f"{name} waiting for printer")
    
    printers.acquire()
    print(f"{name} is printing")
    
    time.sleep(2)
    
    print(f"{name} finished printing")
    printers.release()

for i in range(6):
    t = threading.Thread(target=print_job, args=(f"User {i}",))
    t.start()
