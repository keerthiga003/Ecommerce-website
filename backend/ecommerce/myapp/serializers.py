from rest_framework import serializers


class ProductSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField(max_length=255)
    price = serializers.IntegerField()
    category = serializers.CharField(max_length=100)
    image = serializers.URLField()


class UserSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=255)
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)


class OrderSerializer(serializers.Serializer):
    id = serializers.IntegerField(required=False)
    user_email = serializers.EmailField()
    product_id = serializers.IntegerField()
    quantity = serializers.IntegerField(default=1)
    total_price = serializers.IntegerField()
    status = serializers.CharField(max_length=50, default="Pending")
    shipping_address = serializers.CharField(allow_blank=True, required=False)
