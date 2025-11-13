from django.urls import path
from django.views.generic import RedirectView
from .views import (
    dashboard,
    AidRequestListView,
    AidRequestDetailView,
    AidRequestCreateView,
    ResourceListView
)

urlpatterns = [
    # Add this line - redirect root URL to dashboard
    path('', RedirectView.as_view(url='/dashboard/', permanent=True)),
    
    path('dashboard/', dashboard, name='dashboard'),
    
    # Aid requests - use consistent 'request-' prefix
    path('aidrequests/', AidRequestListView.as_view(), name='request-list'),
    path('aidrequests/<int:pk>/', AidRequestDetailView.as_view(), name='request-detail'),
    path('aidrequests/create/', AidRequestCreateView.as_view(), name='request-create'),
    
    path('resources/', ResourceListView.as_view(), name='resource-list'),
]