from django.shortcuts import render,get_object_or_404
from .models import Curso


def lista_curso(request):
    cursos = Curso.objects.select_related("professor").all()
    return render(request, "cursos/lista.html", {"cursos":cursos})

def detalhe_curso(request, curso_id):
    curso = get_object_or_404(Curso.objects.select_related("professores").prefetch_related("alunos"),id=curso_id,)
    return render(request, "cursos/detalhe.html" , {"curso":curso})


# Create your views here.
