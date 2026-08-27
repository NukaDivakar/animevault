import requests
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Anime, Watchlist

JIKAN_BASE_URL = "https://api.jikan.moe/v4"
ANILIST_URL = "https://graphql.anilist.co"
HEADERS = {'User-Agent': 'AnimeVaultApp/1.0'}

def search_anilist(query):
    graphql_query = '''
    query ($search: String) {
      Page(perPage: 20) {
        media(search: $search, type: ANIME, sort: POPULARITY_DESC) {
          idMal
          id
          title {
            english
            romaji
          }
          coverImage {
            large
          }
          description(asHtml: false)
          averageScore
          episodes
          status
        }
      }
    }
    '''
    try:
        response = requests.post(
            ANILIST_URL,
            json={'query': graphql_query, 'variables': {'search': query}},
            headers=HEADERS,
            timeout=8
        )
        if response.status_code == 200:
            data = response.json().get('data', {}).get('Page', {}).get('media', [])
            results = []
            for item in data:
                title = item['title']['english'] or item['title']['romaji'] or 'Unknown'
                score = round(item['averageScore'] / 10, 2) if item.get('averageScore') else None
                img = item.get('coverImage', {}).get('large', '')
                results.append({
                    'mal_id': item.get('idMal') or item['id'],
                    'title': title,
                    'image_url': img,
                    'score': score,
                    'episodes': item.get('episodes'),
                    'status': (item.get('status') or '').replace('_', ' ').title(),
                    'synopsis': item.get('description') or 'No synopsis available.',
                })
            return results
    except Exception:
        pass
    return []

def get_top_jikan():
    try:
        res = requests.get(f"{JIKAN_BASE_URL}/top/anime", params={'limit': 20}, headers=HEADERS, timeout=8)
        if res.status_code == 200:
            data = res.json().get('data', [])
            results = []
            for item in data:
                img = item.get('images', {}).get('jpg', {}).get('large_image_url') or item.get('images', {}).get('jpg', {}).get('image_url', '')
                results.append({
                    'mal_id': item.get('mal_id'),
                    'title': item.get('title'),
                    'image_url': img,
                    'score': item.get('score'),
                    'episodes': item.get('episodes'),
                    'status': item.get('status'),
                    'synopsis': item.get('synopsis') or 'No synopsis available.',
                })
            return results
    except Exception:
        pass
    return []

def home(request):
    query = request.GET.get('q', '').strip()
    anime_list = []

    if query:
        anime_list = search_anilist(query)
    else:
        anime_list = get_top_jikan()
        if not anime_list:
            anime_list = search_anilist("Fullmetal")

    user_watchlist_ids = []
    if request.user.is_authenticated:
        user_watchlist_ids = list(
            Watchlist.objects.filter(user=request.user).values_list('anime__mal_id', flat=True)
        )

    context = {
        'anime_list': anime_list,
        'query': query,
        'user_watchlist_ids': user_watchlist_ids,
    }
    return render(request, 'vault/home.html', context)


@login_required
def add_to_watchlist(request, mal_id):
    if request.method == 'POST':
        title = request.POST.get('title', 'Unknown')
        image_url = request.POST.get('image_url', '')
        score = request.POST.get('score') or None
        episodes = request.POST.get('episodes') or None
        status_field = request.POST.get('status', 'Finished Airing')
        synopsis = request.POST.get('synopsis', '')
        watchlist_status = request.POST.get('watchlist_status', 'Plan to Watch')

        anime, _ = Anime.objects.get_or_create(
            mal_id=mal_id,
            defaults={
                'title': title,
                'image_url': image_url,
                'score': float(score) if score else None,
                'episodes': int(episodes) if episodes and str(episodes).isdigit() else None,
                'status': status_field,
                'synopsis': synopsis,
            }
        )

        Watchlist.objects.update_or_create(
            user=request.user,
            anime=anime,
            defaults={'status': watchlist_status}
        )
        messages.success(request, f"'{title}' added to your {watchlist_status} list!")

    return redirect(request.META.get('HTTP_REFERER', 'home'))


@login_required
def my_watchlist(request):
    selected_status = request.GET.get('status', 'All')
    if selected_status and selected_status != 'All':
        watchlist_entries = Watchlist.objects.filter(user=request.user, status=selected_status).select_related('anime')
    else:
        watchlist_entries = Watchlist.objects.filter(user=request.user).select_related('anime')

    context = {
        'watchlist_entries': watchlist_entries,
        'selected_status': selected_status,
        'status_choices': ['All', 'Watching', 'Completed', 'Plan to Watch', 'Dropped'],
    }
    return render(request, 'vault/watchlist.html', context)


@login_required
def remove_from_watchlist(request, entry_id):
    entry = get_object_or_404(Watchlist, id=entry_id, user=request.user)
    title = entry.anime.title
    entry.delete()
    messages.info(request, f"Removed '{title}' from your watchlist.")
    return redirect('my_watchlist')