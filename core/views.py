from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Tenant, Plan, Subscription
from .serializers import TenantSerializer, PlanSerializer, SubscriptionSerializer

class TenantViewSet(viewsets.ModelViewSet):
    serializer_class = TenantSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self): return Tenant.objects.filter(owner=self.request.user)
    def perform_create(self, serializer): serializer.save(owner=self.request.user)

class PlanViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = PlanSerializer
    permission_classes = [IsAuthenticated]
    queryset = Plan.objects.filter(is_active=True)

class SubscriptionViewSet(viewsets.ModelViewSet):
    serializer_class = SubscriptionSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self): return Subscription.objects.filter(tenant__owner=self.request.user).select_related('tenant','plan')
