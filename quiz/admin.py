from django.contrib import admin
from .models import Question, ScoreRecord

admin.site.register(Question)
admin.site.register(ScoreRecord)