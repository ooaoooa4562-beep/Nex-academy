from django.contrib import admin
from .models import Category,Teacher,Course,SiteSettings
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields={'slug':('name',)}
    search_fields=('name',)
@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    search_fields=('name',)
@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display=('title','category','status','enrollment_open','featured','position','updated_at')
    list_filter=('status','category','level','enrollment_open','featured')
    list_editable=('featured','position')
    search_fields=('title','summary','description')
    prepopulated_fields={'slug':('title',)}
    readonly_fields=('updated_at',)
    actions=('publish','archive','draft')
    fieldsets=(('Основное',{'fields':('title','slug','category','teacher','summary','description','cover_url')}),('Обучение',{'fields':('program','outcomes','requirements','level','duration','lessons','schedule')}),('Запись',{'fields':('price','currency','enrollment_url','enrollment_open')}),('Публикация',{'fields':('status','featured','position','updated_at')}))
    @admin.action(description='Опубликовать выбранные курсы',permissions=['change'])
    def publish(self,request,queryset): queryset.update(status=Course.Status.PUBLISHED)
    @admin.action(description='Архивировать выбранные курсы',permissions=['change'])
    def archive(self,request,queryset): queryset.update(status=Course.Status.ARCHIVED,enrollment_open=False)
    @admin.action(description='Вернуть в черновики',permissions=['change'])
    def draft(self,request,queryset): queryset.update(status=Course.Status.DRAFT)
@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    def has_add_permission(self,request):
        return super().has_add_permission(request) and not SiteSettings.objects.exists()
    def has_delete_permission(self,request,obj=None): return False
