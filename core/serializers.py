from rest_framework import serializers
from .models import Tenant, Plan, Subscription

class TenantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tenant
        fields = ['id','name','slug','owner','created_at']
        read_only_fields = ['id','owner','created_at']

class PlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Plan
        fields = ['id','name','description','price_monthly','max_members','is_active']
        read_only_fields = ['id']

class SubscriptionSerializer(serializers.ModelSerializer):
    tenant_name = serializers.CharField(source='tenant.name', read_only=True)
    plan_name = serializers.CharField(source='plan.name', read_only=True)
    class Meta:
        model = Subscription
        fields = ['id','tenant','tenant_name','plan','plan_name','status','starts_at','ends_at','created_at']
        read_only_fields = ['id','status','starts_at','created_at']
    def validate_tenant(self, tenant):
        if tenant.owner_id != self.context['request'].user.id:
            raise serializers.ValidationError('You do not own this tenant.')
        return tenant
