from django.contrib import admin
from .models import Category, Job
from accounts.models import User  # Import your custom User model

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ('title', 'company', 'category', 'location', 'salary', 'created_at')
    list_filter = ('category', 'location', 'created_at')
    search_fields = ('title', 'description', 'company__first_name', 'company__username')

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "company":
            # Only show users with user_type = 'company'
            kwargs["queryset"] = User.objects.filter(user_type='company').order_by('first_name')
            kwargs["empty_label"] = "Select a company"  # Friendly placeholder
        return super().formfield_for_foreignkey(db_field, request, **kwargs)