from django.contrib import admin
from .models import Review, InstagramPost, Competitor, MonthlyStats

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['author','source','sentiment','rating','category','is_answered','created_at']
    list_filter = ['source','sentiment','is_answered','category']
    search_fields = ['author','text']
    list_editable = ['is_answered']

@admin.register(InstagramPost)
class InstagramPostAdmin(admin.ModelAdmin):
    list_display = ['caption','likes','comments','reach','published_at']

@admin.register(Competitor)
class CompetitorAdmin(admin.ModelAdmin):
    list_display = ['name','rating_2gis','reviews_count','instagram_followers','is_us']

@admin.register(MonthlyStats)
class MonthlyStatsAdmin(admin.ModelAdmin):
    list_display = ['month','year','reviews_2gis','reviews_instagram','ig_reach','ig_followers']
    ordering = ['year','month_order']
