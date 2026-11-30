from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.test import APIClient
from .models import Tenant, Plan

class TenantApiTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username='alice', password='Strong-pass-123')
        self.other = get_user_model().objects.create_user(username='bob', password='Strong-pass-123')
        self.client = APIClient()
        self.client.force_authenticate(self.user)
        Tenant.objects.create(name='Alice workspace', slug='alice-workspace', owner=self.user)
        Tenant.objects.create(name='Bob workspace', slug='bob-workspace', owner=self.other)
    def test_tenants_are_scoped_to_owner(self):
        response = self.client.get('/api/tenants/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

class PlanApiTests(TestCase):
    def test_inactive_plans_are_not_listed(self):
        user = get_user_model().objects.create_user(username='test', password='Strong-pass-123')
        Plan.objects.create(name='Hidden', price_monthly='10.00', is_active=False)
        client = APIClient(); client.force_authenticate(user)
        response = client.get('/api/plans/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 0)
