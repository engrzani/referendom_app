from django.core.management.base import BaseCommand
from referendum.models import ShangriLaCitizenCode


class Command(BaseCommand):
    help = 'Populate database with valid Shangri-La Citizen Codes'

    def handle(self, *args, **kwargs):
        # List of valid SCCs from the coursework document
        valid_sccs = [
            '1AZN0FXJVM',
            'JOV50TOSYR',
            'SDUBJ5IOYB',
            'YFUVLYBQZR',
            'IGBQET8OOY',
            'R2ZHBUYO2V',
            'Z9HOC1LF4X',
            '9IJKHGHJK4',
            'N5J53QK9FO',
            'ZDN06T01V9',
            '4XRDN9O4AW',
            '921664ML8D',
            'A546AKU16A',
            'V0GB2G690L',
            '12EOU5RGVX',
            '0IXYCAH8UW',
            'GKJ3K1YBGE',
            '46HJV9KH1F',
            'S6K3AV3IVR',
            'IKKSZYJTSH',
        ]
        
        created_count = 0
        for scc in valid_sccs:
            obj, created = ShangriLaCitizenCode.objects.get_or_create(code=scc)
            if created:
                created_count += 1
                self.stdout.write(self.style.SUCCESS(f'Created SCC: {scc}'))
            else:
                self.stdout.write(self.style.WARNING(f'SCC already exists: {scc}'))
        
        self.stdout.write(self.style.SUCCESS(f'\nSuccessfully created {created_count} new SCCs'))
        self.stdout.write(self.style.SUCCESS(f'Total SCCs in database: {ShangriLaCitizenCode.objects.count()}'))
