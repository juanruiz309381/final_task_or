# -*- coding: utf-8 -*-
"""
Paquete utils - Módulos de utilidades para la aplicación
"""
from .solver import (
    balancear_modelo,
    algoritmo_costo_minimo,
    calcular_costo_naive,
    crear_dataframe_resultado,
    validar_datos
)
from .examples import (
    TEMAS,
    obtener_tema,
    obtener_ejemplo,
    listar_temas,
    generar_problema_aleatorio
)
from .visualizations import (
    crear_heatmap_costos,
    crear_heatmap_asignacion,
    crear_diagrama_sankey,
    crear_grafico_comparacion,
    crear_grafico_oferta_demanda,
    crear_tabla_pasos,
    crear_gauge_ahorro,
    crear_grafico_distribucion_costos
)

__all__ = [
    'balancear_modelo',
    'algoritmo_costo_minimo',
    'calcular_costo_naive',
    'crear_dataframe_resultado',
    'validar_datos',
    'TEMAS',
    'obtener_tema',
    'obtener_ejemplo',
    'listar_temas',
    'generar_problema_aleatorio',
    'crear_heatmap_costos',
    'crear_heatmap_asignacion',
    'crear_diagrama_sankey',
    'crear_grafico_comparacion',
    'crear_grafico_oferta_demanda',
    'crear_tabla_pasos',
    'crear_gauge_ahorro',
    'crear_grafico_distribucion_costos'
]
