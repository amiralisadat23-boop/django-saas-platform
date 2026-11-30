from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    initial = True
    dependencies = [('auth', '0012_alter_user_first_name_max_length'), migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name='Plan', fields=[('id',models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),('name',models.CharField(max_length=100,unique=True)),('description',models.TextField(blank=True)),('price_monthly',models.DecimalField(decimal_places=2,max_digits=10)),('max_members',models.PositiveIntegerField(default=5)),('is_active',models.BooleanField(default=True))]),
        migrations.CreateModel(name='Tenant', fields=[('id',models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),('name',models.CharField(max_length=160)),('slug',models.SlugField(max_length=180,unique=True)),('created_at',models.DateTimeField(auto_now_add=True)),('owner',models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,related_name='owned_tenants',to=settings.AUTH_USER_MODEL))]),
        migrations.CreateModel(name='Subscription', fields=[('id',models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),('status',models.CharField(choices=[('trial','Trial'),('active','Active'),('past_due','Past due'),('cancelled','Cancelled')],default='trial',max_length=20)),('starts_at',models.DateTimeField(auto_now_add=True)),('ends_at',models.DateTimeField(blank=True,null=True)),('created_at',models.DateTimeField(auto_now_add=True)),('plan',models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name='subscriptions',to='core.plan')),('tenant',models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,related_name='subscriptions',to='core.tenant'))], options={'ordering':['-created_at']})
    ]
