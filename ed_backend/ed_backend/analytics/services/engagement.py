# analytics/services/engagement.py

from analytics.models import PageView, Event
from django.db.models import Count, Avg

def get_top_pages(limit=10):
    return (
        PageView.objects.values('path')
        .annotate(view_count=Count('id'))
        .order_by('-view_count')[:limit]
    )

def get_avg_time_per_page():
    return (
        PageView.objects.exclude(exit_time__isnull=True)
        .values('path')
        .annotate(avg_duration=Avg('duration'))
        .order_by('-avg_duration')
    )

def get_scroll_depth_stats():
    return (
        Event.objects.filter(event_type='scroll')
        .values('event_data__scroll_percent')
        .annotate(count=Count('id'))
        .order_by('-count')
    )
