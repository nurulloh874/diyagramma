from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from dashboard.models import Client
from django.utils import timezone
from datetime import timedelta

class Command(BaseCommand):
    help = "Create a user with client profile and optional license expiry days"

    def add_arguments(self, parser):
        parser.add_argument('username')
        parser.add_argument('password')
        parser.add_argument('--email', default='')
        parser.add_argument('--company', default='')
        parser.add_argument('--phone', default='')
        parser.add_argument('--days', type=int, default=365, help='License valid for N days')

    def handle(self, *args, **options):
        username = options['username']
        password = options['password']
        email = options['email']
        company = options['company']
        phone = options['phone']
        days = options['days']

        if User.objects.filter(username=username).exists():
            self.stdout.write(self.style.ERROR('User already exists'))
            return

        user = User.objects.create_user(username=username, password=password, email=email)
        client = Client.objects.get(user=user)
        client.company_name = company
        client.phone = phone
        client.license_created = timezone.now()
        client.license_expires = timezone.now() + timedelta(days=days)
        client.license_active = True
        client.save()
        self.stdout.write(self.style.SUCCESS(f'Created {username} with license {client.license_key}'))
