# analytics/services/geo.py

from analytics.models import Session
from django.db.models import Count

def get_top_countries(limit=10):
    return (
        Session.objects.values('country')
        .annotate(count=Count('id'))
        .order_by('-count')[:limit]
    )

def get_top_cities(limit=10):
    return (
        Session.objects.values('city')
        .annotate(count=Count('id'))
        .order_by('-count')[:limit]
    )
