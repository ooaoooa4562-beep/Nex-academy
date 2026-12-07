from django.core.management.base import BaseCommand
from catalog.models import Category,Course,SiteSettings
class Command(BaseCommand):
    help='Create initial sample course programs without overwriting existing content.'
    def handle(self,*args,**options):
        if not SiteSettings.objects.exists(): SiteSettings.objects.create()
        rows=[('python','Python','programming','Программирование','Научись понимать код, решать задачи и создавать программы на Python.','От первых переменных до самостоятельного проекта. Практикуем основы программирования, работу с файлами, библиотеками и API.','Переменные и типы данных\nУсловия и циклы\nКоллекции данных\nФункции и модули\nРабота с файлами и исключениями\nОсновы ООП\nAPI и библиотеки\nИтоговый проект','Понимать базовый синтаксис\nПисать и отлаживать простые программы'),('vibe-coding','Vibe Coding','ai','Искусственный интеллект','Превращай идеи в сайты и приложения с помощью ИИ — и понимай, как они работают.','Работаем с ИИ как с помощником разработчика: формулируем задачи, проверяем результаты, исправляем ошибки и публикуем проекты.','Основы ИИ и промптов\nChatGPT и Codex\nGit и GitHub\nHTML, CSS и JavaScript\nСоздание сайта\nОсновы API и backend\nТестирование и безопасность\nПубликация проекта','Формулировать задачи для ИИ\nПроверять код и создавать собственный сайт')]
        for i,(slug,title,cat_slug,cat_name,summary,description,program,outcomes) in enumerate(rows):
            category,_=Category.objects.get_or_create(slug=cat_slug,defaults={'name':cat_name})
            Course.objects.get_or_create(slug=slug,defaults={'title':title,'category':category,'summary':summary,'description':description,'program':program,'outcomes':outcomes,'status':'published','featured':True,'position':i})
        self.stdout.write(self.style.SUCCESS('Initial courses ready. Enrollment remains closed until configured.'))
