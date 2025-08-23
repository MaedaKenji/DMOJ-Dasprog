from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from judge.models import Profile


class Command(BaseCommand):
    help = 'Create missing profiles for users that don\'t have them'

    def add_arguments(self, parser):
        parser.add_argument(
            '--dry-run',
            action='store_true',
            help='Show what would be done without actually doing it',
        )

    def handle(self, *args, **options):
        dry_run = options['dry_run']
        
        # Find users without profiles
        users_without_profiles = User.objects.filter(profile__isnull=True)
        
        count = users_without_profiles.count()
        
        if count == 0:
            self.stdout.write(
                self.style.SUCCESS('All users already have profiles!')
            )
            return
        
        self.stdout.write(
            f'Found {count} users without profiles:'
        )
        
        for user in users_without_profiles:
            self.stdout.write(f'  - {user.username} (ID: {user.id})')
            
            if not dry_run:
                try:
                    profile = Profile.objects.create(user=user)
                    self.stdout.write(
                        self.style.SUCCESS(f'    ✓ Created profile with ID: {profile.id}')
                    )
                except Exception as e:
                    self.stdout.write(
                        self.style.ERROR(f'    ✗ Error creating profile: {e}')
                    )
        
        if dry_run:
            self.stdout.write(
                self.style.WARNING(
                    f'\nDry run complete. Run without --dry-run to actually create {count} profiles.'
                )
            )
        else:
            self.stdout.write(
                self.style.SUCCESS(f'\nCompleted! Created profiles for {count} users.')
            )