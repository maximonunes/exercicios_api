from django.test import TestCase
from .models import Professor, Curso


class ProfessorModelTest(TestCase):

    def test_criar_professor(self):
        professor = Professor.objects.create(nome="Ana Silva")
        self.assertEqual(professor.nome, "Ana Silva")
        self.assertIsNotNone(professor.pk)

    def test_recuperar_professor(self):
        Professor.objects.create(nome="Carlos Costa")
        professor_db = Professor.objects.get(nome="Carlos Costa")
        self.assertEqual(professor_db.nome, "Carlos Costa")

    def test_str_professor(self):
        professor = Professor.objects.create(nome="Maria João")
        self.assertEqual(str(professor), "Maria João")


class CursoModelTest(TestCase):

    def setUp(self):
        self.professor = Professor.objects.create(nome="Pedro Ferreira")

    def test_criar_curso(self):
        curso = Curso.objects.create(nome="Django Avançado", professor=self.professor)
        self.assertEqual(curso.nome, "Django Avançado")
        self.assertIsNotNone(curso.pk)

    def test_recuperar_curso(self):
        Curso.objects.create(nome="Python Básico", professor=self.professor)
        curso_db = Curso.objects.get(nome="Python Básico")
        self.assertEqual(curso_db.nome, "Python Básico")

    def test_associacao_professor_a_curso(self):
        curso = Curso.objects.create(nome="API REST", professor=self.professor)
        self.assertEqual(curso.professor, self.professor)
        self.assertEqual(curso.professor.nome, "Pedro Ferreira")

    def test_professor_pode_ter_varios_cursos(self):
        Curso.objects.create(nome="Curso A", professor=self.professor)
        Curso.objects.create(nome="Curso B", professor=self.professor)
        self.assertEqual(self.professor.cursos.count(), 2)

    def test_str_curso(self):
        curso = Curso.objects.create(nome="Machine Learning", professor=self.professor)
        self.assertEqual(str(curso), "Machine Learning")