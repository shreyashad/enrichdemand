# analytics/services/traffic.py

from analytics.models import Session
from django.db.models import Count

def get_utm_sources():
    return (
        Session.objects.values('utm_source')
        .annotate(count=Count('id'))
        .order_by('-count')
    )

def get_utm_mediums():
    return (
        Session.objects.values('utm_medium')
        .annotate(count=Count('id'))
        .order_by('-count')
    )

def get_utm_campaigns():
    return (
        Session.objects.values('utm_campaign')
        .annotate(count=Count('id'))
        .order_by('-count')
    )

def get_top_referrers():
    return (
        Session.objects.values('referrer')
        .annotate(count=Count('id'))
        .order_by('-count')
    )

