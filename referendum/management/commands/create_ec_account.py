from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from referendum.models import ElectionCommission


class Command(BaseCommand):
    help = 'Create the default Election Commission account'

    def handle(self, *args, **kwargs):
        ec_email = 'ec@referendum.gov.sr'
        ec_password = 'Shangrilavote&2025@'
        
        # Check if EC account already exists
        if User.objects.filter(email=ec_email).exists():
            self.stdout.write(self.style.WARNING(f'EC account already exists: {ec_email}'))
            return
        
        # Create EC user
        user = User.objects.create_user(
            username=ec_email,
            email=ec_email,
            password=ec_password
        )
        user.is_staff = True
        user.save()
        
        # Create EC profile
        ec = ElectionCommission.objects.create(user=user)
        
        self.stdout.write(self.style.SUCCESS(f'Successfully created EC account'))
        self.stdout.write(self.style.SUCCESS(f'Email: {ec_email}'))
        self.stdout.write(self.style.SUCCESS(f'Password: {ec_password}'))
