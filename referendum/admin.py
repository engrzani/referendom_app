from django.contrib import admin
from .models import ShangriLaCitizenCode, Voter, ElectionCommission, Referendum, ReferendumOption, Vote


@admin.register(ShangriLaCitizenCode)
class ShangriLaCitizenCodeAdmin(admin.ModelAdmin):
    list_display = ['code', 'is_used', 'used_by']
    list_filter = ['is_used']
    search_fields = ['code']


@admin.register(Voter)
class VoterAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'user', 'date_of_birth', 'scc', 'registered_at']
    search_fields = ['full_name', 'user__email', 'scc']
    list_filter = ['registered_at']


@admin.register(ElectionCommission)
class ElectionCommissionAdmin(admin.ModelAdmin):
    list_display = ['user', 'created_at']


@admin.register(Referendum)
class ReferendumAdmin(admin.ModelAdmin):
    list_display = ['title', 'status', 'created_at', 'is_ever_opened']
    list_filter = ['status', 'is_ever_opened']
    search_fields = ['title', 'description']


@admin.register(ReferendumOption)
class ReferendumOptionAdmin(admin.ModelAdmin):
    list_display = ['referendum', 'option_text', 'option_order']
    list_filter = ['referendum']


@admin.register(Vote)
class VoteAdmin(admin.ModelAdmin):
    list_display = ['voter', 'referendum', 'option', 'voted_at']
    list_filter = ['referendum', 'voted_at']
    search_fields = ['voter__full_name']
