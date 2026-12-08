# اكتشاف جودة بيانات درجات الطلاب

مشروع صغير لاستكشاف ملف درجات الطلاب واستخراج ملخص واضح لجودة البيانات، اعتمادًا
على دفتر Jupyter وملف CSV الأصليين.

## محتويات المشروع

```text
dataframe-data-discovery/
├── Data_discovery.ipynb
├── Students_exams_error.csv
├── discover_data.py
├── outputs/
│   └── discovered_students_exams.csv
├── reports/
│   └── data_quality_report.md
└── requirements.txt
```

- `Data_discovery.ipynb`: الدفتر الأصلي وخلاياه ونتائج استكشاف البيانات.
- `Students_exams_error.csv`: البيانات المصدر؛ تُترك كما هي.
- `discover_data.py`: يعيد تنفيذ الفحص ويُنشئ نسخة مُصدّرة وتقرير جودة.
- `reports/data_quality_report.md`: نتائج الفحص، القيم الناقصة، وأخطاء الدرجات.
- `outputs/discovered_students_exams.csv`: نسخة كاملة من البيانات دون حذف أو تصحيح.

## التشغيل

من PowerShell داخل مجلد المشروع:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe discover_data.py
```

يمكن فتح `Data_discovery.ipynb` وتشغيل خلاياه في Jupyter أيضًا.

## ملخص أولي من البيانات

- 1,000 سجل و4 أعمدة: `gender`, `math score`, `reading score`, `writing score`.
- القيم الفارغة: الجنس 2، الرياضيات 0 كقيمة pandas مفقودة، القراءة 3، الكتابة 3.
- يحتوي عمود الرياضيات على نصوص غير رقمية؛ لذلك لا تُكتشف هذه القيم كفراغات
  بواسطة `isnull()` وحدها.
- يفحص التقرير كل أعمدة الدرجات بحثًا عن النصوص غير الرقمية والدرجات خارج نطاق
  0–100. راجع التقرير المُولّد للتفاصيل وأرقام أسطر CSV.

الفحص لا ينظف البيانات تلقائيًا ولا يغير الملف المصدر؛ بل يوثق المشكلات كما هي.
