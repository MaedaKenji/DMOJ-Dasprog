from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils.html import format_html
from django.http import HttpResponseRedirect
from judge.models import Profile


class ProfileInline(admin.StackedInline):
    model = Profile
    can_delete = False
    verbose_name_plural = 'Profile'
    extra = 0  # Don't show extra empty forms


class CustomUserAdmin(BaseUserAdmin):
    inlines = (ProfileInline,)
    
    def response_add(self, request, obj, post_url_continue=None):
        """
        Override to handle profile creation after user creation
        """
        # Ensure profile exists
        try:
            profile, created = Profile.objects.get_or_create(user=obj)
            if created:
                print(f"Created profile for user {obj.username}")
        except Exception as e:
            print(f"Error creating profile for {obj.username}: {e}")
        
        # Get the default response
        response = super().response_add(request, obj, post_url_continue)
        
        return response
    
    def response_change(self, request, obj):
        """
        Override to handle profile issues on change
        """
        # Ensure profile exists
        try:
            if not hasattr(obj, 'profile') or not obj.profile:
                profile, created = Profile.objects.get_or_create(user=obj)
                if created:
                    print(f"Created missing profile for user {obj.username}")
        except Exception as e:
            print(f"Error ensuring profile for {obj.username}: {e}")
        
        return super().response_change(request, obj)
    
    def get_inline_instances(self, request, obj=None):
        """
        Only show inline if we have a saved object
        """
        if obj and obj.pk:
            # Ensure profile exists before showing inline
            try:
                profile, created = Profile.objects.get_or_create(user=obj)
            except Exception as e:
                print(f"Error in get_inline_instances for {obj.username}: {e}")
            return super().get_inline_instances(request, obj)
        return []
    
    def save_model(self, request, obj, form, change):
        """
        Override save to ensure profile creation
        """
        super().save_model(request, obj, form, change)
        
        # Ensure profile exists after saving user
        try:
            profile, created = Profile.objects.get_or_create(user=obj)
            if created:
                print(f"Auto-created profile for {obj.username}")
        except Exception as e:
            print(f"Error auto-creating profile for {obj.username}: {e}")


# Check if User is already registered and unregister if needed
try:
    admin.site.unregister(User)
except admin.sites.NotRegistered:
    pass  # User wasn't registered yet, that's fine

# Register our custom User admin
admin.site.register(User, CustomUserAdmin)


# You can also register other judge models here if needed
# For example:
# from judge.models import Problem, Contest, Submission
# 
# @admin.register(Problem)
# class ProblemAdmin(admin.ModelAdmin):
#     list_display = ['code', 'name', 'time_limit', 'memory_limit']
#     search_fields = ['code', 'name']
#
# @admin.register(Contest)  
# class ContestAdmin(admin.ModelAdmin):
#     list_display = ['key', 'name', 'start_time', 'end_time']
#     search_fields = ['key', 'name']
#
# @admin.register(Submission)
# class SubmissionAdmin(admin.ModelAdmin):
#     list_display = ['id', 'user', 'problem', 'result', 'date']
#     list_filter = ['result', 'date']
#     search_fields = ['user__user__username', 'problem__code']