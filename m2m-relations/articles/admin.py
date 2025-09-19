from django.contrib import admin
from django.core.exceptions import ValidationError
from django.forms import BaseInlineFormSet
from .models import Article, Scope, Tag


class RelationshipInlineFormset(BaseInlineFormSet):
    def clean(self):
        count_main = 0
        has_tags = False
        for form in self.forms:

            if not form.cleaned_data or form.cleaned_data.get('DELETE', False):
                continue
            has_tags = True
            is_main = form.cleaned_data.get('is_main', False)
            if is_main:
                count_main += 1

        if count_main > 1:
            raise ValidationError('Только один тег может быть основным')
        if count_main == 0 and has_tags:
            raise ValidationError('Один тэг должен быть основным')
        return super().clean()  # вызываем базовый код переопределяемого метода

class RelationshipInline(admin.TabularInline):
    model = Scope
    formset = RelationshipInlineFormset

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    inlines = [RelationshipInline]

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    pass
