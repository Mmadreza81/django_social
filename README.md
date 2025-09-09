# 🖼️ Django Social Network

یک پروژه‌ی شبکه‌ی اجتماعی ساده شبیه اینستاگرام، ساخته شده با Django و AJAX.  
کاربران می‌توانند پست متنی ایجاد کنند، پست‌ها را لایک/دیسلایک کنند، روی آن‌ها کامنت و ریپلای بگذارند، پروفایل یکدیگر را مشاهده کنند و قابلیت فالو/آنفالو دارند.

---

## ✨ قابلیت‌ها
- ثبت‌نام و ورود کاربران + ریست پسورد با ارسال ایمیل
- صفحه‌ی ایندکس با Pagination
- جستجو (Search) روی تیتر پست، بدنه و نام کاربری
- ایجاد پست متنی و مشاهده در صفحه اصلی
- صفحه‌ی جزئیات پست (Detail) با:
  - نوشتن کامنت
  - ریپلای روی کامنت‌ها (Nested comments)
  - لایک / دیسلایک
- پروفایل کاربران:
  - نمایش اطلاعات و عکس پروفایل
  - نمایش پست‌های کاربر
  - فالو و آنفالو
- استفاده از AJAX برای برخی تعامل‌ها (مانند لایک، فالو و کامنت‌ها)

---

## ⚙️ پیش‌نیازها
- Python 3.12+
- Django 5+
- PostgreSQL
- Virtualenv (پیشنهادی)
- مرورگر به‌روز

---

## 🚀 نصب و راه‌اندازی

# ساخت و فعال‌سازی virtualenv
python -m venv venv  
linux: source venv/bin/activate   
windows: venv\Scripts\activate.bat

# نصب وابستگی‌ها
pip install -r requirements.txt

# اعمال مایگریشن‌ها
python manage.py makemigrations  
python manage.py migrate

# ساخت سوپریوزر
python manage.py createsuperuser

# اجرای سرور
python manage.py runserver