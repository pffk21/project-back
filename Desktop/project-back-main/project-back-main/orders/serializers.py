from rest_framework import serializers
from .models import Order, OrderItem
from products.models import ProductVariant

class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ['product_variant', 'quantity', 'price']

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)

    class Meta:
        model = Order
        fields = ['id', 'name', 'city', 'paid', 'status', 'total_price', 'created', 'items']
        read_only_fields = ['total_price', 'status'] # Статус будет устанавливаться админом, а цена рассчитываться автоматически

    def create(self, validated_data):
        items_data = validated_data.pop('items')
        # Сначала создаем сам заказ
        order = Order.objects.create(**validated_data)
        
        total = 0
        for item_data in items_data:
            # Считаем сумму: цена за единицу * кол-во
            total += item_data['price'] * item_data['quantity']
            OrderItem.objects.create(order=order, **item_data)
        
        # Обновляем итоговую цену в заказе
        order.total_price = total
        order.save()
        return order