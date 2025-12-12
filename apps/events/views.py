from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.response import Response

from .filters import EventFilter
from .models import Event, EventRegistration
from .permissions import IsOrganizerOrReadOnly
from .serializers import (
    EventCreateUpdateSerializer,
    EventRegistrationSerializer,
    EventSerializer,
)


class EventViewSet(viewsets.ModelViewSet):
    """ViewSet for Event CRUD operations."""

    queryset = Event.objects.select_related("organizer")
    permission_classes = [IsAuthenticatedOrReadOnly, IsOrganizerOrReadOnly]
    filterset_class = EventFilter
    search_fields = ["title", "description"]
    ordering_fields = ["date", "created_at", "title"]
    ordering = ["-date"]

    def get_serializer_class(self):
        if self.action in ["list", "retrieve"]:
            return EventSerializer
        return EventCreateUpdateSerializer

    @action(detail=True, methods=["post"], permission_classes=[IsAuthenticated])
    def register(self, request, pk=None):
        """Register the current user for this event."""
        event = self.get_object()
        user = request.user

        if EventRegistration.objects.filter(event=event, user=user).exists():
            return Response(
                {"detail": "You are already registered for this event."}, status=status.HTTP_400_BAD_REQUEST
            )

        registration = EventRegistration.objects.create(event=event, user=user)
        serializer = EventRegistrationSerializer(registration)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
