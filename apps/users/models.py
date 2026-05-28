from django.db import models


class Profile(models.Model):
    """Расширенный профиль пользователя."""

    class Role(models.TextChoices):
        INTERN = 'intern', 'Практикант'
        DEVELOPER = 'developer', 'Разработчик'
        MENTOR = 'mentor', 'Ментор'

    username = models.CharField('Имя пользователя', max_length=50, unique=True)
    full_name = models.CharField('Полное имя', max_length=100)
    email = models.EmailField('Email', unique=True)
    role = models.CharField(
        'Роль',
        max_length=20,
        choices=Role.choices,
        default=Role.INTERN,
    )
    bio = models.TextField('О себе', blank=True)
    created_at = models.DateTimeField('Дата регистрации', auto_now_add=True)

    class Meta:
        verbose_name = 'Профиль'
        verbose_name_plural = 'Профили'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.full_name} ({self.username})'
