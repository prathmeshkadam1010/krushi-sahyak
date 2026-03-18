from django.contrib import admin
from .models import Scheme, MarketRate, Notification, State, EligibilityRule


@admin.register(Scheme)
class SchemeAdmin(admin.ModelAdmin):
    list_display = ['name_en', 'category', 'is_active', 'created_at']
    list_filter = ['category', 'is_active']
    search_fields = ['name_en', 'name_hi', 'description_en']
    list_editable = ['is_active']


@admin.register(MarketRate)
class MarketRateAdmin(admin.ModelAdmin):
    list_display = ['name', 'current_price', 'msp', 'trend', 'last_updated']
    list_filter = ['trend']
    search_fields = ['name', 'name_hi']


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ['title_en', 'notification_type', 'date', 'is_read']
    list_filter = ['notification_type', 'is_read', 'date']
    search_fields = ['title_en', 'title_hi']
    list_editable = ['is_read']


@admin.register(State)
class StateAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'is_active']
    list_editable = ['is_active']
    search_fields = ['name', 'code']


@admin.register(EligibilityRule)
class EligibilityRuleAdmin(admin.ModelAdmin):
    list_display = ['scheme', 'min_land', 'max_land', 'max_income', 'priority_score']
    list_filter = ['scheme']
    search_fields = ['scheme__name_en']
