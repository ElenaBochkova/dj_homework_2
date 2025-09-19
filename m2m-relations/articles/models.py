from django.db import models



class Tag(models.Model):
    tag = models.CharField(max_length=200, verbose_name='Название')
        
    def __str__(self):
        return self.tag 
    
    class Meta:
        verbose_name = 'Тэг'
        verbose_name_plural = 'Тэги'

class Article(models.Model):

    title = models.CharField(max_length=256, verbose_name='Название')
    text = models.TextField(verbose_name='Текст')
    published_at = models.DateTimeField(verbose_name='Дата публикации')
    image = models.ImageField(null=True, blank=True, verbose_name='Изображение',)
    scope = models.ManyToManyField(
        Tag,
        through='Scope',
        through_fields=('article', 'topic')
    )

    class Meta:
        verbose_name = 'Статья'
        verbose_name_plural = 'Статьи'

    def __str__(self):
        return self.title
    
class Scope(models.Model):
    topic = models.ForeignKey(Tag, on_delete=models.CASCADE, related_name='scopes')
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='scopes')
    is_main = models.BooleanField(default=False)
    class Meta:
        ordering = ['-is_main', 'topic__tag']
