import json
from rest_framework import serializers
from .models import Scheme, MarketRate, Notification, State, EligibilityRule, WeatherData, WeatherForecast, WeatherSearchHistory


class SchemeSerializer(serializers.ModelSerializer):
    """Serializer for Scheme model"""
    name = serializers.SerializerMethodField()
    description = serializers.SerializerMethodField()
    eligibility = serializers.SerializerMethodField()
    benefits = serializers.SerializerMethodField()
    documents = serializers.SerializerMethodField()
    apply = serializers.SerializerMethodField()
    
    class Meta:
        model = Scheme
        fields = [
            'id', 'name', 'description', 'category', 'icon',
            'eligibility', 'benefits', 'documents', 'apply', 'website', 'is_active'
        ]
    
    def get_name(self, obj):
        lang = self.context.get('language', 'en')
        return str(obj.name_hi) if lang == 'hi' else str(obj.name_en)
    
    def get_description(self, obj):
        lang = self.context.get('language', 'en')
        return str(obj.description_hi) if lang == 'hi' else str(obj.description_en)
    
    def get_eligibility(self, obj):
        lang = self.context.get('language', 'en')
        return str(obj.eligibility_hi) if lang == 'hi' else str(obj.eligibility_en)
    
    def get_benefits(self, obj):
        lang = self.context.get('language', 'en')
        benefits = obj.benefits_hi if lang == 'hi' else obj.benefits_en
        if isinstance(benefits, str):
            try:
                return json.loads(benefits)
            except:
                return [benefits]
        return benefits if benefits else []
    
    def get_documents(self, obj):
        lang = self.context.get('language', 'en')
        docs = obj.documents_hi if lang == 'hi' else obj.documents_en
        if isinstance(docs, str):
            try:
                return json.loads(docs)
            except:
                return [docs]
        return docs if docs else []
    
    def get_apply(self, obj):
        lang = self.context.get('language', 'en')
        return str(obj.apply_hi) if lang == 'hi' else str(obj.apply_en)


class MarketRateSerializer(serializers.ModelSerializer):
    """Serializer for MarketRate model"""
    name_display = serializers.SerializerMethodField()
    
    class Meta:
        model = MarketRate
        fields = [
            'id', 'name', 'name_hi', 'name_display', 'icon', 'unit',
            'current_price', 'previous_price', 'msp', 'trend', 'last_updated'
        ]
    
    def get_name_display(self, obj):
        lang = self.context.get('language', 'en')
        return obj.name_hi if lang == 'hi' else obj.name


class NotificationSerializer(serializers.ModelSerializer):
    """Serializer for Notification model"""
    title = serializers.SerializerMethodField()
    description = serializers.SerializerMethodField()
    
    class Meta:
        model = Notification
        fields = [
            'id', 'title', 'description', 'notification_type',
            'date', 'is_read', 'created_at'
        ]
    
    def get_title(self, obj):
        lang = self.context.get('language', 'en')
        return obj.title_hi if lang == 'hi' else obj.title_en
    
    def get_description(self, obj):
        lang = self.context.get('language', 'en')
        return obj.description_hi if lang == 'hi' else obj.description_en


class StateSerializer(serializers.ModelSerializer):
    """Serializer for State model"""
    class Meta:
        model = State
        fields = ['id', 'name', 'code']


class EligibilityRuleSerializer(serializers.ModelSerializer):
    """Serializer for EligibilityRule model"""
    scheme_name = serializers.SerializerMethodField()
    
    class Meta:
        model = EligibilityRule
        fields = [
            'id', 'scheme', 'scheme_name', 'min_land', 'max_land',
            'max_income', 'categories', 'farmer_types',
            'woman_farmer_required', 'bpl_required', 'priority_score'
        ]
    
    def get_scheme_name(self, obj):
        lang = self.context.get('language', 'en')
        return obj.scheme.name_hi if lang == 'hi' else obj.scheme.name_en


class EligibilityCheckSerializer(serializers.Serializer):
    """Serializer for eligibility check request"""
    state = serializers.CharField(max_length=5)
    category = serializers.CharField(max_length=20)
    land = serializers.DecimalField(max_digits=10, decimal_places=2)
    income = serializers.DecimalField(max_digits=12, decimal_places=2)
    farmer_type = serializers.CharField(max_length=20)
    woman_farmer = serializers.BooleanField(required=False, default=False)
    bpl_card = serializers.BooleanField(required=False, default=False)
    differently_abled = serializers.BooleanField(required=False, default=False)


class EligibilityResultSerializer(serializers.Serializer):
    """Serializer for eligibility check result"""
    scheme = SchemeSerializer()
    match_percentage = serializers.IntegerField()


class WeatherDataSerializer(serializers.ModelSerializer):
    """Serializer for current weather data"""
    class Meta:
        model = WeatherData
        fields = [
            'id', 'location', 'latitude', 'longitude', 'temperature', 'feels_like',
            'humidity', 'pressure', 'wind_speed', 'wind_direction', 'visibility',
            'cloud_coverage', 'rain_probability', 'rainfall', 'condition',
            'condition_icon', 'sunrise', 'sunset', 'uv_index', 'last_updated'
        ]


class WeatherForecastSerializer(serializers.ModelSerializer):
    """Serializer for weather forecast"""
    class Meta:
        model = WeatherForecast
        fields = [
            'id', 'location', 'date', 'temp_max', 'temp_min', 'humidity',
            'wind_speed', 'rain_probability', 'rainfall', 'condition',
            'condition_icon', 'sunrise', 'sunset'
        ]


class WeatherSearchHistorySerializer(serializers.ModelSerializer):
    """Serializer for weather search history"""
    class Meta:
        model = WeatherSearchHistory
        fields = ['id', 'location', 'latitude', 'longitude', 'searched_at']
