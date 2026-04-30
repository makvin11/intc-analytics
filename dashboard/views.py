from django.shortcuts import render
from django.http import JsonResponse
from django.db.models import Count, Avg
from .models import Review, InstagramPost, Competitor, MonthlyStats

def dashboard(request):
    total = Review.objects.count()
    pos = Review.objects.filter(sentiment='positive').count()
    neg = Review.objects.filter(sentiment='negative').count()
    positivity = round(pos / total * 100) if total else 0
    unanswered = Review.objects.filter(sentiment='negative', is_answered=False).count()
    last_stats = MonthlyStats.objects.last()
    ig_followers = last_stats.ig_followers if last_stats else 0
    avg_r = Review.objects.filter(source='2gis', rating__isnull=False).aggregate(Avg('rating'))['rating__avg']
    avg_rating = round(avg_r, 1) if avg_r else 0
    context = {
        'total_reviews': total, 'positive_count': pos, 'negative_count': neg,
        'positivity': positivity, 'unanswered_neg': unanswered,
        'ig_followers': ig_followers, 'avg_rating': avg_rating,
    }
    return render(request, 'dashboard/itk_app.html', context)

def api_overview(request):
    stats = list(MonthlyStats.objects.values('month','reviews_2gis','reviews_instagram','ig_reach','ig_likes','ig_followers'))
    total = Review.objects.count()
    pos = Review.objects.filter(sentiment='positive').count()
    neg = Review.objects.filter(sentiment='negative').count()
    sources = list(Review.objects.values('source').annotate(count=Count('id')))
    return JsonResponse({'monthly': stats, 'sentiment': {'positive': pos, 'negative': neg, 'neutral': total-pos-neg}, 'sources': sources})

def api_positive(request):
    cats = list(Review.objects.filter(sentiment='positive').values('category').annotate(count=Count('id')).order_by('-count'))
    reviews = list(Review.objects.filter(sentiment='positive').values('author','text','rating','source','created_at').order_by('-created_at')[:5])
    for r in reviews: r['created_at'] = r['created_at'].strftime('%d.%m.%Y')
    return JsonResponse({'categories': cats, 'reviews': reviews})

def api_negative(request):
    cats = list(Review.objects.filter(sentiment='negative').values('category').annotate(count=Count('id')).order_by('-count'))
    reviews = list(Review.objects.filter(sentiment='negative').values('author','text','rating','source','is_answered','created_at').order_by('-created_at')[:5])
    for r in reviews: r['created_at'] = r['created_at'].strftime('%d.%m.%Y')
    return JsonResponse({'categories': cats, 'reviews': reviews})

def api_compare(request):
    competitors = list(Competitor.objects.values('name','rating_2gis','reviews_count','instagram_followers','is_us').order_by('-rating_2gis'))
    return JsonResponse({'competitors': competitors})

def api_instagram(request):
    posts = list(InstagramPost.objects.values('caption','likes','comments','reach','emoji','bg_color').order_by('-likes')[:6])
    stats = list(MonthlyStats.objects.values('month','ig_reach','ig_likes','ig_followers'))
    return JsonResponse({'posts': posts, 'stats': stats})
