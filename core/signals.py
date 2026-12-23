from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Profile
import time
import threading


@receiver(post_save, sender=User)
def user_created(sender, instance, created, **kwargs):

    if created:
        print("Signal started")

        instance.signal_thread_id = threading.get_ident()

        print("Signal thread ID:", instance.signal_thread_id)

        time.sleep(3)

        Profile.objects.create(user=instance)

        print("Profile created")

        print("Signal finished")