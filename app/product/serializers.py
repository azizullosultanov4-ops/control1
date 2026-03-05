from rest_framework import serializers

from app.product.models import Todo

class TodoSerializers(serializers.ModelSerializer):
    class Meta:
        model = Todo
        fields = ['id', 'title', 'description', 'created_at',
                  'is_done', 'priority', 'PRIORITY_CHOICES',
                  'due_date', 'updated_at'
        ]


class TodoCreateSerializers(serializers.ModelSerializer):
    class Meta:
        model = Todo
        fields = [
            'id', 'title', 'description', 'created_at',
            'is_done', 'priority', 'PRIORITY_CHOICES',
            'due_date', 'updated_at'
        ]
        

class TodoSerializer(serializers.ModelSerializer):

    def validate_title(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("Минимум 3 символа")
        return value

    def validate_due_date(self, value):
        if value < date.today():
            raise serializers.ValidationError("Дата не может быть в прошлом")
        return value

    def validate_priority(self, value):
        if value not in ["low", "medium", "high"]:
            raise serializers.ValidationError("Неверный priority")
        return value

    class Meta:
        model = Todo
        fields = "__all__"
    