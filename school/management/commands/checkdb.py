
from django.core.management.base import BaseCommand, CommandError
from django.db import connection
from django.db.utils import OperationalError

from school.models import Student


class Command(BaseCommand):
    help = "Test the database connection."

    def handle(self, *args, **options):
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT VERSION();")
                version = cursor.fetchone()[0]

            engine = connection.vendor
            database = connection.settings_dict["NAME"]
            student_count = Student.objects.count()

            self.stdout.write(f"Engine:   {engine}")
            self.stdout.write(f"Database: {database}")
            self.stdout.write(f"Version:  {version}")
            self.stdout.write(f"Students: {student_count}")

        except OperationalError as error:
            raise CommandError(f"Connection failed: {error}")
