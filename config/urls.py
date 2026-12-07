from django.contrib import admin
from django.urls import path
from catalog import views
admin.site.site_header = 'NEX Academy / Управление'
admin.site.site_title = 'NEX Admin'
admin.site.index_title = 'Управление содержимым'
urlpatterns = [path('',views.home,name='home'),path('courses/',views.catalog,name='catalog'),path('courses/<slug:slug>/',views.detail,name='detail'),path('api/courses/',views.api_courses,name='api_courses'),path('api/courses/<slug:slug>/',views.api_detail,name='api_detail'),path('admin/',admin.site.urls),path('health/',views.health)]
