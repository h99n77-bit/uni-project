import jdatetime
from django.db import models
from django_jalali.db import models as jmodels
from django.utils.timezone import now


class Quiz(models.Model):
    name = models.CharField(max_length=255, verbose_name="نام کوییز")
    image = models.ImageField(upload_to='quiz_images/', verbose_name="تصویر")
    description = models.TextField(blank=True, verbose_name="توضیحات")

    created_at = jmodels.jDateTimeField(default=now, verbose_name="تاریخ ایجاد")

    def get_shamsi_date(self):
        shamsi_date = jdatetime.datetime.fromgregorian(datetime=self.created_at)
        return shamsi_date.strftime('%Y-%m-%d %H:%M')

    def __str__(self):
        return self.name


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

    created_at = jmodels.jDateTimeField(default=now, verbose_name="تاریخ ایجاد")

    def __str__(self):
        return f"{self.quiz.name} - سوال {self.pk}: {self.question[:50]}..."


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

    created_at = jmodels.jDateTimeField(default=now, verbose_name="تاریخ ایجاد")

    @property
    def is_correct(self):
        return self.selected_option == self.question.correct_option

    def __str__(self):
        return f"{self.user.username} → {self.question.question[:30]}..."

    class Meta:
        unique_together = ('question', 'user')
