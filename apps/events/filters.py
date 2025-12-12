import django_filters

from .models import Event


class EventFilter(django_filters.FilterSet):
    """Filter for Event model."""

    date_from = django_filters.DateTimeFilter(field_name="date", lookup_expr="gte")
    date_to = django_filters.DateTimeFilter(field_name="date", lookup_expr="lte")
    location = django_filters.CharFilter(field_name="location", lookup_expr="icontains")
    title = django_filters.CharFilter(field_name="title", lookup_expr="icontains")

    class Meta:
        model = Event
        fields = ["date_from", "date_to", "location", "title"]
