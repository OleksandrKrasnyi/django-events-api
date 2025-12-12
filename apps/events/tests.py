from datetime import timedelta

import pytest
from django.urls import reverse
from django.utils import timezone
from rest_framework import status

from apps.users.models import User

from .models import Event, EventRegistration


@pytest.fixture
def other_user(db):
    return User.objects.create_user(
        username="otheruser",
        email="other@example.com",
        password="testpass123",
    )


@pytest.fixture
def event(db, user):
    return Event.objects.create(
        title="Test Event",
        description="Test description",
        date=timezone.now() + timedelta(days=30),
        location="Test Location",
        organizer=user,
    )


@pytest.fixture
def event_by_other(db, other_user):
    return Event.objects.create(
        title="Other Event",
        description="Other description",
        date=timezone.now() + timedelta(days=60),
        location="Other Location",
        organizer=other_user,
    )


@pytest.mark.django_db
class TestEvents:
    def test_list_events(self, api_client, event):
        response = api_client.get(reverse("events:event-list"))
        assert response.status_code == status.HTTP_200_OK

    def test_create_event(self, authenticated_client):
        response = authenticated_client.post(
            reverse("events:event-list"),
            {
                "title": "New Event",
                "description": "Description",
                "date": (timezone.now() + timedelta(days=10)).isoformat(),
                "location": "Location",
            },
        )
        assert response.status_code == status.HTTP_201_CREATED

    def test_update_event_as_organizer(self, authenticated_client, event):
        response = authenticated_client.patch(
            reverse("events:event-detail", args=[event.id]),
            {"title": "Updated"},
        )
        assert response.status_code == status.HTTP_200_OK

    def test_update_event_as_non_organizer(self, authenticated_client, event_by_other):
        response = authenticated_client.patch(
            reverse("events:event-detail", args=[event_by_other.id]),
            {"title": "Updated"},
        )
        assert response.status_code == status.HTTP_403_FORBIDDEN

    def test_delete_event_as_organizer(self, authenticated_client, event):
        response = authenticated_client.delete(reverse("events:event-detail", args=[event.id]))
        assert response.status_code == status.HTTP_204_NO_CONTENT

    def test_delete_event_as_non_organizer(self, authenticated_client, event_by_other):
        response = authenticated_client.delete(reverse("events:event-detail", args=[event_by_other.id]))
        assert response.status_code == status.HTTP_403_FORBIDDEN

    def test_create_event_unauthenticated(self, api_client):
        response = api_client.post(
            reverse("events:event-list"),
            {
                "title": "New Event",
                "description": "Description",
                "date": (timezone.now() + timedelta(days=10)).isoformat(),
                "location": "Location",
            },
        )
        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_filter_events_by_title(self, api_client, event, event_by_other):
        response = api_client.get(reverse("events:event-list"), {"title": "Test"})
        assert response.status_code == status.HTTP_200_OK
        assert len(response.data["results"]) == 1
        assert response.data["results"][0]["title"] == "Test Event"

    def test_search_events(self, api_client, event, event_by_other):
        response = api_client.get(reverse("events:event-list"), {"search": "Other"})
        assert response.status_code == status.HTTP_200_OK
        assert len(response.data["results"]) == 1


@pytest.mark.django_db
class TestEventRegistration:
    def test_register_for_event(self, authenticated_client, event_by_other):
        response = authenticated_client.post(reverse("events:event-register", args=[event_by_other.id]))
        assert response.status_code == status.HTTP_201_CREATED

    def test_register_twice_fails(self, authenticated_client, event_by_other, user):
        EventRegistration.objects.create(event=event_by_other, user=user)
        response = authenticated_client.post(reverse("events:event-register", args=[event_by_other.id]))
        assert response.status_code == status.HTTP_400_BAD_REQUEST
