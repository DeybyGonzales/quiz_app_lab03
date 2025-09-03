from django.db import models

class Exam(models.Model):
    title = models.CharField(max_length=200, verbose_name="Title")
    description = models.TextField(blank=True, verbose_name="Description")
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    def get_question_count(self):
        return self.questions.count()

class Question(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name='questions')
    text = models.TextField(verbose_name="Question text")

    def __str__(self):
        return self.text[:50]

class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='choices')
    text = models.CharField(max_length=200, verbose_name="Choice text")
    is_correct = models.BooleanField(default=False, verbose_name="Is correct")

    def __str__(self):
        return self.text
