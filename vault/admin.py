from django.contrib import admin
from .models import Anime, Watchlist

@admin.register(Anime)
class AnimeAdmin(admin.ModelAdmin):
    list_display = ('title', 'mal_id', 'score', 'episodes', 'status')
    search_fields = ('title',)

@admin.register(Watchlist)
class WatchlistAdmin(admin.ModelAdmin):
    list_display = ('user', 'anime', 'status', 'user_score', 'added_at')
    list_filter = ('status', 'user')
