from django.db import models


class Question(models.Model):
    DIFFICULTY_CHOICES = [
        ('Easy', '簡單'),
        ('Medium', '普通'),
        ('Hard', '困難'),
    ]

    question_text = models.TextField("題目")

    choice_a = models.CharField("選項A", max_length=200)
    choice_b = models.CharField("選項B", max_length=200)
    choice_c = models.CharField("選項C", max_length=200)
    choice_d = models.CharField("選項D", max_length=200)

    correct_answer = models.CharField(
        "正確答案",
        max_length=1
    )

    difficulty = models.CharField(
        "難易度",
        max_length=10,
        choices=DIFFICULTY_CHOICES,
        default='Easy'
    )

    def __str__(self):
        return self.question_text


class ScoreRecord(models.Model):

    name = models.CharField("姓名", max_length=50)
    student_id = models.CharField("學號", max_length=30, blank=True)
    score = models.IntegerField("答對題數")
    total = models.IntegerField("總題數")
    difficulty_score = models.IntegerField("難度分數", default=0)
    used_time = models.IntegerField("作答秒數", default=0)
    created_at = models.DateTimeField("作答時間", auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.score}/{self.total}"