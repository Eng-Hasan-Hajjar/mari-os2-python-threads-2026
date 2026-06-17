import multiprocessing  # استيراد مكتبة multiprocessing لإنشاء عمليات (Processes)
import time             # استيراد time لاستخدام sleep

# هذه الدالة سيتم تنفيذها داخل كل عملية (Process)
def task():
    print("Process is running")  # طباعة رسالة تدل أن العملية تعمل
    time.sleep(2)                # إيقاف التنفيذ لمدة ثانيتين لمحاكاة عمل معين

# هذا الشرط مهم جداً في نظام Windows
# يضمن أن الكود داخل هذا البلوك يُنفذ فقط عند تشغيل الملف مباشرة
# وليس عند استيراده أو عند إنشاء Process جديد
if __name__ == "__main__":

    # إنشاء العملية الأولى وتحديد الدالة التي ستعمل بداخلها
    p1 = multiprocessing.Process(target=task)

    # إنشاء العملية الثانية
    p2 = multiprocessing.Process(target=task)

    # بدء تنفيذ العملية الأولى
    p1.start()

    # بدء تنفيذ العملية الثانية
    p2.start()

    # الانتظار حتى تنتهي العملية الأولى قبل إكمال البرنامج
    p1.join()

    # الانتظار حتى تنتهي العملية الثانية
    p2.join()

    # يتم تنفيذ هذا السطر بعد انتهاء جميع العمليات
    print("End Program")
    

"""
النتيجة المتوقعة
Process is running
Process is running
End Program

"""

