# core/admin.py - SIMPLIFIED VERSION
from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from .models import *

# Simple ModelAdmin with action buttons
class SimpleEnhancedAdmin(admin.ModelAdmin):
    def get_list_display(self, request):
        base = super().get_list_display(request) or []
        return list(base) + ['_action_buttons']
    
    def _action_buttons(self, obj):
        edit_url = reverse(f'admin:{obj._meta.app_label}_{obj._meta.model_name}_change', args=[obj.pk])
        delete_url = reverse(f'admin:{obj._meta.app_label}_{obj._meta.model_name}_delete', args=[obj.pk])
        return format_html(
            '''
            <div style="display: flex; gap: 5px;">
                <a href="{}" style="
                    background: #417690;
                    color: white;
                    padding: 5px 10px;
                    border-radius: 4px;
                    text-decoration: none;
                    font-size: 12px;
                ">
                    ✏️ Edit
                </a>
                <a href="{}" style="
                    background: #ba2121;
                    color: white;
                    padding: 5px 10px;
                    border-radius: 4px;
                    text-decoration: none;
                    font-size: 12px;
                ">
                    🗑️ Delete
                </a>
            </div>
            ''',
            edit_url,
            delete_url
        )
    _action_buttons.short_description = 'Actions'
    _action_buttons.allow_tags = True

# Register all 30 models with the enhanced admin
# Model 1/30
@admin.register(AuditLogs)
class AuditLogsAdmin(SimpleEnhancedAdmin):
    list_display = ('log_id', 'user', 'action', 'entity_name', 'entity_id', 'timestamp')
    search_fields = ('action', 'entity_name', 'user__full_name')
    list_filter = ('entity_name', 'timestamp')
    date_hierarchy = 'timestamp'
    raw_id_fields = ('user',)

