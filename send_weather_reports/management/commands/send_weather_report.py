from django.core.management import BaseCommand

from send_weather_reports.services import send_weather_to_active_subscriptions


class Command(BaseCommand):
    help = "Sends weather reports to active subscriptions and prints number of subscriptions"
    def handle(self, *args, **options):
        num_of_subscriptions = send_weather_to_active_subscriptions()
        self.stdout.write(
            self.style.SUCCESS(f"Successfully sent weather report(s) to {num_of_subscriptions} subscriptions")
        )