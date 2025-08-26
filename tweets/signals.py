# tweets/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Tweet
from history.models import History
from django.utils import timezone


@receiver(post_save, sender=Tweet)
def create_history_on_tweet_creation(sender, instance, created, **kwargs):
    if created:
        user = instance.user
        content = instance.content
        date = timezone.now()
        summary = f"User {user.username} Created tweet with a content of '{content}' at {date}"

        History.objects.create(
            user=user,
            method='POST',
            tweet=instance,
            date=date,
            summary=summary
        )