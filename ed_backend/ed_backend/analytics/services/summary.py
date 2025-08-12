# analytics/services/summary.py

from analytics.models import Session, PageView, Event
from django.db.models import Count, Avg
from datetime import timedelta
from django.utils.timezone import now

def get_summary_metrics():
    total_sessions = Session.objects.count()
    total_pageviews = PageView.objects.count()
    total_events = Event.objects.count()
    total_conversions = Event.objects.filter(event_type='conversion').count()

    # Bounce Rate: Sessions with only 1 pageview
    bounced_sessions = Session.objects.annotate(pv_count=Count('pageviews')).filter(pv_count=1).count()
    bounce_rate = round((bounced_sessions / total_sessions) * 100, 2) if total_sessions > 0 else 0

    # Avg Session Duration (sum of durations / session count)
    session_durations = []
    sessions = Session.objects.prefetch_related('pageviews')
    for session in sessions:
        views = session.pageviews.order_by('enter_time')
        if views.count() >= 2:
            duration = (views.last().exit_time - views.first().enter_time).total_seconds()
            session_durations.append(duration)
    avg_session_duration = round(sum(session_durations) / len(session_durations), 2) if session_durations else 0

    return {
        "total_sessions": total_sessions,
        "total_pageviews": total_pageviews,
        "total_events": total_events,
        "total_conversions": total_conversions,
        "bounce_rate": bounce_rate,
        "avg_session_duration": avg_session_duration,
    }
