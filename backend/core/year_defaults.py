from django.utils import timezone


def current_year() -> int:
    return timezone.now().year
