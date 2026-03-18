from rest_framework import viewsets, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from django.db.models import Q
from .models import Scheme, MarketRate, Notification, State, EligibilityRule
from .serializers import (
    SchemeSerializer, MarketRateSerializer, NotificationSerializer,
    StateSerializer, EligibilityCheckSerializer, EligibilityResultSerializer
)


@api_view(['GET', 'POST'])
@permission_classes([AllowAny])
def scheme_list(request):
    """Get all schemes or filter by category"""
    language = request.query_params.get('lang', 'en')
    category = request.query_params.get('category', 'all')
    
    schemes = Scheme.objects.filter(is_active=True)
    
    if category != 'all':
        schemes = schemes.filter(category=category)
    
    serializer = SchemeSerializer(schemes, many=True, context={'language': language})
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([AllowAny])
def scheme_detail(request, pk):
    """Get single scheme details"""
    language = request.query_params.get('lang', 'en')
    try:
        scheme = Scheme.objects.get(pk=pk, is_active=True)
        serializer = SchemeSerializer(scheme, context={'language': language})
        return Response(serializer.data)
    except Scheme.DoesNotExist:
        return Response(
            {'error': 'Scheme not found'},
            status=status.HTTP_404_NOT_FOUND
        )


@api_view(['GET', 'POST'])
@permission_classes([AllowAny])
def market_rate_list(request):
    """Get all market rates"""
    language = request.query_params.get('lang', 'en')
    market_rates = MarketRate.objects.all()
    serializer = MarketRateSerializer(market_rates, many=True, context={'language': language})
    return Response(serializer.data)


@api_view(['GET', 'POST'])
@permission_classes([AllowAny])
def notification_list(request):
    """Get all notifications"""
    language = request.query_params.get('lang', 'en')
    notifications = Notification.objects.all()
    serializer = NotificationSerializer(notifications, many=True, context={'language': language})
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([AllowAny])
def mark_notification_read(request, pk):
    """Mark a notification as read"""
    try:
        notification = Notification.objects.get(pk=pk)
        notification.is_read = True
        notification.save()
        return Response({'success': True, 'message': 'Notification marked as read'})
    except Notification.DoesNotExist:
        return Response(
            {'error': 'Notification not found'},
            status=status.HTTP_404_NOT_FOUND
        )


@api_view(['GET'])
@permission_classes([AllowAny])
def state_list(request):
    """Get all states"""
    states = State.objects.filter(is_active=True)
    serializer = StateSerializer(states, many=True)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([AllowAny])
def check_eligibility(request):
    """Check eligibility for schemes based on user profile"""
    language = request.query_params.get('lang', 'en')
    
    serializer = EligibilityCheckSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    data = serializer.validated_data
    land = float(data.get('land', 0))
    income = float(data.get('income', 0))
    farmer_type = data.get('farmer_type', 'large')
    category = data.get('category', 'general')
    woman_farmer = data.get('woman_farmer', False)
    bpl_card = data.get('bpl_card', False)
    
    # Get all schemes with their eligibility rules
    schemes = Scheme.objects.filter(is_active=True).prefetch_related('eligibility_rules')
    
    results = []
    
    for scheme in schemes:
        rules = scheme.eligibility_rules.all()
        
        if not rules:
            # If no rules defined, include scheme with base score
            match_score = 50
        else:
            match_score = 0
            best_rule = None
            
            for rule in rules:
                rule_score = 0
                total_criteria = 0
                
                # Land check
                total_criteria += 1
                if rule.min_land is not None and land < float(rule.min_land):
                    continue
                if rule.max_land is not None and land > float(rule.max_land):
                    continue
                
                if rule.min_land is not None or rule.max_land is not None:
                    if land <= 5:
                        rule_score += 30
                    elif land <= 10:
                        rule_score += 20
                    else:
                        rule_score += 10
                else:
                    rule_score += 20
                
                # Income check
                total_criteria += 1
                if rule.max_income is not None and income > float(rule.max_income):
                    continue
                
                if rule.max_income is not None:
                    if income <= 250000:
                        rule_score += 25
                    elif income <= 500000:
                        rule_score += 15
                    else:
                        rule_score += 5
                else:
                    rule_score += 15
                
                # Category check
                total_criteria += 1
                if rule.categories:
                    if category in rule.categories:
                        rule_score += 20
                    else:
                        continue
                else:
                    rule_score += 15
                
                # Farmer type check
                total_criteria += 1
                if rule.farmer_types:
                    if farmer_type in rule.farmer_types:
                        rule_score += 15
                    else:
                        rule_score += 5
                else:
                    rule_score += 10
                
                # Special conditions
                total_criteria += 1
                if rule.woman_farmer_required and not woman_farmer:
                    rule_score += 0
                else:
                    if woman_farmer:
                        rule_score += 10
                
                if rule.bpl_required and not bpl_card:
                    rule_score += 0
                else:
                    if bpl_card:
                        rule_score += 10
                
                if not rule.woman_farmer_required and not rule.bpl_required:
                    rule_score += 5
                
                # Priority score
                rule_score += rule.priority_score
                
                if rule_score > match_score:
                    match_score = rule_score
                    best_rule = rule
            
            if best_rule is None:
                continue
        
        # Calculate percentage (capped at 100)
        match_percentage = min(100, max(30, match_score))
        
        if match_percentage >= 30:
            results.append({
                'scheme': scheme,
                'match_percentage': match_percentage
            })
    
    # Sort by match percentage
    results.sort(key=lambda x: x['match_percentage'], reverse=True)
    results = results[:5]  # Top 5 results
    
    # Serialize results
    response_data = []
    for result in results:
        scheme_serializer = SchemeSerializer(result['scheme'], context={'language': language})
        response_data.append({
            'scheme': scheme_serializer.data,
            'match_percentage': result['match_percentage']
        })
    
    return Response(response_data)


@api_view(['GET'])
@permission_classes([AllowAny])
def search_schemes(request):
    """Search schemes by name or description"""
    language = request.query_params.get('lang', 'en')
    query = request.query_params.get('q', '')
    
    schemes = Scheme.objects.filter(
        Q(name_en__icontains=query) | 
        Q(name_hi__icontains=query) |
        Q(description_en__icontains=query) |
        Q(description_hi__icontains=query),
        is_active=True
    )
    
    serializer = SchemeSerializer(schemes, many=True, context={'language': language})
    return Response(serializer.data)
