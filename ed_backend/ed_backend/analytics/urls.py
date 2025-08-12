from django.urls import path
from .views import *

urlpatterns = [
    path('summary/', summary_view, name='analytics-summary'),
    path('trends/sessions/', daily_sessions_view, name='daily-sessions'),
    path('trends/conversions/', daily_conversions_view, name='daily-conversions'),
path('geo/countries/', top_countries_view, name='top-countries'),
    path('geo/cities/', top_cities_view, name='top-cities'),
path('traffic/sources/', utm_sources_view, name='utm-sources'),
    path('traffic/mediums/', utm_mediums_view, name='utm-mediums'),
    path('traffic/campaigns/', utm_campaigns_view, name='utm-campaigns'),
    path('traffic/referrers/', referrers_view, name='top-referrers'),
    path('engagement/pages/', top_pages_view, name='top-pages'),
    path('engagement/time-on-page/', avg_time_on_page_view, name='avg-time-on-page'),
    path('engagement/scroll-depth/', scroll_depth_view, name='scroll-depth'),
path('funnel/', funnel_view, name='conversion-funnel'),
    path('tech/devices/', device_breakdown_view, name='device-breakdown'),
    path('tech/browsers/',browser_breakdown_view, name='browser-breakdown'),
    path('tech/os/', os_breakdown_view, name='os-breakdown'),
path('track/session/', track_session, name='track-session'),
    path('track/pageview/', track_pageview, name='track-pageview'),
    path('track/event/', track_event, name='track-event'),
]
