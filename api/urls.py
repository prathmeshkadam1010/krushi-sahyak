from django.urls import path
from . import views

urlpatterns = [
    # Scheme endpoints
    path('schemes/', views.scheme_list, name='scheme-list'),
    path('schemes/<int:pk>/', views.scheme_detail, name='scheme-detail'),
    path('schemes/search/', views.search_schemes, name='scheme-search'),
    
    # Market rates endpoints
    path('market-rates/', views.market_rate_list, name='market-rate-list'),
    
    # Notification endpoints
    path('notifications/', views.notification_list, name='notification-list'),
    path('notifications/<int:pk>/read/', views.mark_notification_read, name='notification-read'),
    
    # State endpoints
    path('states/', views.state_list, name='state-list'),
    
    # Eligibility endpoints
    path('eligibility/check/', views.check_eligibility, name='eligibility-check'),
]