# Model 2/30
@admin.register(AuthGroup)
class AuthGroupAdmin(SimpleEnhancedAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

# Model 3/30
@admin.register(AuthGroupPermissions)
class AuthGroupPermissionsAdmin(SimpleEnhancedAdmin):
    list_display = ('id', 'group', 'permission')
    search_fields = ('group__name', 'permission__name')
    raw_id_fields = ('group', 'permission')

# Model 4/30
@admin.register(AuthPermission)
class AuthPermissionAdmin(SimpleEnhancedAdmin):
    list_display = ('id', 'name', 'content_type', 'codename')
    search_fields = ('name', 'codename')
    list_filter = ('content_type',)
    raw_id_fields = ('content_type',)

# Model 5/30
@admin.register(AuthUser)
class AuthUserAdmin(SimpleEnhancedAdmin):
    list_display = ('id', 'username', 'email', 'first_name', 'last_name', 'is_staff', 'is_active', 'date_joined')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    list_filter = ('is_staff', 'is_active', 'is_superuser')
    date_hierarchy = 'date_joined'

# Model 6/30
@admin.register(AuthUserGroups)
class AuthUserGroupsAdmin(SimpleEnhancedAdmin):
    list_display = ('id', 'user', 'group')
    search_fields = ('user__username', 'group__name')
    raw_id_fields = ('user', 'group')

# Model 7/30
@admin.register(AuthUserUserPermissions)
class AuthUserUserPermissionsAdmin(SimpleEnhancedAdmin):
    list_display = ('id', 'user', 'permission')
    search_fields = ('user__username', 'permission__name')
    raw_id_fields = ('user', 'permission')

# Model 8/30
@admin.register(CameraModels)
class CameraModelsAdmin(SimpleEnhancedAdmin):
    list_display = ('camera_id', 'model_name', 'manufacturer', 'camera_type', 'resolution', 'night_vision', 'unit_cost')
    search_fields = ('model_name', 'camera_type', 'manufacturer__manufacturer_name')
    list_filter = ('camera_type', 'night_vision', 'manufacturer')
    raw_id_fields = ('manufacturer',)

# Model 9/30
@admin.register(ClientContacts)
class ClientContactsAdmin(SimpleEnhancedAdmin):
    list_display = ('contact_id', 'contact_name', 'client', 'position', 'phone', 'email')
    search_fields = ('contact_name', 'client__client_name', 'email', 'phone')
    list_filter = ('position',)
    raw_id_fields = ('client',)

# Model 10/30
@admin.register(Clients)
class ClientsAdmin(SimpleEnhancedAdmin):
    list_display = ('client_id', 'client_name', 'client_type', 'email', 'phone', 'created_at')
    search_fields = ('client_name', 'email', 'phone', 'address')
    list_filter = ('client_type', 'created_at')
    date_hierarchy = 'created_at'

# Model 11/30
@admin.register(Contracts)
class ContractsAdmin(SimpleEnhancedAdmin):
    list_display = ('contract_id', 'client', 'project', 'contract_value', 'start_date', 'end_date', 'warranty_period')
    search_fields = ('client__client_name', 'project__project_name', 'sla_terms')
    list_filter = ('start_date', 'end_date')
    date_hierarchy = 'start_date'
    raw_id_fields = ('client', 'project')

# Model 12/30
@admin.register(DjangoAdminLog)
class DjangoAdminLogAdmin(SimpleEnhancedAdmin):
    list_display = ('id', 'action_time', 'user', 'content_type', 'object_repr', 'action_flag')
    search_fields = ('object_repr', 'change_message', 'user__username')
    list_filter = ('action_flag', 'action_time', 'content_type')
    date_hierarchy = 'action_time'
    raw_id_fields = ('user', 'content_type')

# Model 13/30
@admin.register(DjangoContentType)
class DjangoContentTypeAdmin(SimpleEnhancedAdmin):
    list_display = ('id', 'app_label', 'model')
    search_fields = ('app_label', 'model')

# Model 14/30
@admin.register(DjangoMigrations)
class DjangoMigrationsAdmin(SimpleEnhancedAdmin):
    list_display = ('id', 'app', 'name', 'applied')
    search_fields = ('app', 'name')
    list_filter = ('app',)
    date_hierarchy = 'applied'

# Model 15/30
@admin.register(DjangoSession)
class DjangoSessionAdmin(SimpleEnhancedAdmin):
    list_display = ('session_key', 'expire_date')
    search_fields = ('session_key',)
    date_hierarchy = 'expire_date'

# Model 16/30
@admin.register(Equipment)
class EquipmentAdmin(SimpleEnhancedAdmin):
    list_display = ('equipment_id', 'equipment_name', 'category', 'unit_cost', 'stock_quantity')
    search_fields = ('equipment_name', 'specification')
    list_filter = ('category',)
    raw_id_fields = ('category',)

# Model 17/30
@admin.register(EquipmentCategories)
class EquipmentCategoriesAdmin(SimpleEnhancedAdmin):
    list_display = ('category_id', 'category_name', 'description')
    search_fields = ('category_name', 'description')

# Model 18/30
@admin.register(InvoiceItems)
class InvoiceItemsAdmin(SimpleEnhancedAdmin):
    list_display = ('invoice_item_id', 'invoice', 'equipment', 'quantity', 'unit_price', 'line_total')
    search_fields = ('invoice__invoice_number', 'equipment__equipment_name')
    list_filter = ('invoice__invoice_date',)
    raw_id_fields = ('invoice', 'equipment')

# Model 19/30
@admin.register(Invoices)
class InvoicesAdmin(SimpleEnhancedAdmin):
    list_display = ('invoice_id', 'invoice_number', 'project', 'invoice_date', 'total_amount', 'payment_status')
    search_fields = ('invoice_number', 'project__project_name')
    list_filter = ('payment_status', 'invoice_date')
    date_hierarchy = 'invoice_date'
    raw_id_fields = ('project',)

# Model 20/30
@admin.register(Locations)
class LocationsAdmin(SimpleEnhancedAdmin):
    list_display = ('location_id', 'site_name', 'client', 'county', 'town', 'latitude', 'longitude')
    search_fields = ('site_name', 'county', 'town', 'client__client_name')
    list_filter = ('county', 'town')
    raw_id_fields = ('client',)

# Model 21/30
@admin.register(Manufacturers)
class ManufacturersAdmin(SimpleEnhancedAdmin):
    list_display = ('manufacturer_id', 'manufacturer_name', 'country', 'support_level', 'rating')
    search_fields = ('manufacturer_name', 'country', 'support_level')
    list_filter = ('country', 'support_level')

# Model 22/30
@admin.register(Payments)
class PaymentsAdmin(SimpleEnhancedAdmin):
    list_display = ('payment_id', 'invoice', 'payment_date', 'amount_paid', 'payment_method', 'reference_number')
    search_fields = ('invoice__invoice_number', 'reference_number', 'payment_method')
    list_filter = ('payment_method', 'payment_date')
    date_hierarchy = 'payment_date'
    raw_id_fields = ('invoice',)

# Model 23/30
@admin.register(ProjectEquipment)
class ProjectEquipmentAdmin(SimpleEnhancedAdmin):
    list_display = ('project_equipment_id', 'project', 'equipment', 'quantity', 'total_cost')
    search_fields = ('project__project_name', 'equipment__equipment_name')
    raw_id_fields = ('project', 'equipment')

# Model 24/30
@admin.register(ProjectPhases)
class ProjectPhasesAdmin(SimpleEnhancedAdmin):
    list_display = ('phase_id', 'project', 'phase_name', 'start_date', 'end_date', 'status')
    search_fields = ('phase_name', 'project__project_name', 'status')
    list_filter = ('status', 'start_date')
    date_hierarchy = 'start_date'
    raw_id_fields = ('project',)

# Model 25/30
@admin.register(ProjectRequirements)
class ProjectRequirementsAdmin(SimpleEnhancedAdmin):
    list_display = ('requirement_id', 'project', 'camera_quantity', 'storage_days', 'network_type', 'power_type')
    search_fields = ('project__project_name', 'network_type', 'power_type', 'notes')
    list_filter = ('network_type', 'power_type')
    raw_id_fields = ('project',)

# Model 26/30
@admin.register(Projects)
class ProjectsAdmin(SimpleEnhancedAdmin):
    list_display = ('project_id', 'project_name', 'client', 'location', 'start_date', 'end_date', 'project_status', 'project_manager')
    search_fields = ('project_name', 'client__client_name', 'project_status')
    list_filter = ('project_status', 'start_date', 'end_date')
    date_hierarchy = 'start_date'
    raw_id_fields = ('client', 'location', 'project_manager')

# Model 27/30
@admin.register(Reports)
class ReportsAdmin(SimpleEnhancedAdmin):
    list_display = ('report_id', 'report_type', 'generated_by', 'generated_date', 'file_path')
    search_fields = ('report_type', 'generated_by__full_name', 'file_path')
    list_filter = ('report_type', 'generated_date')
    date_hierarchy = 'generated_date'
    raw_id_fields = ('generated_by',)

# Model 28/30
@admin.register(Roles)
class RolesAdmin(SimpleEnhancedAdmin):
    list_display = ('role_id', 'role_name', 'description')
    search_fields = ('role_name', 'description')

# Model 29/30
@admin.register(Sales)
class SalesAdmin(SimpleEnhancedAdmin):
    list_display = ('sale_id', 'project', 'invoice', 'sale_date', 'revenue', 'profit')
    search_fields = ('project__project_name', 'invoice__invoice_number')
    list_filter = ('sale_date',)
    date_hierarchy = 'sale_date'
    raw_id_fields = ('project', 'invoice')

# Model 30/30
@admin.register(Users)
class UsersAdmin(SimpleEnhancedAdmin):
    list_display = ('user_id', 'full_name', 'email', 'phone', 'role', 'status', 'created_at')
    search_fields = ('full_name', 'email', 'phone')
    list_filter = ('status', 'role', 'created_at')
    date_hierarchy = 'created_at'
    raw_id_fields = ('role',)