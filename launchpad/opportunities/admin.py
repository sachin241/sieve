from django.contrib import admin

from .models import Opportunity


@admin.register(Opportunity)
class OpportunityAdmin(admin.ModelAdmin):
    list_display = ("company", "role", "deadline", "created_at")
    search_fields = ("company", "role")
    list_filter = ("deadline",)
