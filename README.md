<!-- ============================ HEADER ============================ -->
<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:1e3a8a,100:2563eb&height=210&section=header&text=OS2%20Python%20Threads%20Lab&fontSize=42&fontColor=ffffff&animation=fadeIn&fontAlignY=34&desc=Operating%20Systems%202%20%E2%80%94%20Practical%20Experiments%20in%20Python&descAlignY=54&descSize=16" width="100%"/>

# 🖥️ Operating Systems 2 — Python Threads Laboratory

**تجارب عملية لمقرر نظم التشغيل 2 باستخدام Python**

جامعة ماري — معهد الحاسوب · _Mari University — Institute of Computer Science_

<br/>

<!-- Badges -->
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Threading](https://img.shields.io/badge/Concurrency-Threads%20%26%20Processes-FF6F00?style=for-the-badge&logo=gnubash&logoColor=white)
![Status](https://img.shields.io/badge/Status-In%20Progress-yellow?style=for-the-badge)
![Academic](https://img.shields.io/badge/Purpose-Academic-2563eb?style=for-the-badge&logo=googlescholar&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

<br/>

> ⚠️ **حالة المشروع:** هذا المستودع **قيد التطوير المستمر** ويُحدَّث جلسةً بعد أخرى مع تقدّم المقرر الدراسي. التجارب الموجودة حالياً تمثّل الجلسات المنجزة، وستُضاف جلسات وتجارب جديدة تباعاً.

</div>

---

## 📑 جدول المحتويات · Table of Contents

- [نظرة عامة](#-نظرة-عامة--overview)
- [أهداف المستودع](#-أهداف-المستودع--learning-objectives)
- [المفاهيم المغطّاة](#-المفاهيم-المغطّاة--core-concepts)
- [المشكلات الكلاسيكية](#-المشكلات-الكلاسيكية-في-أنظمة-التشغيل--classic-os-problems)
- [التقنيات المستخدمة](#️-التقنيات-المستخدمة--technologies-used)
- [بنية المستودع](#-بنية-المستودع--repository-structure)
- [البدء والتشغيل](#-البدء-والتشغيل--getting-started)
- [خطة التطوير](#-خطة-التطوير--roadmap)
- [المساهمة](#-المساهمة--contributing)
- [المطوّر](#-المطوّر--author)
- [الرخصة](#-الرخصة--license)

---

## 📖 نظرة عامة · Overview

يحتوي هذا المستودع على مجموعة من **التجارب العملية والأكواد البرمجية** الخاصة بمقرر **نظم التشغيل 2 (Operating Systems 2)** في **جامعة ماري — معهد الحاسوب**.

يهدف المشروع إلى ترجمة المفاهيم النظرية في أنظمة التشغيل إلى **تطبيقات عملية قابلة للتشغيل والتجريب** باستخدام لغة **Python**، مع التركيز على البرمجة المتوازية (Concurrency) وإدارة الخيوط (Threads) والعمليات (Processes) وآليات التزامن (Synchronization).

This repository is a growing, hands-on companion to the **Operating Systems 2** course at **Mari University — Institute of Computer Science**. Each experiment turns a theoretical OS concept into runnable, well-commented Python code, organized by lab session.

---

## 🎯 أهداف المستودع · Learning Objectives

- تطبيق المفاهيم النظرية لمقرر نظم التشغيل 2 بشكل عملي.
- فهم آليات التزامن (Synchronization) والتنافس على الموارد بين الخيوط.
- دراسة مشكلات البرمجة المتوازية وحلولها القياسية.
- التمييز العملي بين **الخيوط (Threads)** و**العمليات (Processes)** في Python.
- إدراك أثر **قفل المترجم العام (GIL)** على الأداء في Python.
- بناء أساس برمجي متين يخدم مشاريع الأنظمة الكبيرة والموزّعة لاحقاً.

---

## 🧠 المفاهيم المغطّاة · Core Concepts

| المفهوم | الوصف المختصر |
| --- | --- |
| **Multi-threading** | تنفيذ عدة مهام بالتوازي ضمن العملية الواحدة عبر وحدة `threading`. |
| **Multiprocessing** | تشغيل عمليات مستقلة تتجاوز قيود الـ GIL عبر وحدة `multiprocessing`. |
| **Synchronization** | التحكم بالوصول إلى الموارد المشتركة باستخدام `Lock` و`Semaphore` و`Event`. |
| **Critical Section** | حماية المقطع الحرج لمنع تضارب البيانات (Race Conditions). |
| **Concurrency vs Parallelism** | الفرق بين تشابك التنفيذ والتنفيذ المتوازي الحقيقي. |
| **Inter-Process Communication (IPC)** | تبادل البيانات بين العمليات عبر `Queue` و`Pipe`. |
| **CPU Scheduling** | محاكاة مفاهيم جدولة المعالج. |
| **Deadlock & Starvation** | فهم الجمود والتجويع وكيفية تفاديهما. |

---

## 🧩 المشكلات الكلاسيكية في أنظمة التشغيل · Classic OS Problems

يتناول المستودع تطبيقات عملية لأشهر مسائل التزامن الأكاديمية:

**🔄 Producer–Consumer** — تنظيم التعاون بين منتِج للبيانات ومستهلِك لها عبر مخزن مؤقت (Buffer) محدود السعة، باستخدام إشارات التزامن لمنع القراءة من مخزن فارغ أو الكتابة في مخزن ممتلئ.

**🍝 Dining Philosophers** — نمذجة مشكلة تنافس عدة عمليات على موارد محدودة مشتركة، ودراسة كيفية الوقوع في الجمود (Deadlock) والحلول التي تتفاداه.

**📚 Readers–Writers** — إدارة الوصول المتزامن إلى مورد مشترك بحيث يُسمح لعدة قُرّاء بالقراءة معاً، مع ضمان وصول حصري للكاتب وحماية تكامل البيانات.

---

## 🛠️ التقنيات المستخدمة · Technologies Used

| التقنية | الاستخدام |
| --- | --- |
| **Python 3** | اللغة البرمجية الأساسية للمشروع |
| `threading` | إنشاء الخيوط وإدارتها |
| `multiprocessing` | إنشاء العمليات وإدارتها |
| `queue` | تبادل البيانات الآمن بين الخيوط/العمليات |
| `threading.Lock / Semaphore` | التحكم بالوصول إلى الموارد المشتركة |
| `time` | محاكاة التأخير الزمني وقياس الأداء |

---

## 📂 بنية المستودع · Repository Structure

> البنية تنمو مع كل جلسة جديدة من المقرر. فيما يلي الهيكل الحالي:

```text
mari-os2-python-threads-2026/
│
├── 1-1.py            # التجربة 1-1 — مقدمة في إنشاء الخيوط (Threads)
├── 1-2.py            # التجربة 1-2 — تمرير الوسائط وتشغيل عدة خيوط
├── 1-3.py            # التجربة 1-3 — مزامنة الخيوط الأساسية
│
├── جلسة3/            # Session 3 — تجارب الجلسة الثالثة
├── جلسة4/            # Session 4 — تجارب الجلسة الرابعة
├── جلسة5/            # Session 5 — تجارب الجلسة الخامسة
│
└── README.md         # هذا الملف
```

_(عدّل التعليقات الوصفية بجانب كل ملف/جلسة بما يطابق محتواها الفعلي.)_

---

## 🚀 البدء والتشغيل · Getting Started

### المتطلّبات · Prerequisites

- **Python 3.10** أو أحدث — تحقّق من الإصدار:

```bash
python --version
```

### الاستنساخ · Clone

```bash
git clone https://github.com/Eng-Hasan-Hajjar/mari-os2-python-threads-2026.git
cd mari-os2-python-threads-2026
```

### تشغيل تجربة · Run an Experiment

كل تجربة ملف مستقل يُشغَّل مباشرةً دون أي حزم خارجية (يكفي Python القياسي):

```bash
# تشغيل تجربة من الجذر
python 1-1.py

# تشغيل تجربة داخل مجلد جلسة
python جلسة3/اسم_الملف.py
```

> 💡 جميع التجارب تعتمد على **المكتبة القياسية لـ Python** فقط، فلا حاجة لتثبيت أي اعتماديات (dependencies).

---

## 🗺️ خطة التطوير · Roadmap

نظراً لأن المقرر **ما يزال جارياً**، تُضاف التجارب تدريجياً:

- [x] الجلسة 1 — مقدمة في الخيوط (`1-1.py`, `1-2.py`, `1-3.py`)
- [x] الجلسة 3 — `جلسة3/`
- [x] الجلسة 4 — `جلسة4/`
- [x] الجلسة 5 — `جلسة5/`
- [ ] تجارب المزامنة المتقدمة (Semaphore / Event / Condition)
- [ ] تطبيق Producer–Consumer كامل
- [ ] تطبيق Dining Philosophers
- [ ] تطبيق Readers–Writers
- [ ] تجارب Multiprocessing و IPC
- [ ] إضافة وصف لكل تجربة ضمن مجلدها الخاص

---

## 🤝 المساهمة · Contributing

هذا مستودع أكاديمي بالدرجة الأولى. إن كنت زميلاً في المقرر أو مهتمّاً بأنظمة التشغيل:

- افتح **Issue** لاقتراح تحسين أو الإبلاغ عن خطأ.
- أرسل **Pull Request** لإضافة تجربة أو توضيح كود.
- التزم بإضافة تعليقات واضحة تشرح المفهوم الذي تعالجه كل تجربة.

---

## 👨‍💻 المطوّر · Author

<div align="center">

### Eng. Hasan Safwan Hajjar — م. حسن صفوان حجار

**Automation Systems Engineer · Large-Scale Web Systems · AI Solutions Architect**

مهندس أنظمة أتمتة ومطوّر أنظمة ومنصات ويب واسعة النطاق ومتخصّص في تقنيات ومنصات الذكاء الاصطناعي

**Founder & CEO — Aql Raqami (عقل الرقمي)**

<br/>

[![Portfolio](https://img.shields.io/badge/Portfolio-2563eb?style=for-the-badge&logo=googlechrome&logoColor=white)](https://eng-hasan-hajjar.github.io)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Eng-Hasan-Hajjar)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/eng-hasan-hajjar-198429248/)
[![Email](https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:eng.hasan.hajjar@gmail.com)

</div>

---

## 📜 الرخصة · License

هذا المشروع مرخّص تحت رخصة **MIT** لأغراض تعليمية وأكاديمية — يمكنك استخدامه ودراسته والبناء عليه مع ذكر المصدر.

> لتفعيل الرخصة فعلياً، أضِف ملفاً باسم `LICENSE` في جذر المستودع يحتوي نص رخصة MIT.

---

## 🙏 شكر وتقدير · Acknowledgements

- **جامعة ماري — معهد الحاسوب** على المادة العلمية لمقرر نظم التشغيل 2.
- أعضاء الهيئة التدريسية والمشرفين على المختبر العملي.

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:2563eb,100:1e3a8a&height=120&section=footer" width="100%"/>

⭐️ إن وجدت هذا المستودع مفيداً، لا تنسَ منحه نجمة · _If you find this useful, give it a star!_

**© 2026 Eng. Hasan Safwan Hajjar — Aql Raqami**

</div>