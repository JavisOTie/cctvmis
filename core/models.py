# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class AuditLogs(models.Model):
    log_id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey('Users', models.DO_NOTHING, blank=True, null=True)
    action = models.CharField(max_length=200, blank=True, null=True)
    entity_name = models.CharField(max_length=100, blank=True, null=True)
    entity_id = models.BigIntegerField(blank=True, null=True)
    timestamp = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'audit_logs'


class AuthGroup(models.Model):
    name = models.CharField(unique=True, max_length=150)

    class Meta:
        managed = False
        db_table = 'auth_group'


class AuthGroupPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)
    permission = models.ForeignKey('AuthPermission', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_group_permissions'
        unique_together = (('group', 'permission'),)


class AuthPermission(models.Model):
    name = models.CharField(max_length=255)
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING)
    codename = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'auth_permission'
        unique_together = (('content_type', 'codename'),)


class AuthUser(models.Model):
    password = models.CharField(max_length=128)
    last_login = models.DateTimeField(blank=True, null=True)
    is_superuser = models.BooleanField()
    username = models.CharField(unique=True, max_length=150)
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    email = models.CharField(max_length=254)
    is_staff = models.BooleanField()
    is_active = models.BooleanField()
    date_joined = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'auth_user'


class AuthUserGroups(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_groups'
        unique_together = (('user', 'group'),)


class AuthUserUserPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    permission = models.ForeignKey(AuthPermission, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_user_permissions'
        unique_together = (('user', 'permission'),)


class CameraModels(models.Model):
    camera_id = models.BigAutoField(primary_key=True)
    manufacturer = models.ForeignKey('Manufacturers', models.DO_NOTHING)
    model_name = models.CharField(max_length=150)
    camera_type = models.CharField(max_length=50, blank=True, null=True)
    resolution = models.CharField(max_length=50, blank=True, null=True)
    night_vision = models.BooleanField(blank=True, null=True)
    lens_type = models.CharField(max_length=50, blank=True, null=True)
    unit_cost = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'camera_models'


class ClientContacts(models.Model):
    contact_id = models.BigAutoField(primary_key=True)
    client = models.ForeignKey('Clients', models.DO_NOTHING)
    contact_name = models.CharField(max_length=150)
    position = models.CharField(max_length=100, blank=True, null=True)
    phone = models.CharField(max_length=30, blank=True, null=True)
    email = models.CharField(max_length=150, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'client_contacts'


class Clients(models.Model):
    client_id = models.BigAutoField(primary_key=True)
    client_name = models.CharField(max_length=200)
    client_type = models.CharField(max_length=50, blank=True, null=True)
    email = models.CharField(max_length=150, blank=True, null=True)
    phone = models.CharField(max_length=30, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'clients'


class Contracts(models.Model):
    contract_id = models.BigAutoField(primary_key=True)
    client = models.ForeignKey(Clients, models.DO_NOTHING)
    project = models.ForeignKey('Projects', models.DO_NOTHING, blank=True, null=True)
    contract_value = models.DecimalField(max_digits=14, decimal_places=2, blank=True, null=True)
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    sla_terms = models.TextField(blank=True, null=True)
    warranty_period = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'contracts'


class DjangoAdminLog(models.Model):
    action_time = models.DateTimeField()
    object_id = models.TextField(blank=True, null=True)
    object_repr = models.CharField(max_length=200)
    action_flag = models.SmallIntegerField()
    change_message = models.TextField()
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING, blank=True, null=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'django_admin_log'


class DjangoContentType(models.Model):
    app_label = models.CharField(max_length=100)
    model = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'django_content_type'
        unique_together = (('app_label', 'model'),)


class DjangoMigrations(models.Model):
    id = models.BigAutoField(primary_key=True)
    app = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    applied = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_migrations'


class DjangoSession(models.Model):
    session_key = models.CharField(primary_key=True, max_length=40)
    session_data = models.TextField()
    expire_date = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_session'


class Equipment(models.Model):
    equipment_id = models.BigAutoField(primary_key=True)
    category = models.ForeignKey('EquipmentCategories', models.DO_NOTHING, blank=True, null=True)
    equipment_name = models.CharField(max_length=150)
    specification = models.TextField(blank=True, null=True)
    unit_cost = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    stock_quantity = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'equipment'


class EquipmentCategories(models.Model):
    category_id = models.BigAutoField(primary_key=True)
    category_name = models.CharField(unique=True, max_length=100)
    description = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'equipment_categories'


class InvoiceItems(models.Model):
    invoice_item_id = models.BigAutoField(primary_key=True)
    invoice = models.ForeignKey('Invoices', models.DO_NOTHING)
    equipment = models.ForeignKey(Equipment, models.DO_NOTHING, blank=True, null=True)
    quantity = models.IntegerField(blank=True, null=True)
    unit_price = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    line_total = models.DecimalField(max_digits=14, decimal_places=2, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'invoice_items'


class Invoices(models.Model):
    invoice_id = models.BigAutoField(primary_key=True)
    project = models.ForeignKey('Projects', models.DO_NOTHING)
    invoice_number = models.CharField(unique=True, max_length=100)
    invoice_date = models.DateField(blank=True, null=True)
    total_amount = models.DecimalField(max_digits=14, decimal_places=2, blank=True, null=True)
    payment_status = models.CharField(max_length=30, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'invoices'


class Locations(models.Model):
    location_id = models.BigAutoField(primary_key=True)
    client = models.ForeignKey(Clients, models.DO_NOTHING)
    site_name = models.CharField(max_length=150, blank=True, null=True)
    county = models.CharField(max_length=100, blank=True, null=True)
    town = models.CharField(max_length=100, blank=True, null=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'locations'


class Manufacturers(models.Model):
    manufacturer_id = models.BigAutoField(primary_key=True)
    manufacturer_name = models.CharField(unique=True, max_length=150)
    country = models.CharField(max_length=100, blank=True, null=True)
    support_level = models.CharField(max_length=50, blank=True, null=True)
    rating = models.DecimalField(max_digits=2, decimal_places=1, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'manufacturers'


class Payments(models.Model):
    payment_id = models.BigAutoField(primary_key=True)
    invoice = models.ForeignKey(Invoices, models.DO_NOTHING)
    payment_date = models.DateField(blank=True, null=True)
    amount_paid = models.DecimalField(max_digits=14, decimal_places=2, blank=True, null=True)
    payment_method = models.CharField(max_length=50, blank=True, null=True)
    reference_number = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'payments'


class ProjectEquipment(models.Model):
    project_equipment_id = models.BigAutoField(primary_key=True)
    project = models.ForeignKey('Projects', models.DO_NOTHING)
    equipment = models.ForeignKey(Equipment, models.DO_NOTHING)
    quantity = models.IntegerField()
    total_cost = models.DecimalField(max_digits=14, decimal_places=2, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'project_equipment'


class ProjectPhases(models.Model):
    phase_id = models.BigAutoField(primary_key=True)
    project = models.ForeignKey('Projects', models.DO_NOTHING)
    phase_name = models.CharField(max_length=100, blank=True, null=True)
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    status = models.CharField(max_length=30, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'project_phases'


class ProjectRequirements(models.Model):
    requirement_id = models.BigAutoField(primary_key=True)
    project = models.ForeignKey('Projects', models.DO_NOTHING)
    camera_quantity = models.IntegerField(blank=True, null=True)
    storage_days = models.IntegerField(blank=True, null=True)
    network_type = models.CharField(max_length=50, blank=True, null=True)
    power_type = models.CharField(max_length=50, blank=True, null=True)
    notes = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'project_requirements'


class Projects(models.Model):
    project_id = models.BigAutoField(primary_key=True)
    client = models.ForeignKey(Clients, models.DO_NOTHING)
    location = models.ForeignKey(Locations, models.DO_NOTHING, blank=True, null=True)
    project_name = models.CharField(max_length=200)
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    project_status = models.CharField(max_length=30, blank=True, null=True)
    project_manager = models.ForeignKey('Users', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'projects'


class Reports(models.Model):
    report_id = models.BigAutoField(primary_key=True)
    report_type = models.CharField(max_length=100, blank=True, null=True)
    generated_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='generated_by', blank=True, null=True)
    generated_date = models.DateTimeField(blank=True, null=True)
    file_path = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'reports'


class Roles(models.Model):
    role_id = models.BigAutoField(primary_key=True)
    role_name = models.CharField(unique=True, max_length=50)
    description = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'roles'


class Sales(models.Model):
    sale_id = models.BigAutoField(primary_key=True)
    project = models.ForeignKey(Projects, models.DO_NOTHING, blank=True, null=True)
    invoice = models.ForeignKey(Invoices, models.DO_NOTHING, blank=True, null=True)
    sale_date = models.DateField(blank=True, null=True)
    revenue = models.DecimalField(max_digits=14, decimal_places=2, blank=True, null=True)
    profit = models.DecimalField(max_digits=14, decimal_places=2, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'sales'


class Users(models.Model):
    user_id = models.BigAutoField(primary_key=True)
    full_name = models.CharField(max_length=150)
    email = models.CharField(unique=True, max_length=150)
    phone = models.CharField(max_length=30, blank=True, null=True)
    role = models.ForeignKey(Roles, models.DO_NOTHING, blank=True, null=True)
    status = models.CharField(max_length=20, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'users'