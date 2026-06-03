import time  # استيراد مكتبة time لاستخدام sleep

# بداية البرنامج
print("Start Program")

# حلقة تتكرر 5 مرات (من 0 إلى 4)
for i in range(5):
    # طباعة رقم المهمة الحالية
    print(f"Task {i} is running")
    
    # إيقاف التنفيذ لمدة ثانية لمحاكاة تنفيذ مهمة معينة
    time.sleep(1)

# نهاية البرنامج
print("End Program")

"""
النتيجة المتوقعة
Start Program
Task 0 is running
Task 1 is running
Task 2 is running
Task 3 is running
Task 4 is running
End Program

"""
