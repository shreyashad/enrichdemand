# apps/analytics/models.py
import uuid
from django.db import models

# Create your models here.



class Session(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    session_id = models.CharField(max_length=255, unique=True)
    ip_address = models.GenericIPAddressField()
    user_agent = models.TextField()
    referrer = models.URLField(blank=True, null=True)
    landing_page = models.CharField(max_length=500)

    # Device Info
    device_type = models.CharField(max_length=100, blank=True, null=True)
    os = models.CharField(max_length=100, blank=True, null=True)
    browser = models.CharField(max_length=100, blank=True, null=True)
    screen_resolution = models.CharField(max_length=50, blank=True, null=True)
    language = models.CharField(max_length=20, blank=True, null=True)

    # Geo Info
    country = models.CharField(max_length=100, blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)

    # UTM Tracking
    utm_source = models.CharField(max_length=100, blank=True, null=True)
    utm_medium = models.CharField(max_length=100, blank=True, null=True)
    utm_campaign = models.CharField(max_length=100, blank=True, null=True)

    # Session Timing
    created_at = models.DateTimeField(auto_now_add=True)
    last_seen = models.DateTimeField(auto_now=True)  # update on each pageview/event


class PageView(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    session = models.ForeignKey(Session, on_delete=models.CASCADE, related_name='pageviews')
    path = models.CharField(max_length=500)
    scroll_percentage = models.IntegerField(null=True, blank=True)  # 25, 50, 75, 100
    enter_time = models.DateTimeField()
    exit_time = models.DateTimeField(null=True, blank=True)

    def duration(self):
        if self.exit_time:
            return (self.exit_time - self.enter_time).total_seconds()
        return None


class Event(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    session = models.ForeignKey(Session, on_delete=models.CASCADE, related_name='events')
    event_type = models.CharField(max_length=100)  # e.g. "click", "form_submit", "scroll", "download"
    event_label = models.CharField(max_length=255, blank=True, null=True)
    event_data = models.JSONField(blank=True, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)