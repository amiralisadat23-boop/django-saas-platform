from rest_framework.permissions import BasePermission

class IsTenantOwner(BasePermission):
    """Object-level permission for resources owned through a tenant."""
    def has_object_permission(self, request, view, obj):
        tenant = getattr(obj, 'tenant', obj)
        return getattr(tenant, 'owner_id', None) == request.user.id
