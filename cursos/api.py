from typing import List, Optional
from enum import Enum

from ninja import NinjaAPI, Schema
from ninja.pagination import paginate, PageNumberPagination
from django.shortcuts import get_object_or_404

from .models import Curso, Professor, Aluno

api = NinjaAPI()


# --- Schemas Professor ---

class ProfessorIn(Schema):
    nome: str

class ProfessorOut(Schema):
    id: int
    nome: str

class ProfessorComCursosOut(Schema):
    id: int
    nome: str
    cursos: List[str]  # lista de nomes dos cursos

    @staticmethod
    def resolve_cursos(obj):
        return [curso.nome for curso in obj.cursos.all()]


# --- Schemas Aluno ---

class AlunoIn(Schema):
    nome: str
    numero: int
    email: str

class AlunoOut(Schema):
    id: int
    nome: str
    numero: int
    email: str


# --- Schemas Curso ---

class CursoIn(Schema):
    nome: str
    professor_id: int

class CursoOut(Schema):
    id: int
    nome: str
    professor: ProfessorOut

class CursoDetalheOut(Schema):
    id: int
    nome: str
    professor: ProfessorOut
    alunos: List[AlunoOut]
    data_inicio: str
    data_fim: str
    preco: float

    @staticmethod
    def resolve_alunos(obj):
        return obj.alunos.all()


# --- Enum ordenação ---

class SortEnum(str, Enum):
    asc = "asc"
    desc = "desc"


# --- Endpoints Cursos ---

@api.get("/cursos", response=List[CursoOut])
@paginate(PageNumberPagination, page_size=10)
def listar_cursos(request, sort: Optional[SortEnum] = None):
    qs = Curso.objects.select_related("professor").all()
    if sort == SortEnum.asc:
        qs = qs.order_by("nome")
    elif sort == SortEnum.desc:
        qs = qs.order_by("-nome")
    return qs


@api.get("/cursos/{curso_id}", response=CursoDetalheOut)
def detalhe_curso(request, curso_id: int):
    return get_object_or_404(
        Curso.objects.select_related("professor").prefetch_related("alunos"),
        id=curso_id,
    )


@api.put("/cursos/{curso_id}", response=CursoOut)
def atualizar_curso(request, curso_id: int, payload: CursoIn):
    curso = get_object_or_404(Curso, id=curso_id)
    curso.nome = payload.nome
    curso.professor_id = payload.professor_id
    curso.save()
    return curso


@api.delete("/cursos/{curso_id}")
def apagar_curso(request, curso_id: int):
    curso = get_object_or_404(Curso, id=curso_id)
    if curso.alunos.exists():
        return api.create_response(
            request,
            {"message": "Curso tem alunos inscritos"},
            status=400,
        )
    curso.delete()
    return {"message": "Curso apagado com sucesso"}


# --- Endpoints Alunos ---

@api.get("/alunos", response=List[AlunoOut])
@paginate(PageNumberPagination, page_size=10)
def listar_alunos(request, search: Optional[str] = None):
    qs = Aluno.objects.all()
    if search:
        qs = qs.filter(nome__icontains=search)
    return qs


@api.post("/alunos", response=AlunoOut)
def criar_aluno(request, payload: AlunoIn):
    if Aluno.objects.filter(numero=payload.numero).exists():
        return api.create_response(
            request,
            {"message": "Número de aluno já existe"},
            status=400,
        )
    aluno = Aluno.objects.create(**payload.dict())
    return aluno


# --- Endpoints Professor ---

@api.get("/professores/{professor_id}", response=ProfessorComCursosOut)
def detalhe_professor(request, professor_id: int):
    return get_object_or_404(
        Professor.objects.prefetch_related("cursos"),
        id=professor_id,
    )