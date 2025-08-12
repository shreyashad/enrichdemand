# analytics/services/funnel.py

from analytics.models import Session, PageView, Event
from django.db.models import Count

def get_funnel_stats():
    homepage_views = PageView.objects.filter(path='/').count()
    cta_clicks = Event.objects.filter(event_type='click', event_label='cta').count()
    contact_views = PageView.objects.filter(path='/contact').count()
    form_submits = Event.objects.filter(event_type='form_submit').count()

    return {
        "homepage_views": homepage_views,
        "cta_clicks": cta_clicks,
        "contact_views": contact_views,
        "form_submissions": form_submits,
    }
