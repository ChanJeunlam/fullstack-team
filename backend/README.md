# Laboratory Management System - Backend

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the server:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

3. API docs will be available at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login and get token
- `GET /api/auth/me` - Get current user info

### Equipment
- `GET /api/equipment/` - List equipment
- `GET /api/equipment/{id}` - Get equipment details
- `POST /api/equipment/` - Create equipment (admin)
- `PUT /api/equipment/{id}` - Update equipment (admin)
- `DELETE /api/equipment/{id}` - Delete equipment (admin)

### Bookings
- `GET /api/bookings/` - List bookings
- `GET /api/bookings/mine` - Get my bookings
- `GET /api/bookings/{id}` - Get booking details
- `POST /api/bookings/` - Create booking
- `PUT /api/bookings/{id}` - Update booking
- `POST /api/bookings/{id}/approve` - Approve booking (admin)
- `POST /api/bookings/{id}/reject` - Reject booking (admin)
- `DELETE /api/bookings/{id}` - Cancel booking
