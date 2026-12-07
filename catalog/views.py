from django.db.models import Q
from django.shortcuts import render,get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_safe
from .models import Course,Category,SiteSettings

def site_context(request):
    return {'site':SiteSettings.objects.first() or SiteSettings()}
def published():
    return Course.objects.filter(status=Course.Status.PUBLISHED).select_related('category','teacher')
@require_safe
def home(request):
    return render(request,'home.html',{'courses':published().filter(featured=True)[:6],'total':published().count()})
@require_safe
def catalog(request):
    q=request.GET.get('q','').strip()[:120]
    category=request.GET.get('category','')[:100]
    level=request.GET.get('level','')[:30]
    courses=published()
    if q: courses=courses.filter(Q(title__icontains=q)|Q(summary__icontains=q))
    if category: courses=courses.filter(category__slug=category)
    if level in Course.Level.values: courses=courses.filter(level=level)
    return render(request,'catalog.html',{'courses':courses,'q':q,'selected_category':category,'selected_level':level,'categories':Category.objects.filter(course__status=Course.Status.PUBLISHED).distinct(),'levels':Course.Level.choices})
@require_safe
def detail(request,slug):
    return render(request,'detail.html',{'course':get_object_or_404(published(),slug=slug)})
def serialize(c):
    return {'id':c.pk,'slug':c.slug,'title':c.title,'category':c.category.name,'summary':c.summary,'description':c.description,'program':c.modules,'outcomes':c.results,'requirements':c.requirements,'level':c.get_level_display(),'duration':c.duration,'lessons':c.lessons,'price':str(c.price) if c.price is not None else None,'currency':c.currency,'schedule':c.schedule,'teacher':c.teacher.name if c.teacher else None,'cover_url':c.cover_url,'enrollment_open':c.enrollment_open,'enrollment_url':c.enrollment_url if c.enrollment_open else '', 'url':c.get_absolute_url()}
@require_safe
def api_courses(request): return JsonResponse({'courses':[serialize(c) for c in published()]},json_dumps_params={'ensure_ascii':False})
@require_safe
def api_detail(request,slug): return JsonResponse(serialize(get_object_or_404(published(),slug=slug)),json_dumps_params={'ensure_ascii':False})
@require_safe
def health(request): return JsonResponse({'status':'ok'})
