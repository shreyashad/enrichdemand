# analytics/services/trends.py

from analytics.models import Session, Event
from django.db.models.functions import TruncDay, TruncWeek
from django.db.models import Count
from datetime import timedelta
from django.utils.timezone import now

def get_daily_sessions(days=30):
    return (
        Session.objects.filter(created_at__gte=now() - timedelta(days=days))
        .annotate(day=TruncDay('created_at'))
        .values('day')
        .annotate(count=Count('id'))
        .order_by('day')
    )

def get_daily_conversions(days=30):
    return (
        Event.objects.filter(event_type='conversion', timestamp__gte=now() - timedelta(days=days))
        .annotate(day=TruncDay('timestamp'))
        .values('day')
        .annotate(count=Count('id'))
        .order_by('day')
    )
