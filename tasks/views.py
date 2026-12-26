from django.db.models import Q
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Task
from .serializers import TaskSerializer, TaskAssignSerializer
from .permissions import TaskAccessPermission

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated, TaskAccessPermission]
    filterset_fields = ["status", "assigned_to"]
    search_fields = ["title", "description"]
    ordering_fields = ["created_at", "updated_at", "title"]

    def get_queryset(self):
        user = self.request.user
        return Task.objects.filter(
            Q(created_by=user) | Q(assigned_to=user)
        ).select_related("created_by", "assigned_to").distinct()

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    @action(detail=True, methods=["patch"], url_path="assign")
    def assign(self, request, pk=None):
        task = self.get_object()
        if task.created_by_id != request.user.id:
            return Response(
                {"detail": "Only the task creator can assign this task."},
                status=status.HTTP_403_FORBIDDEN,
            )
        serializer = TaskAssignSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        task.assigned_to = serializer.validated_data["assigned_to"]
        task.save(update_fields=["assigned_to", "updated_at"])
        return Response(TaskSerializer(task, context={"request": request}).data)
