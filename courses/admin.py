from django.contrib import admin
from django.utils.html import mark_safe
from ckeditor_uploader.widgets import CKEditorUploadingWidget
from courses.models import Category, Course, Lesson
from django import forms


class CourseForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['description'].required = False


class CourseAdmin(admin.ModelAdmin):
    list_display = ['id', 'subject', 'active', 'category']
    search_fields = ['subject', 'description']
    list_filter = ['id', 'subject']
    readonly_fields = ['avatar']

    form = CourseForm

    def avatar(self, course):
        return mark_safe(f'<img src="{course.image.url}" width="150" height="150" />')


class LessonForm(forms.ModelForm):
    content = forms.CharField(widget=CKEditorUploadingWidget)


class Meta:
    model = Lesson
    fields = '__all__'


class LessonAdmin(admin.ModelAdmin):
    form = LessonForm


admin.site.register(Category)
admin.site.register(Course, CourseAdmin)
admin.site.register(Lesson, LessonAdmin)
