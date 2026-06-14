from django.urls import path
from . import views

urlpatterns = [
    path("", views.lista_cursos, name="lista_cursos"),
    path("<int:curso_id>/", views.detalhe_curso, name="detalhe_curso"),
]