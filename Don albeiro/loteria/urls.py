from django.urls import path
from . import views

app_name = 'loteria'

urlpatterns = [
    # ---- CU-LOT-001: Registrar ----
    # GET/POST /loteria/registrar/ → vista registrar_numero
    path('registrar/', views.registrar_numero, name='registrar'),

    # GET /loteria/exito/ → vista registro_exitoso
    path('exito/', views.registro_exitoso, name='registro_exitoso'),

    # ---- CU-LOT-002: Actualizar ----
    # GET /loteria/listado/ → vista listar_numeros (paso 1 del CU)
    path('listado/', views.listar_numeros, name='listado'),

    # GET/POST /loteria/<pk>/editar/ → vista actualizar_numero
    path('<int:pk>/editar/', views.actualizar_numero, name='actualizar'),

    # GET /loteria/actualizado/ → vista actualizacion_exitosa
    path('actualizado/', views.actualizacion_exitosa, name='actualizacion_exitosa'),

    # ---- CU-LOT-003: Borrar ----
    # GET/POST /loteria/<pk>/borrar/ → vista borrar_numero
    path('<int:pk>/borrar/', views.borrar_numero, name='borrar'),
]
