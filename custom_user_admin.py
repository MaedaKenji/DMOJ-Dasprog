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


class CustomUserAdmin(BaseUserAdmin):
    inlines = (ProfileInline,)
    
    def response_add(self, request, obj, post_url_continue=None):
        """
        Override to handle profile creation after user creation
        """
        # Ensure profile exists
        profile, created = Profile.objects.get_or_create(user=obj)
        
        # Get the default response
        response = super().response_add(request, obj, post_url_continue)
        
        # If it's a redirect to the change page, ensure we have a valid profile ID
        if isinstance(response, HttpResponseRedirect) and 'change' in response.url:
            if created or not profile.pk:
                # Redirect to a safe page if there are issues
                return HttpResponseRedirect(reverse('admin:auth_user_changelist'))
        
        return response
    
    def response_change(self, request, obj):
        """
        Override to handle profile issues on change
        """
        # Ensure profile exists
        if not hasattr(obj, 'profile') or not obj.profile:
            Profile.objects.get_or_create(user=obj)
        
        return super().response_change(request, obj)
    
    def get_inline_instances(self, request, obj=None):
        """
        Only show inline if we have a saved object with a profile
        """
        if obj and obj.pk:
            # Ensure profile exists
            profile, created = Profile.objects.get_or_create(user=obj)
            return super().get_inline_instances(request, obj)
        return []


# Unregister the default User admin
admin.site.unregister(User)

# Register our custom User admin
admin.site.register(User, CustomUserAdmin)