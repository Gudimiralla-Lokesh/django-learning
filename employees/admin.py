from django.contrib import admin

# Register your models here.
from .models import Department, Employee

class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['id','full_name','email','designation','salary','joining_date','is_active','department','manager']
    list_filter = ['manager','department','is_active']
    search_fields = ['full_name','email','designation']
    list_editable = ['is_active']
    list_display_links = ['id','full_name','email']
    ordering = ['id']

admin.site.register(Department)
admin.site.register(Employee,EmployeeAdmin)
