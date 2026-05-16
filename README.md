# 📚 Kitoblar Katalogi

Django asosida yaratilgan to'liq funksiyali kitoblar katalogi boshqaruv tizimi. Bu loyiha kitoblarni qo'shish, tahrirlash, o'chirish, baholash va mualliflar bo'yicha filter qilish imkoniyatlarini taqdim etadi.

## ✨ Asosiy xususiyatlar

- 📖 Kitoblar CRUD (Yaratish, O'qish, Yangilash, O'chirish)
- 👨‍🎨 Mualliflar va janrlar bilan ishlash
- ⭐ Kitoblarni 5 yulduzli tizimda baholash
- 🔍 Kitoblar va mualliflar bo'yicha qidiruv
- 🏷️ Muallif va janr bo'yicha filter
- 🏆 Eng yaxshi kitoblar reytingi
- 👤 Foydalanuvchi autentifikatsiyasi (Ro'yxatdan o'tish, Kirish, Profil)
- 🖼️ Kitob va foydalanuvchi rasmlarini yuklash
- 📱 Mobil qurilmalarga mos (Responsive) dizayn

## 🛠 Texnologiyalar

- **Backend:** Django 6.0.5
- **Database:** SQLite3
- **Frontend:** Bootstrap 5, HTML5, CSS3
- **Icons:** Font Awesome 6
- **Image Processing:** Pillow

## 📋 Talablar

- Python 3.8 yoki undan yuqori
- pip (Python paket menejeri)

## 🚀 O'rnatish va ishga tushirish

### 1. Repozitoriyani klonlash

```bash
git clone https://github.com/KamolaMuratova/bookweb.git
cd kitob_katalogi

python3 -m venv venv
source venv/bin/activate # Mac/Linux

python -m venv venv
venv\Scripts\activate # windows

pip install -r requirements.txt

python manage.py makemigrations
python manage.py migrate


python manage.py createsuperuser

python manage.py runserver

