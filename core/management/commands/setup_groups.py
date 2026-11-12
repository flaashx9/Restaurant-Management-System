from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth.models import Group, User, Permission


GRUOPS = ["kitchen_staff", "reception_staff"]
DEFAULT_PASS = "ASDfasdfsfa"

class Command(BaseCommand):

    help = 'Creates Groups and User Objects in the database'

    def handle(self, *args, **options):

        for group_name in GRUOPS:
            group, created = Group.objects.get_or_create(
                name=group_name
            )
            user = User.objects.create_user(
                username=f"{group_name}@123",
                password=DEFAULT_PASS,
                email= "",
                first_name = group_name.title().split("_")[0],
                last_name = group_name.title().split("_")[1],
                is_staff = True
            )

            user.groups.add(group)



        self.stdout.write(self.style.SUCCESS("Done"))
