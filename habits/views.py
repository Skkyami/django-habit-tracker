from rest_framework import viewsets, permissions
from rest_framework.exceptions import PermissionDenied # <-- Добавь этот импорт наверх
from .serializers import HabitLogSerializer, HabitSerializer
from .models import Habit, HabitLog
from datetime import timedelta
from rest_framework.decorators import action
from rest_framework.response import Response


class HabitViewSet(viewsets.ModelViewSet):
    queryset = Habit.objects.all()
    serializer_class = HabitSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
        
    def get_queryset(self):
        return Habit.objects.filter(user=self.request.user)
    
@action(detail=True, methods=["get"])
def streak(self, request, pk=None):
    habit = self.get_object()

    logs = HabitLog.objects.filter(
        habit=habit,
        completed=True
    ).order_by("-date")

    if not logs.exists():
        return Response({
            "habit_id": habit.id,
            "habit_title": habit.title,
            "max_streak": 0,
            "total_completed": 0,
        })

    current_streak = 1
    max_streak = 1
    previous_date = logs.first().date

    for log in logs[1:]:
        if previous_date - log.date == timedelta(days=1):
            current_streak += 1
        else:
            max_streak = max(max_streak, current_streak)
            current_streak = 1

        previous_date = log.date

    # Проверяем последний стрик после завершения цикла
    max_streak = max(max_streak, current_streak)

    return Response({
        "habit_id": habit.id,
        "habit_title": habit.title,
        "max_streak": max_streak,
        "total_completed": logs.count(),
    })
    
    
class HabitLogViewSet(viewsets.ModelViewSet):
    queryset = HabitLog.objects.all()
    serializer_class = HabitLogSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def perform_create(self, serializer):
        habit = serializer.validated_data.get('habit')
    
        if habit.user != self.request.user:    # Проверка того что привычка принадлежит пользователю
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied("Вы не можете создавать логи для чужих привычек")
    
        serializer.save(user=self.request.user)
    

    def get_queryset(self):
        queryset = HabitLog.objects.filter(user=self.request.user)
        
        start_date = self.request.query_params.get('start_date')
        end_date = self.request.query_params.get('end_date')
        
        if start_date and end_date:
            queryset = queryset.filter(date__gte=start_date, date__lte=end_date)
        
        return queryset
    
