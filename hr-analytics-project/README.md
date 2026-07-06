# 📊 HR Analytics — End-to-End Data Engineering Pipeline

Kompaniya HR ma'lumotlari asosida qurilgan **to'liq, real Data Engineering pipeline** — manba bazadan tortib, professional Power BI dashboardgacha. Bu loyiha SQL, Python, Data Architecture va Business Intelligence bilimlarini bitta yaxlit oqimda birlashtiradi.

## 🎯 Loyiha maqsadi

Ushbu loyiha zamonaviy Data Engineering ish oqimini amalda ko'rsatadi: manba ma'lumotni olish, uni bosqichma-bosqich tozalash, Star Schema ko'rinishida modellashtirish, va yakunida interaktiv BI dashboard orqali biznes qarorlarga xizmat qiluvchi ko'rinishga keltirish.

## 🏗️ Arxitektura

```
SQLite HR Database (manba)
        ↓
Python ETL Pipeline (pandas, sqlite3)
        ↓
Medallion Architecture
   ├── Bronze  (xom ma'lumot, o'zgarishsiz)
   ├── Silver  (tozalangan: NULL, dublikat, tip xatolari)
   └── Gold    (Star Schema: Fact + Dimension jadvallar)
        ↓
Power BI Desktop
   ├── Data Model (Relationships)
   ├── DAX Measures (SUM, AVERAGE, CALCULATE)
   ├── Interactive Dashboard (Card, Bar Chart, Table)
   └── Row-Level Security (RLS)
```

## 🛠️ Ishlatilgan texnologiyalar

| Bosqich | Texnologiya |
|---|---|
| Manba baza | SQLite (HR sample database) |
| ETL / Transformatsiya | Python (pandas, sqlite3, os) |
| Ma'lumot arxitekturasi | Medallion Architecture (Bronze/Silver/Gold) |
| Modellashtirish | Star Schema (Fact & Dimension jadvallar) |
| Vizualizatsiya | Power BI Desktop |
| Xavfsizlik | Row-Level Security (RLS) |

## 📂 Loyiha tuzilmasi

```
hr-analytics-project/
├── README.md
├── etl_pipeline.py          # To'liq ETL skripti (Extract → Transform → Load)
├── bronze/                   # Xom ma'lumot (SQLite dan olingan holicha)
│   ├── employees_raw.csv
│   └── departments_raw.csv
├── silver/                   # Tozalangan ma'lumot
│   ├── employees_clean.csv
│   └── departments_clean.csv
├── gold/                     # Star Schema — Power BI uchun tayyor
│   ├── dim_employee.csv
│   ├── dim_department.csv
│   ├── fact_employee_salary.csv
│   └── department_summary.csv
└── HR_Analytics_Dashboard.pbix   # Power BI dashboard fayli
```

## 🔄 ETL jarayoni

**1. Extract (Bronze)** — SQLite bazadan `employees` va `departments` jadvallari xom holatda o'qiladi va saqlanadi, hech qanday o'zgartirishsiz — bu audit va qayta ishlov berish uchun "asl nusxa" vazifasini bajaradi.

**2. Transform (Silver)** — Ma'lumot quyidagi qoidalar bilan tozalanadi:
- Asosiy kalit (`employee_id`, `department_id`) bo'sh bo'lgan qatorlar olib tashlanadi
- Dublikat yozuvlar aniqlanib, o'chiriladi
- `salary` ustuni son tipiga o'tkaziladi, formatga mos kelmagan qiymatlar `NaN` ga aylantiriladi
- Bo'sh maosh qiymatlari **median** (o'rtacha emas) bilan to'ldiriladi — bu outlier ta'siriga chidamliroq usul

**3. Load (Gold)** — Tozalangan ma'lumot Star Schema ko'rinishida tashkil etiladi:
- `dim_employee` — xodim tavsifi (dimension)
- `dim_department` — departament tavsifi (dimension)
- `fact_employee_salary` — o'lchanadigan qiymat: maosh (fact)
- `department_summary` — departament bo'yicha oldindan agregatsiya qilingan xulosa

## 📊 Dashboard imkoniyatlari

- **KPI kartochkalari** — jami maosh xarajati va departament bo'yicha filtrlangan ko'rsatkichlar (`CALCULATE()` DAX funksiyasi orqali)
- **Ustunli grafik** — departamentlar bo'yicha maosh taqqoslash
- **Batafsil jadval** — har departamentning jami va o'rtacha maoshi
- **Row-Level Security** — turli foydalanuvchilar (masalan, departament menejerlari) dashboard'ni ochganda faqat o'zlariga tegishli ma'lumotni ko'radi

## 🚀 Loyihani qanday ishga tushirish

1. `etl_pipeline.py` ni ishga tushiring — bu avtomatik ravishda `bronze/`, `silver/`, `gold/` papkalarni yaratadi va ma'lumotni qayta ishlaydi:
   ```bash
   python etl_pipeline.py
   ```
2. `HR_Analytics_Dashboard.pbix` faylini Power BI Desktop'da oching
3. Agar ma'lumot manbasi yo'lini o'zgartirgan bo'lsangiz, **Transform Data → Data source settings** orqali `gold/` papka yo'lini yangilang

## 📈 Kelajakda rivojlantirish rejalari

- SQLite o'rniga Azure SQL / Snowflake ga ulanish
- Python skriptini Azure Functions orqali avtomatlashtirish (kunlik scheduled run)
- Power BI Service'ga Publish qilib, Scheduled Refresh sozlash
- SCD Type 2 (Slowly Changing Dimension) mantig'ini `dim_employee` uchun qo'shish

## 👤 Muallif

Data Engineering yo'nalishida ishlashga tayyorlanayotgan nomzod tomonidan, real ish jarayonini simulyatsiya qilish maqsadida yaratilgan portfolio loyihasi.
