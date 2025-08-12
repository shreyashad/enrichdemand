from rest_framework.decorators import api_view
from rest_framework.response import Response
from analytics.services.traffic import (
    get_utm_sources,
    get_utm_mediums,
    get_utm_campaigns,
    get_top_referrers,
)

@api_view(['GET'])
def utm_sources_view(request):
    data = get_utm_sources()
    return Response(data)

@api_view(['GET'])
def utm_mediums_view(request):
    data = get_utm_mediums()
    return Response(data)

@api_view(['GET'])
def utm_campaigns_view(request):
    data = get_utm_campaigns()
    return Response(data)

@api_view(['GET'])
def referrers_view(request):
    data = get_top_referrers()
    return Response(data)

from rest_framework.decorators import api_view
from rest_framework.response import Response
from analytics.services.engagement import (
    get_top_pages,
    get_avg_time_per_page,
    get_scroll_depth_stats,
)

@api_view(['GET'])
def top_pages_view(request):
    data = get_top_pages()
    return Response(data)

@api_view(['GET'])
def avg_time_on_page_view(request):
    data = get_avg_time_per_page()
    return Response(data)

@api_view(['GET'])
def scroll_depth_view(request):
    data = get_scroll_depth_stats()
    return Response(data)


from rest_framework.decorators import api_view
from rest_framework.response import Response
from analytics.services.funnel import get_funnel_stats

@api_view(['GET'])
def funnel_view(request):
    data = get_funnel_stats()
    return Response(data)


from rest_framework.decorators import api_view
from rest_framework.response import Response
from analytics.services.tech import (
    get_device_breakdown,
    get_browser_breakdown,
    get_os_breakdown,
)

@api_view(['GET'])
def device_breakdown_view(request):
    data = get_device_breakdown()
    return Response(data)

@api_view(['GET'])
def browser_breakdown_view(request):
    data = get_browser_breakdown()
    return Response(data)

@api_view(['GET'])
def os_breakdown_view(request):
    data = get_os_breakdown()
    return Response(data)



# analytics/views/tracking.py

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from analytics.serializers.tracking_serializers import (
    SessionTrackingSerializer,
    PageViewTrackingSerializer,
    EventTrackingSerializer,
)

@api_view(['POST'])
def track_session(request):
    serializer = SessionTrackingSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"status": "session recorded"}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def track_pageview(request):
    serializer = PageViewTrackingSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"status": "pageview recorded"}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def track_event(request):
    serializer = EventTrackingSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"status": "event recorded"}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
