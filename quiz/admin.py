from django.contrib import admin
from django.utils.html import format_html

from .models import Quiz, Question, Answer


class QuizAdmin(admin.ModelAdmin):
    list_display = ('name', 'image_preview')

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="50" height="50" />', obj.image.url)
        return "بدون تصویر"

    image_preview.short_description = "پیش نمایش تصویر"


admin.site.register(Quiz, QuizAdmin)


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('question', 'quiz', 'correct_option')
    list_filter = ('quiz',)
    search_fields = ('question',)


@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
    list_display = ('question', 'user', 'selected_option')
    list_filter = ('user', 'question')
