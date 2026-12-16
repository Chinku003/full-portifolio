
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
import os


class Command(BaseCommand):
    help = "Create a live Django admin superuser"

    def handle(self, *args, **kwargs):
        User = get_user_model()

        username = os.environ.get("LIVE_ADMIN_USERNAME")
        email = os.environ.get("LIVE_ADMIN_EMAIL")
        password = os.environ.get("LIVE_ADMIN_PASSWORD")

        if not username or not email or not password:
            self.stdout.write(
                self.style.ERROR("Live admin environment variables are missing.")
            )
            return

        if User.objects.filter(username=username).exists():
            self.stdout.write("This admin account already exists.")
            return

        User.objects.create_superuser(
            username=username,
            email=email,
            password=password
        )

        self.stdout.write(
            self.style.SUCCESS("Live superuser created successfully.")
        )
