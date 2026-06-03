import threading
import time

counter = 0

def increment():
    global counter
    for i in range(5):
        temp = counter
        time.sleep(0.2)  # تأخير لزيادة احتمال الخطأ
        counter = temp + 1

t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)

t1.start()
t2.start()

t1.join()
t2.join()

print("Final Counter:", counter)
