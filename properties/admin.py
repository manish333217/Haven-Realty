# Django admin registrations and management display settings.
from django.contrib import admin
from .models import Agent, Property, PropertyImage, PropertyInquiry, PropertyTour, Client, PropertyViewLog, FavoriteProperty

class PropertyImageInline(admin.TabularInline):
    model = PropertyImage
    extra = 1

@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ("title", "city", "property_type", "status", "price", "agent", "is_active", "views")
    list_filter = ("property_type", "status", "city", "is_active", "is_featured")
    search_fields = ("title", "city", "address")
    prepopulated_fields = {"slug": ("title",)}
    inlines = [PropertyImageInline]

@admin.register(Agent)
class AgentAdmin(admin.ModelAdmin):
    list_display = ("user", "license_number", "phone", "years_experience", "is_active")
    search_fields = ("user__username", "user__first_name", "license_number")

@admin.register(PropertyInquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "property", "email", "is_viewed", "is_replied", "created_at")
    list_filter = ("is_viewed", "is_replied", "created_at")
    search_fields = ("name", "email", "property__title")

@admin.register(PropertyTour)
class TourAdmin(admin.ModelAdmin):
    list_display = ("name", "property", "preferred_date", "preferred_time", "status")
    list_filter = ("status", "preferred_date")
    search_fields = ("name", "email", "property__title")

admin.site.register([PropertyImage, Client, PropertyViewLog, FavoriteProperty])
admin.site.site_header = "Real Estate Management Administration"
admin.site.site_title = "Real Estate Admin"
admin.site.index_title = "Manage your real estate platform"
