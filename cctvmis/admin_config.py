# core/admin_config.py
from django.contrib.admin import AdminSite
from django.utils.translation import gettext_lazy as _

class CustomAdminSite(AdminSite):
    site_header = _("Modern CCTV Administration")
    site_title = _("CCTV Admin Portal")
    index_title = _("Welcome to Modern CCTV Admin")
    
    def __init__(self, name='admin'):
        super().__init__(name)
    
    def get_urls(self):
        from django.urls import path
        urls = super().get_urls()
        # Add custom URLs here if needed
        return urls

# Create instance
custom_admin_site = CustomAdminSite()