# 🚖 SearchAddress API (FastAPI + Docker)

Bu loyiha **FastAPI** va **Docker** asosida qurilgan oddiy API bo‘lib, foydalanuvchi manzilni qidirganda:
- **Nominatim (OpenStreetMap)** orqali manzil variantlarini oladi
- **OSRM (Open Source Routing Machine)** orqali foydalanuvchi joyidan manzillargacha bo‘lgan masofa va vaqtni hisoblaydi

---

## 🔧 Talablar
- Docker & Docker Compose
- Git

---

## 📥 O‘rnatish

1. Loyihani klonlash:
   ```bash
   git clone https://github.com/QuvonchbekBobojonov/search-address-api.git
   cd searchAddress

2. Docker image qurish va ishga tushirish:

   ```bash
   docker-compose build
   docker-compose up
   ```

3. API endi ishlaydi:

   ```
   http://127.0.0.1:8000
   ```

---

## 🚀 API foydalanish

### 🔹 1. Manzil qidirish

**Endpoint:**

```
GET /search-address/
```

**Query parametrlari:**

* `q` → qidirilayotgan manzil (masalan: `Galaba ko'chasi, Tortkol`)
* `lat` → foydalanuvchi latitude
* `lon` → foydalanuvchi longitude

**Misol:**

```
http://127.0.0.1:8000/search-address/?q=Galaba+kochasi,+Tortkol&lat=41.3111&lon=69.2797
```

**Javob (JSON):**

```json
[
  {
    "name": "G'alaba ko'chasi, To‘rtko‘l tumani, Qoraqalpog‘iston, Uzbekistan",
    "lat": "41.5488",
    "lon": "61.0165",
    "distance_km": 315.2,
    "duration_min": 260.4
  },
  {
    "name": "G'alaba ko'chasi, Nukus, Qoraqalpog‘iston, Uzbekistan",
    "lat": "42.4601",
    "lon": "59.6163",
    "distance_km": 350.7,
    "duration_min": 300.1
  }
]
```

---

## 🛠 Rivojlantirish (Development mode)

Agar Docker’siz ishga tushirmoqchi bo‘lsangiz:

1. Virtual environment yaratib oling:

   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Linux/Mac
   .venv\Scripts\activate      # Windows
   ```

2. Kutubxonalarni o‘rnating:

   ```bash
   pip install -r requirements.txt
   ```

3. Serverni ishga tushiring:

   ```bash
   uvicorn main:app --reload
   ```

---

## 📌 Texnologiyalar

* [FastAPI](https://fastapi.tiangolo.com/) → Backend API
* [Nominatim](https://nominatim.org/) → Manzil qidirish
* [OSRM](http://project-osrm.org/) → Yo‘l masofasini hisoblash
* [Docker](https://www.docker.com/) → Deploy va portability

---

## ⚠️ Eslatma

* Public Nominatim va OSRM serverlarida cheklovlar bor:

  * Juda tez-tez so‘rov yuborsangiz → `429 Too Many Requests`
* Production uchun **o‘z serveringizda Nominatim va OSRM** o‘rnatib ishlatish tavsiya qilinadi.
