import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

from .mongo_client import db, seed_products, clean_document

seed_products()


def serialize_product(product):
    return {
        "id": product["id"],
        "name": product["name"],
        "price": product["price"],
        "category": product["category"],
        "image": product["image"],
    }


def serialize_order(order):
    return {
        "id": order["id"],
        "user_email": order["user_email"],
        "product_id": order["product_id"],
        "quantity": order.get("quantity", 1),
        "total_price": order["total_price"],
        "status": order.get("status", "Pending"),
        "shipping_address": order.get("shipping_address", ""),
    }


@require_http_methods(["GET"])
def products_list(request):
    products = list(db["products"].find())
    serialized = [serialize_product(clean_document(product)) for product in products]
    return JsonResponse(serialized, safe=False)


@require_http_methods(["GET"])
def product_detail(request, product_id):
    product = db["products"].find_one({"id": product_id})
    if not product:
        return JsonResponse({"error": "Product not found"}, status=404)
    return JsonResponse(serialize_product(clean_document(product)))


@csrf_exempt
@require_http_methods(["POST"])
def register_user(request):
    try:
        payload = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    required_fields = {"name", "email", "password"}
    if not required_fields.issubset(payload):
        return JsonResponse({"error": "name, email, and password are required"}, status=400)

    existing = db["users"].find_one({"email": payload["email"]})
    if existing:
        return JsonResponse({"error": "Email already registered"}, status=400)

    db["users"].insert_one({
        "name": payload["name"],
        "email": payload["email"],
        "password": payload["password"],
    })
    return JsonResponse({"message": "User registered successfully"}, status=201)


@csrf_exempt
@require_http_methods(["POST"])
def login_user(request):
    try:
        payload = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    email = payload.get("email")
    password = payload.get("password")
    if not email or not password:
        return JsonResponse({"error": "Email and password are required"}, status=400)

    user = db["users"].find_one({"email": email, "password": password})
    if not user:
        return JsonResponse({"error": "Invalid credentials"}, status=401)

    return JsonResponse({"message": "Login successful", "email": email})


@csrf_exempt
@require_http_methods(["POST"])
def place_order(request):
    try:
        payload = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    required_fields = {"user_email", "product_id", "total_price"}
    if not required_fields.issubset(payload):
        return JsonResponse({"error": "user_email, product_id, and total_price are required"}, status=400)

    order_id = db["orders"].count_documents({}) + 1
    order_data = {
        "id": order_id,
        "user_email": payload["user_email"],
        "product_id": payload["product_id"],
        "quantity": payload.get("quantity", 1),
        "total_price": payload["total_price"],
        "status": payload.get("status", "Pending"),
        "shipping_address": payload.get("shipping_address", ""),
    }
    db["orders"].insert_one(order_data)
    return JsonResponse({"message": "Order placed", "order_id": order_id}, status=201)


@require_http_methods(["GET"])
def orders_list(request):
    user_email = request.GET.get("email")
    query = {}
    if user_email:
        query["user_email"] = user_email
    orders = list(db["orders"].find(query))
    serialized = [serialize_order(clean_document(order)) for order in orders]
    return JsonResponse(serialized, safe=False)


@require_http_methods(["GET"])
def user_profile(request):
    email = request.GET.get("email")
    if not email:
        return JsonResponse({"error": "Email query parameter is required"}, status=400)

    user = db["users"].find_one({"email": email})
    if not user:
        return JsonResponse({"error": "User not found"}, status=404)

    user_data = clean_document(user)
    user_data.pop("password", None)
    return JsonResponse(user_data)
