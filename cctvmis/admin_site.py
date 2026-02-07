# admin_site.py
from django.contrib.admin import AdminSite

class ModernAdminSite(AdminSite):
    site_header = 'Modern CCTV Administration'
    site_title = 'CCTV Admin Portal'
    index_title = 'Welcome to Modern CCTV Admin'
    site_url = '/'
    
    def each_context(self, request):
        context = super().each_context(request)
        context['site_url'] = self.site_url
        return context

modern_admin_site = ModernAdminSite(name='modern_admin')