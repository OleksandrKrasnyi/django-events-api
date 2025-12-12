from rest_framework import serializers

from apps.users.serializers import UserSerializer

from .models import Event, EventRegistration


class EventSerializer(serializers.ModelSerializer):
    """Serializer for event list and detail views."""

    organizer = UserSerializer(read_only=True)

    class Meta:
        model = Event
        fields = [
            "id",
            "title",
            "description",
            "date",
            "location",
            "organizer",
            "created_at",
            "updated_at",
        ]


class EventCreateUpdateSerializer(serializers.ModelSerializer):
    """Serializer for creating and updating events."""

    class Meta:
        model = Event
        fields = ["title", "description", "date", "location"]

    def create(self, validated_data):
        validated_data["organizer"] = self.context["request"].user
        return super().create(validated_data)


class EventRegistrationSerializer(serializers.ModelSerializer):
    """Serializer for event registration."""

    user = UserSerializer(read_only=True)

    class Meta:
        model = EventRegistration
        fields = ["id", "event", "user", "registered_at"]
        read_only_fields = ["id", "user", "registered_at"]
