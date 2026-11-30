from django.contrib import admin
from .models import Tenant, Plan, Subscription

@admin.register(Tenant)
class TenantAdmin(admin.ModelAdmin):
    list_display = ('name','slug','owner','created_at')
    search_fields = ('name','slug','owner__username')

@admin.register(Plan)
class PlanAdmin(admin.ModelAdmin):
    list_display = ('name','price_monthly','max_members','is_active')
    list_filter = ('is_active',)

@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ('tenant','plan','status','starts_at','ends_at')
    list_filter = ('status',)
