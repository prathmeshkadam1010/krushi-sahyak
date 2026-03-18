from django.db import models


class Scheme(models.Model):
    """Government schemes for farmers"""
    CATEGORY_CHOICES = [
        ('pm-kisan', 'PM-KISAN'),
        ('crop-insurance', 'Crop Insurance'),
        ('farm-loans', 'Farm Loans'),
        ('subsidies', 'Subsidies'),
        ('storage', 'Storage'),
        ('marketing', 'Marketing'),
    ]
    
    name_en = models.CharField(max_length=200, verbose_name="Name (English)")
    name_hi = models.CharField(max_length=200, verbose_name="Name (Hindi)")
    description_en = models.TextField(verbose_name="Description (English)")
    description_hi = models.TextField(verbose_name="Description (Hindi)")
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    icon = models.CharField(max_length=10, default="💰")
    eligibility_en = models.TextField(verbose_name="Eligibility (English)")
    eligibility_hi = models.TextField(verbose_name="Eligibility (Hindi)")
    benefits_en = models.JSONField(verbose_name="Benefits (English)")
    benefits_hi = models.JSONField(verbose_name="Benefits (Hindi)")
    documents_en = models.JSONField(verbose_name="Documents (English)")
    documents_hi = models.JSONField(verbose_name="Documents (Hindi)")
    apply_en = models.TextField(verbose_name="How to Apply (English)")
    apply_hi = models.TextField(verbose_name="How to Apply (Hindi)")
    website = models.URLField(max_length=200, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Scheme"
        verbose_name_plural = "Schemes"
        ordering = ['id']
    
    def __str__(self):
        return self.name_en


class MarketRate(models.Model):
    """Market rates for agricultural commodities"""
    name = models.CharField(max_length=100)
    name_hi = models.CharField(max_length=100, verbose_name="Name (Hindi)")
    icon = models.CharField(max_length=10, default="🌾")
    unit = models.CharField(max_length=50, default="quintal")
    current_price = models.DecimalField(max_digits=10, decimal_places=2)
    previous_price = models.DecimalField(max_digits=10, decimal_places=2)
    msp = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    trend = models.CharField(max_length=10, choices=[
        ('up', 'Up'),
        ('down', 'Down'),
        ('stable', 'Stable'),
    ], default='stable')
    last_updated = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Market Rate"
        verbose_name_plural = "Market Rates"
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Notification(models.Model):
    """Notifications and updates for farmers"""
    TYPE_CHOICES = [
        ('new', 'New'),
        ('update', 'Update'),
        ('alert', 'Alert'),
    ]
    
    title_en = models.CharField(max_length=200, verbose_name="Title (English)")
    title_hi = models.CharField(max_length=200, verbose_name="Title (Hindi)")
    description_en = models.TextField(verbose_name="Description (English)")
    description_hi = models.TextField(verbose_name="Description (Hindi)")
    notification_type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='new')
    date = models.DateField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Notification"
        verbose_name_plural = "Notifications"
        ordering = ['-date', '-created_at']
    
    def __str__(self):
        return self.title_en


class State(models.Model):
    """Indian states for eligibility checker"""
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=5, unique=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        verbose_name = "State"
        verbose_name_plural = "States"
        ordering = ['name']
    
    def __str__(self):
        return self.name


class EligibilityRule(models.Model):
    """Eligibility rules for schemes"""
    scheme = models.ForeignKey(Scheme, on_delete=models.CASCADE, related_name='eligibility_rules')
    min_land = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    max_land = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    max_income = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    categories = models.JSONField(default=list)  # ['general', 'obc', 'sc', 'st']
    farmer_types = models.JSONField(default=list)  # ['marginal', 'small', 'large']
    woman_farmer_required = models.BooleanField(default=False)
    bpl_required = models.BooleanField(default=False)
    priority_score = models.IntegerField(default=50)
    
    class Meta:
        verbose_name = "Eligibility Rule"
        verbose_name_plural = "Eligibility Rules"
    
    def __str__(self):
        return f"{self.scheme.name_en} - Rule"


class WeatherData(models.Model):
    """Cached weather data for locations"""
    location = models.CharField(max_length=200)
    latitude = models.FloatField()
    longitude = models.FloatField()
    temperature = models.FloatField()
    feels_like = models.FloatField()
    humidity = models.IntegerField()
    pressure = models.IntegerField()
    wind_speed = models.FloatField()
    wind_direction = models.CharField(max_length=10)
    visibility = models.FloatField()
    cloud_coverage = models.IntegerField()
    rain_probability = models.IntegerField()
    rainfall = models.FloatField(default=0)
    condition = models.CharField(max_length=50)
    condition_icon = models.CharField(max_length=10)
    sunrise = models.TimeField()
    sunset = models.TimeField()
    uv_index = models.FloatField(default=0)
    last_updated = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Weather Data"
        verbose_name_plural = "Weather Data"
        ordering = ['-last_updated']
    
    def __str__(self):
        return f"{self.location} - {self.temperature}°C"


class WeatherForecast(models.Model):
    """Weather forecast data"""
    location = models.CharField(max_length=200)
    date = models.DateField()
    temp_max = models.FloatField()
    temp_min = models.FloatField()
    humidity = models.IntegerField()
    wind_speed = models.FloatField()
    rain_probability = models.IntegerField()
    rainfall = models.FloatField(default=0)
    condition = models.CharField(max_length=50)
    condition_icon = models.CharField(max_length=10)
    sunrise = models.TimeField()
    sunset = models.TimeField()
    
    class Meta:
        verbose_name = "Weather Forecast"
        verbose_name_plural = "Weather Forecasts"
        ordering = ['date']
    
    def __str__(self):
        return f"{self.location} - {self.date}"


class WeatherSearchHistory(models.Model):
    """User weather search history"""
    location = models.CharField(max_length=200)
    latitude = models.FloatField()
    longitude = models.FloatField()
    searched_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Weather Search History"
        verbose_name_plural = "Weather Search History"
        ordering = ['-searched_at']
    
    def __str__(self):
        return f"{self.location} - {self.searched_at}"
