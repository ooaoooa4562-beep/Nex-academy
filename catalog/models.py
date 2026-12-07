from django.db import models
from django.core.validators import URLValidator
from django.urls import reverse
https_only = URLValidator(schemes=['https'])
class Category(models.Model):
    name = models.CharField('Название',max_length=100,unique=True)
    slug = models.SlugField(unique=True)
    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['name']
    def __str__(self): return self.name
class Teacher(models.Model):
    name = models.CharField('Имя',max_length=150)
    bio = models.TextField('Описание',blank=True)
    class Meta:
        verbose_name = 'Преподаватель'
        verbose_name_plural = 'Преподаватели'
    def __str__(self): return self.name
class Course(models.Model):
    class Status(models.TextChoices):
        DRAFT='draft','Черновик'
        PUBLISHED='published','Опубликован'
        ARCHIVED='archived','Архив'
    class Level(models.TextChoices):
        BEGINNER='beginner','Начальный'
        INTERMEDIATE='intermediate','Средний'
        ADVANCED='advanced','Продвинутый'
    title=models.CharField('Название',max_length=160)
    slug=models.SlugField(unique=True,max_length=160)
    category=models.ForeignKey(Category,on_delete=models.PROTECT,verbose_name='Категория')
    teacher=models.ForeignKey(Teacher,on_delete=models.SET_NULL,null=True,blank=True,verbose_name='Преподаватель')
    summary=models.CharField('Краткое описание',max_length=300)
    description=models.TextField('Описание')
    program=models.TextField('Программа (тема на строку)')
    outcomes=models.TextField('Результаты (один на строку)',blank=True)
    requirements=models.TextField('Требования',blank=True)
    duration=models.CharField('Продолжительность',max_length=100,blank=True)
    lessons=models.PositiveIntegerField('Количество уроков',null=True,blank=True)
    price=models.DecimalField('Цена',max_digits=12,decimal_places=2,null=True,blank=True)
    currency=models.CharField('Валюта',max_length=3,default='UZS',choices=[('UZS','UZS'),('USD','USD'),('RUB','RUB')])
    level=models.CharField('Уровень',max_length=20,choices=Level.choices,default=Level.BEGINNER)
    schedule=models.CharField('Расписание',max_length=200,blank=True)
    cover_url=models.URLField('HTTPS URL обложки',blank=True,validators=[https_only])
    enrollment_url=models.URLField('HTTPS ссылка записи',blank=True,validators=[https_only])
    enrollment_open=models.BooleanField('Набор открыт',default=False)
    status=models.CharField('Публикация',max_length=20,choices=Status.choices,default=Status.DRAFT,db_index=True)
    featured=models.BooleanField('На главной',default=False)
    position=models.PositiveIntegerField('Порядок',default=0)
    updated_at=models.DateTimeField(auto_now=True)
    class Meta:
        ordering=['position','title']
        verbose_name='Курс'
        verbose_name_plural='Курсы'
    def __str__(self): return self.title
    def get_absolute_url(self): return reverse('detail',kwargs={'slug':self.slug})
    @property
    def modules(self): return [s.strip() for s in self.program.splitlines() if s.strip()]
    @property
    def results(self): return [s.strip() for s in self.outcomes.splitlines() if s.strip()]
class SiteSettings(models.Model):
    name=models.CharField('Название школы',max_length=100,default='NEX Academy')
    telegram=models.URLField('HTTPS ссылка Telegram',blank=True,validators=[https_only])
    email=models.EmailField('Почта',blank=True)
    privacy=models.TextField('Проверенная политика конфиденциальности',blank=True)
    rules=models.TextField('Правила обучения',blank=True)
    class Meta:
        verbose_name='Настройки сайта'
        verbose_name_plural='Настройки сайта'
    def __str__(self): return self.name
