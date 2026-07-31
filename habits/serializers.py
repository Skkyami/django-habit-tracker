from rest_framework import serializers
from .models import Habit, HabitLog

class HabitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Habit
        fields = ['user','title', 'description', 'harm', 'frequency', 'created_at']
        read_only_fields = ['user']
        
class HabitLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = HabitLog
        fields = ['user','habit', 'date', 'completed']
        read_only_fields = ['user']
