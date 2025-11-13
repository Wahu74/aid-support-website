from django.contrib import admin
from django.utils.html import format_html
from .models import AidRequest, Resource

@admin.register(AidRequest)
class AidRequestAdmin(admin.ModelAdmin):
    list_display = ['title', 'user', 'colored_urgency', 'colored_status', 'location', 'created_at']
    list_filter = ['urgency', 'status', 'created_at']
    search_fields = ['title', 'description', 'location', 'user__username']
    date_hierarchy = 'created_at'
    readonly_fields = ['created_at', 'updated_at']
    list_per_page = 25
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'description', 'user')
        }),
        ('Request Details', {
            'fields': ('urgency', 'status', 'location')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def colored_urgency(self, obj):
        colors = {
            'low': 'green',
            'medium': 'orange', 
            'high': 'red',
            'critical': 'purple'
        }
        return format_html(
            '<span style="color: {}; font-weight: bold;">{}</span>',
            colors.get(obj.urgency, 'black'),
            obj.get_urgency_display()
        )
    colored_urgency.short_description = 'Urgency'
    
    def colored_status(self, obj):
        colors = {
            'pending': 'gray',
            'in_progress': 'blue', 
            'completed': 'green',
            'cancelled': 'red'
        }
        return format_html(
            '<span style="color: {}; font-weight: bold;">{}</span>',
            colors.get(obj.status, 'black'),
            obj.get_status_display()
        )
    colored_status.short_description = 'Status'

    # Bulk Actions - PROPERLY INDENTED
    def mark_as_completed(self, request, queryset):
        updated = queryset.update(status='completed')
        self.message_user(request, f'{updated} aid requests marked as completed.')
    mark_as_completed.short_description = "Mark selected requests as completed"

    def mark_as_in_progress(self, request, queryset):
        updated = queryset.update(status='in_progress')
        self.message_user(request, f'{updated} aid requests marked as in progress.')
    mark_as_in_progress.short_description = "Mark selected requests as in progress"

    def set_high_urgency(self, request, queryset):
        updated = queryset.update(urgency='high')
        self.message_user(request, f'{updated} aid requests set to high urgency.')
    set_high_urgency.short_description = "Set selected requests to high urgency"

    def set_critical_urgency(self, request, queryset):
        updated = queryset.update(urgency='critical')
        self.message_user(request, f'{updated} aid requests set to critical urgency.')
    set_critical_urgency.short_description = "Set selected requests to critical urgency"

    actions = [mark_as_completed, mark_as_in_progress, set_high_urgency, set_critical_urgency]

@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'quantity_available', 'location', 'contact_info']
    list_filter = ['category']
    search_fields = ['name', 'description', 'location', 'contact_info']
    list_editable = ['quantity_available']
    list_per_page = 20
    
    fieldsets = (
        ('Resource Information', {
            'fields': ('name', 'category', 'description', 'quantity_available')
        }),
        ('Location & Contact', {
            'fields': ('location', 'contact_info')
        }),
    )
    