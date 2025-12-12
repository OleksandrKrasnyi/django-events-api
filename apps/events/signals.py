from django.conf import settings
from django.core.mail import send_mail
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import EventRegistration


@receiver(post_save, sender=EventRegistration)
def send_registration_confirmation_email(sender, instance, created, **kwargs):
    """Send confirmation email when a user registers for an event."""
    if not created:
        return

    user = instance.user
    event = instance.event

    send_mail(
        subject=f"Registration Confirmed: {event.title}",
        message=f"""Hello {user.first_name or user.username},

Your registration for "{event.title}" has been confirmed!

Event Details:
- Date: {event.date.strftime("%B %d, %Y at %H:%M")}
- Location: {event.location}

Thank you for registering!
""",
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user.email],
        fail_silently=True,
    )
