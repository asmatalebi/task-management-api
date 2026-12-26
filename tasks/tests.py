from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Task

User = get_user_model()

class TaskAPITests(APITestCase):
    def setUp(self):
        self.creator = User.objects.create_user(username="creator", password="StrongPass123!")
        self.assignee = User.objects.create_user(username="assignee", password="StrongPass123!")
        self.other = User.objects.create_user(username="other", password="StrongPass123!")
        self.task = Task.objects.create(
            title="Test task", created_by=self.creator, assigned_to=self.assignee
        )

    def test_creator_can_create_task(self):
        self.client.force_authenticate(self.creator)
        response = self.client.post("/api/tasks/", {
            "title": "New task", "description": "Description",
            "assigned_to_id": self.assignee.id
        }, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["created_by"]["id"], self.creator.id)

    def test_assignee_can_change_status(self):
        self.client.force_authenticate(self.assignee)
        response = self.client.patch(
            f"/api/tasks/{self.task.id}/", {"status": "completed"}, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.task.refresh_from_db()
        self.assertEqual(self.task.status, "completed")

    def test_assignee_cannot_change_title(self):
        self.client.force_authenticate(self.assignee)
        response = self.client.patch(
            f"/api/tasks/{self.task.id}/", {"title": "Changed"}, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_unrelated_user_cannot_see_task(self):
        self.client.force_authenticate(self.other)
        response = self.client.get(f"/api/tasks/{self.task.id}/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_creator_can_assign_task(self):
        self.client.force_authenticate(self.creator)
        response = self.client.patch(
            f"/api/tasks/{self.task.id}/assign/",
            {"assigned_to_id": self.other.id}, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.task.refresh_from_db()
        self.assertEqual(self.task.assigned_to_id, self.other.id)

    def test_creator_can_unassign_task(self):
        self.client.force_authenticate(self.creator)
        response = self.client.patch(
            f"/api/tasks/{self.task.id}/", {"assigned_to_id": None}, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.task.refresh_from_db()
        self.assertIsNone(self.task.assigned_to_id)

    def test_filter_by_status_and_assignee(self):
        Task.objects.create(title="Done", created_by=self.creator, status="completed")
        self.client.force_authenticate(self.creator)
        response = self.client.get("/api/tasks/?status=completed")
        self.assertEqual(response.data["count"], 1)
        response = self.client.get(f"/api/tasks/?assigned_to={self.assignee.id}")
        self.assertEqual(response.data["count"], 1)

    def test_assignee_cannot_delete_task(self):
        self.client.force_authenticate(self.assignee)
        response = self.client.delete(f"/api/tasks/{self.task.id}/")
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_register_and_login(self):
        data = {"username": "newuser", "password": "Zx!93kLmqP", "password_confirm": "Zx!93kLmqP"}
        response = self.client.post("/api/auth/register/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        response = self.client.post("/api/auth/login/", data, format="json")
        self.assertIn("access", response.data)

