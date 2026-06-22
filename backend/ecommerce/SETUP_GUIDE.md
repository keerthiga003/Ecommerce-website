# Backend Setup Guide

## ✅ Installation Complete

All required dependencies have been installed:
- **Django** 6.0.6 - Web framework
- **django-cors-headers** 4.9.0 - CORS support for React frontend
- **djangorestframework** 3.17.1 - REST API utilities
- **pymongo** 4.17.0 - MongoDB driver
- **python-dotenv** 1.2.2 - Environment variable management

## Prerequisites

### MongoDB Setup
1. Download and install MongoDB from https://www.mongodb.com/try/download/community
2. Start MongoDB server:
   ```bash
   mongod  # or use MongoDB Compass GUI
   ```
3. Verify connection at `mongodb://localhost:27017`

## Environment Configuration

1. Copy `.env.example` to `.env`:
   ```bash
   copy .env.example .env
   ```

2. Update `.env` with your settings:
   ```
   MONGO_URI=mongodb://localhost:27017
   MONGO_DB_NAME=shopzone
   DEBUG=True
   CORS_ALLOWED_ORIGINS=http://localhost:5173,http://localhost:3000
   ```

## Running the Backend

### Start Django Development Server
```bash
cd backend/ecommerce
python manage.py runserver
```

Server runs at: `http://localhost:8000`

## API Endpoints

### Products
- `GET  /myapp/products/` - List all products
- `GET  /myapp/products/<id>/` - Get product details

### Authentication
- `POST /myapp/auth/register/` - Register new user
- `POST /myapp/auth/login/` - User login
- `GET  /myapp/auth/profile/?email=user@email.com` - Get user profile

### Orders
- `POST /myapp/orders/place/` - Place new order
- `GET  /myapp/orders/?email=user@email.com` - Get user orders

## Sample API Requests

### Register User
```json
POST /myapp/auth/register/
{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "password123"
}
```

### Login
```json
POST /myapp/auth/login/
{
  "email": "john@example.com",
  "password": "password123"
}
```

### Place Order
```json
POST /myapp/orders/place/
{
  "user_email": "john@example.com",
  "product_id": 1,
  "quantity": 2,
  "total_price": 25999,
  "shipping_address": "123 Main St, City"
}
```

## Connecting Frontend to Backend

Update React API calls to use the backend endpoints:

```javascript
// Example: Login
const response = await fetch('http://localhost:8000/myapp/auth/login/', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ email, password })
});
```

## Troubleshooting

### MongoDB Connection Error
- Ensure MongoDB server is running
- Check `MONGO_URI` in `.env` file

### CORS Error
- Verify `CORS_ALLOWED_ORIGINS` includes your React frontend URL
- Check that frontend is running on a whitelisted port

### Port Already in Use
```bash
# Change Django port
python manage.py runserver 8001
```

## Database Management

### Seed Products
Products are automatically seeded on first API call. To manually seed:
```python
from myapp.mongo_client import seed_products
seed_products()
```

### View Database
Use MongoDB Compass or command line:
```bash
mongosh
use shopzone
db.products.find()
```
