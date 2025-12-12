import pytest
from django.urls import reverse
from rest_framework import status


@pytest.mark.django_db
class TestAuth:
    def test_register(self, api_client):
        response = api_client.post(
            reverse("users:register"),
            {
                "username": "newuser",
                "email": "new@example.com",
                "password": "securepass123",
                "password_confirm": "securepass123",
            },
        )
        assert response.status_code == status.HTTP_201_CREATED
        assert "token" in response.data

    def test_login(self, api_client, user):
        response = api_client.post(
            reverse("users:login"),
            {"username": "testuser", "password": "testpass123"},
        )
        assert response.status_code == status.HTTP_200_OK
        assert "token" in response.data

    def test_login_wrong_password(self, api_client, user):
        response = api_client.post(
            reverse("users:login"),
            {"username": "testuser", "password": "wrongpassword"},
        )
        assert response.status_code == status.HTTP_400_BAD_REQUEST

    def test_register_password_mismatch(self, api_client):
        response = api_client.post(
            reverse("users:register"),
            {
                "username": "newuser",
                "email": "new@example.com",
                "password": "password123",
                "password_confirm": "different123",
            },
        )
        assert response.status_code == status.HTTP_400_BAD_REQUEST
