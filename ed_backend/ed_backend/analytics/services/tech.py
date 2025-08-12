# analytics/services/tech.py

from analytics.models import Session
from django.db.models import Count

def get_device_breakdown():
    return (
        Session.objects.values('device_type')
        .annotate(count=Count('id'))
        .order_by('-count')
    )

def get_os_breakdown():
    return (
        Session.objects.values('os')
        .annotate(count=Count('id'))
        .order_by('-count')
    )

def get_browser_breakdown():
    return (
        Session.objects.values('browser')
        .annotate(count=Count('id'))
        .order_by('-count')
    )
