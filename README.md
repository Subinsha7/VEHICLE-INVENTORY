# 1 . SETUP & INSTALLATION

```BASH

# 1. Clone the repo
git clone <https://github.com/Subinsha7/VEHICLE-INVENTORY.git>

# 2. Activate a virtual environment
python -m venv venv
source venv/bin/activate        

# 3. Install dependencies
pip install -r requirements.txt

```

# 2. Migration Commands

```bash

python manage.py makemigrations
python manage.py migrate

```

# 3. Running the Project

```bash
python manage.py runserver
```

local server: `http://127.0.0.1:8000/api/`


# 4. How to Test the APIs


# using Postman

Import the endpoints below into Postman,e.g.:

```bash
curl -X POST http://127.0.0.1:8000/api/vehicles/ \
  -H "Content-Type: application/json" \
  -d '{"name":"Swift","brand":"Maruti","year":2022,"price_per_day":"1500.00","fuel_type":"Petrol"}'
```


# Django's browsable API

 open any endpoint ( `http://127.0.0.1:8000/api/vehicles/`)


# 5. API Endpoint List

# vehicle endpoints

 GET -->   `/api/vehicles/`          --> List all vehicles,
 POST -->   `/api/vehicles/`         --> Add a new vehicle,
 GET  -->   `/api/vehicles/<id>/`    --> Vehicle details,     
 PUT  -->   `/api/vehicles/<id>/`    --> Update a vehicle,     
 DELETE --> `/api/vehicles/<id>/`  --> Delete a vehicle,



# booking endpoints


GET  --> `/api/bookings/`       --> List all bookings,   
POST --> `/api/bookings/`       --> Create a booking,    
GET  -->  `/api/bookings/<id>/` --> Booking details,





# 6. Sample JSON FOR BOOKING

`POST /api/bookings/`

```json
{
  "vehicle_id": 11,
  "customer_name": "John",
  "customer_phone": "9876543210",
  "start_date": "2026-08-05",
  "end_date": "2026-08-08"
}
```


# 7. Screen Recording

 Project running
 API tests in Postman
 Booking creation + validation

video link - `https://drive.google.com/file/d/1AyXm-lv_ceFqi5Wq2Rvo4obkUtCnF5a4/view?usp=sharing`

---
