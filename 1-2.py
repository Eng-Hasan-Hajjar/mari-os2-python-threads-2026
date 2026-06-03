import threading  # استيراد مكتبة threading لإنشاء خيوط (Threads)
import time       # استيراد time لاستخدام sleep

# هذه الدالة سيتم تنفيذها داخل كل Thread
def task(name):
    # حلقة تتكرر 3 مرات
    for i in range(3):
        print(f"{name} is running")  # طباعة اسم الـ Thread الذي يعمل
        time.sleep(1)                # إيقاف التنفيذ لمدة ثانية لمحاكاة عمل معين

# إنشاء Thread الأول وتمرير اسم له كوسيط
t1 = threading.Thread(target=task, args=("Thread 1",))

# إنشاء Thread الثاني
t2 = threading.Thread(target=task, args=("Thread 2",))

# بدء تنفيذ Thread الأول
t1.start()

# بدء تنفيذ Thread الثاني
t2.start()

# انتظار انتهاء Thread الأول قبل إكمال البرنامج
t1.join()

# انتظار انتهاء Thread الثاني
t2.join()

# يتم تنفيذ هذا السطر بعد انتهاء جميع الـ Threads
print("End Program")



"""
النتيجة المتوقعة
Thread 1 is running
Thread 2 is running
Thread 1 is running
Thread 2 is running
Thread 1 is running
Thread 2 is running
End Program

"""

