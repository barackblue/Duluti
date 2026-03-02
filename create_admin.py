import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Duluti_Node.settings")
django.setup()

from django.contrib.auth.models import User

username = os.environ.get("ADMIN_USERNAME")
email = os.environ.get("ADMIN_EMAIL")
password = os.environ.get("ADMIN_PASSWORD")

if not User.objects.filter(username=username).exists():
    User.objects.create_superuser(username, email, password)
    print("Superuser created.")
else:
    print("Superuser already exists.")
