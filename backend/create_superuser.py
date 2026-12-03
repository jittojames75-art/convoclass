import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'convosis_backend.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

username = os.environ.get('DJANGO_SUPERUSER_USERNAME')
email = os.environ.get('DJANGO_SUPERUSER_EMAIL')
password = os.environ.get('DJANGO_SUPERUSER_PASSWORD')

if not all((username, email, password)):
    raise SystemExit(
        'Set DJANGO_SUPERUSER_USERNAME, DJANGO_SUPERUSER_EMAIL, and '
        'DJANGO_SUPERUSER_PASSWORD before running this script.'
    )

if User.objects.filter(username=username).exists():
    raise SystemExit(f'Superuser {username!r} already exists; no changes made.')

User.objects.create_superuser(username, email, password)
print(f'Superuser created: username={username}')

