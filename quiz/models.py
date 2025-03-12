from django.db import models


class Quiz(models.Model):
    name = models.CharField(max_length=255)
    image = models.ImageField(upload_to='quiz_images/')


class Question(models.Model):
    CORRECT_OPTION_CHOICES = (
        ('o1', 'option_1'),
        ('o2', 'option_2'),
        ('o3', 'option_3'),
        ('o4', 'option_4')
    )
    question = models.TextField()

    option_1 = models.TextField()
    option_2 = models.TextField()
    option_3 = models.TextField()
    option_4 = models.TextField()

    correct_option = models.CharField(max_length=2, choices=CORRECT_OPTION_CHOICES)

    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE)


class Answer(models.Model):
    SELECTED_OPTION_CHOICES = (
        ('o1', 'option_1'),
        ('o2', 'option_2'),
        ('o3', 'option_3'),
        ('o4', 'option_4')
    )
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    user = models.ForeignKey('core.CustomUser', on_delete=models.CASCADE)

    selected_option = models.CharField(max_length=2, choices=SELECTED_OPTION_CHOICES)
