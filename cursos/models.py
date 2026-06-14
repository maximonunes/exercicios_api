from django.db import models

# Create your models here.


class Professor(models.Model):
    nome = models.CharField(max_length=100)
    def __str__(self):
        return self.nome

    
class Aluno(models.Model):
    nome = models.CharField(max_length=200)
    numero = models.PositiveIntegerField(unique=True)
    fotografia = models.ImageField(upload_to="alunos/fotos/", blank=True, null=True)

    def __str__(self):
        return f"{self.numero} - {self.nome}"
    
class Curso(models.Model):

    nome = models.CharField(max_length=200)
    professor = models.ForeignKey(
        Professor,
        on_delete=models.PROTECT,
        related_name="cursos",
    )
    alunos = models.ManyToManyField(
        Aluno,
        related_name="cursos",
        blank=True,
    )

    def __str__(self):
        return self.nome