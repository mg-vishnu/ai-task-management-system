from .models import ActivityLog


def create_log(user, action, details=""):

    ActivityLog.objects.create(
        user=user,
        action=action,
        details=details
    )