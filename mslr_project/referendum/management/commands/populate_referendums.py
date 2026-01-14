from django.core.management.base import BaseCommand
from referendum.models import Referendum, ReferendumOption


class Command(BaseCommand):
    help = 'Populate referendums from the MySQL dump data'

    def handle(self, *args, **options):
        # Data from referendum.sql
        referendums_data = [
            {
                'title': 'Should Shangri-La pursue an expansion of its administrative boundaries to incorporate adjacent counties?',
                'description': 'This referendum asks whether Shangri-La should expand its administrative boundaries to include all adjacent counties.',
                'options': [
                    'Expand its boundaries to include all adjacent counties',
                    'Remain status quo'
                ]
            },
            {
                'title': 'Should Shangri-La prohibit cigarette sales',
                'description': 'This referendum asks whether Shangri-La should prohibit the sale of cigarettes within its boundaries.',
                'options': [
                    'Yes',
                    'No'
                ]
            }
        ]

        created_count = 0
        for ref_data in referendums_data:
            # Check if referendum already exists
            existing = Referendum.objects.filter(title=ref_data['title']).first()
            if existing:
                self.stdout.write(self.style.WARNING(f"Referendum already exists: {ref_data['title'][:50]}..."))
                continue

            # Create referendum
            referendum = Referendum.objects.create(
                title=ref_data['title'],
                description=ref_data['description'],
                status='draft'
            )

            # Create options
            for idx, option_text in enumerate(ref_data['options'], start=1):
                ReferendumOption.objects.create(
                    referendum=referendum,
                    option_text=option_text,
                    option_order=idx
                )

            created_count += 1
            self.stdout.write(self.style.SUCCESS(f"✓ Created referendum: {ref_data['title'][:50]}..."))

        self.stdout.write(self.style.SUCCESS(f"\nSuccessfully created {created_count} referendum(s)"))
        self.stdout.write(self.style.SUCCESS(f"Total referendums in database: {Referendum.objects.count()}"))
