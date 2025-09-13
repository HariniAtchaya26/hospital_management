from django.db.models.signals import post_save, post_delete
from django.contrib.auth.signals import user_logged_in
from django.dispatch import receiver
from .models import ActionLog, LoginHistory
from django.utils import timezone
from django.contrib.contenttypes.models import ContentType

@receiver(post_save)
def log_save(sender, instance, created, **kwargs):
    # ignore logging for ActionLog/LoginHistory themselves
    if sender._meta.app_label == 'analytics' and sender.__name__ in ('ActionLog','LoginHistory'):
        return
    user = getattr(instance, '_action_user', None)  # optionally set by view
    action = 'create' if created else 'update'
    ActionLog.objects.create(user=user, action=action,
                             model_name=sender.__name__,
                             object_id=str(getattr(instance, 'pk', '')),
                             changes=None)

@receiver(post_delete)
def log_delete(sender, instance, **kwargs):
    if sender._meta.app_label == 'analytics' and sender.__name__ in ('ActionLog','LoginHistory'):
        return
    user = getattr(instance, '_action_user', None)
    ActionLog.objects.create(user=user, action='delete',
                             model_name=sender.__name__,
                             object_id=str(getattr(instance,'pk','')))
@receiver(user_logged_in)
def record_login(sender, user, request, **kwargs):
    ip = request.META.get('REMOTE_ADDR') or ''
    ua = request.META.get('HTTP_USER_AGENT','')[:300]
    LoginHistory.objects.create(user=user, ip_address=ip, user_agent=ua, successful=True)
