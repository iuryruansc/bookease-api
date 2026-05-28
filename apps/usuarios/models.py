from django.contrib.auth.models import AbstractUser
from django.db import models

class Usuario(AbstractUser):
    class Papel(models.TextChoices):
        CLIENTE      = 'cliente',      'Cliente'
        PROFISSIONAL = 'profissional', 'Profissional'
        ADMIN        = 'admin',        'Administrador'

    papel = models.CharField(
        max_length=20,
        choices=Papel.choices,
        default=Papel.CLIENTE,
    )
    telefone = models.CharField(max_length=20, blank=True)

    @property
    def is_profissional(self):
        return self.papel == self.Papel.PROFISSIONAL

    @property
    def is_admin_papel(self):
        return self.papel == self.Papel.ADMIN

    def __str__(self):
        return f'{self.get_full_name()} ({self.papel})'