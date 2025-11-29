# -*- coding: utf-8 -*-
"""
Módulo visualizations.py
Contiene funciones para crear visualizaciones interactivas con Plotly
"""
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np


def crear_heatmap_costos(costos, etiquetas_filas, etiquetas_cols, titulo="Matriz de Costos"):
    """
    Crea un heatmap interactivo de la matriz de costos.

    Args:
        costos: Matriz de costos
        etiquetas_filas: Nombres de los orígenes
        etiquetas_cols: Nombres de los destinos
        titulo: Título del gráfico

    Returns:
        Figura de Plotly
    """
    fig = go.Figure(data=go.Heatmap(
        z=costos,
        x=etiquetas_cols,
        y=etiquetas_filas,
        colorscale='Reds',
        text=costos,
        texttemplate='%{text}',
        textfont={"size": 14},
        colorbar=dict(title="Costo Unitario")
    ))

    fig.update_layout(
        title=titulo,
        xaxis_title="Destinos",
        yaxis_title="Orígenes",
        height=400
    )

    return fig


def crear_heatmap_asignacion(asignacion_df, costo_total, color_scheme='YlGnBu'):
    """
    Crea un heatmap interactivo de la matriz de asignación óptima.

    Args:
        asignacion_df: DataFrame con la asignación óptima
        costo_total: Costo total de la solución
        color_scheme: Esquema de colores de Plotly

    Returns:
        Figura de Plotly
    """
    fig = go.Figure(data=go.Heatmap(
        z=asignacion_df.values,
        x=asignacion_df.columns,
        y=asignacion_df.index,
        colorscale=color_scheme,
        text=asignacion_df.values,
        texttemplate='%{text:.0f}',
        textfont={"size": 14},
        colorbar=dict(title="Unidades")
    ))

    fig.update_layout(
        title=f'Matriz de Asignación Óptima (Costo Total: ${costo_total:,.2f})',
        xaxis_title="Destinos",
        yaxis_title="Orígenes",
        height=500
    )

    return fig


def crear_diagrama_sankey(asignacion_df, etiquetas_filas, etiquetas_cols, tema_info=None):
    """
    Crea un diagrama de Sankey para visualizar el flujo de asignaciones.

    Args:
        asignacion_df: DataFrame con la asignación
        etiquetas_filas: Nombres de orígenes
        etiquetas_cols: Nombres de destinos
        tema_info: Información del tema (opcional)

    Returns:
        Figura de Plotly
    """
    # Preparar datos para Sankey
    source = []
    target = []
    value = []
    labels = list(etiquetas_filas) + list(etiquetas_cols)

    num_origenes = len(etiquetas_filas)

    for i, origen in enumerate(etiquetas_filas):
        for j, destino in enumerate(etiquetas_cols):
            cantidad = asignacion_df.iloc[i, j]
            if cantidad > 0:
                source.append(i)
                target.append(num_origenes + j)
                value.append(cantidad)

    # Personalizar colores si hay tema
    if tema_info:
        node_colors = [tema_info.get('color_primario', '#6C63FF')] * num_origenes + \
                      [tema_info.get('color_secundario', '#00D4AA')] * len(etiquetas_cols)
    else:
        node_colors = ['#6C63FF'] * num_origenes + ['#00D4AA'] * len(etiquetas_cols)

    fig = go.Figure(data=[go.Sankey(
        node=dict(
            pad=15,
            thickness=20,
            line=dict(color="white", width=2),
            label=labels,
            color=node_colors
        ),
        link=dict(
            source=source,
            target=target,
            value=value,
            color='rgba(108, 99, 255, 0.3)'
        )
    )])

    unidad = tema_info.get('unidad', 'unidades') if tema_info else 'unidades'
    fig.update_layout(
        title=f"Flujo de {unidad.capitalize()} - Orígenes → Destinos",
        font=dict(size=12),
        height=500
    )

    return fig


def crear_grafico_comparacion(costo_naive, costo_optimo):
    """
    Crea un gráfico de barras comparando costo naive vs óptimo.

    Args:
        costo_naive: Costo de asignación naive
        costo_optimo: Costo de asignación óptima

    Returns:
        Figura de Plotly
    """
    ahorro = costo_naive - costo_optimo
    porcentaje = (ahorro / costo_naive * 100) if costo_naive > 0 else 0

    fig = go.Figure(data=[
        go.Bar(
            name='Métodos',
            x=['Asignación Naive', 'Asignación Óptima'],
            y=[costo_naive, costo_optimo],
            text=[f'${costo_naive:,.2f}', f'${costo_optimo:,.2f}'],
            textposition='auto',
            marker_color=['#FF6B6B', '#51CF66']
        )
    ])

    fig.update_layout(
        title=f'Comparación de Costos - Ahorro: ${ahorro:,.2f} ({porcentaje:.1f}%)',
        yaxis_title='Costo Total ($)',
        showlegend=False,
        height=400
    )

    return fig


def crear_grafico_oferta_demanda(oferta, demanda, etiquetas_filas, etiquetas_cols):
    """
    Crea un gráfico de barras comparando oferta y demanda.

    Args:
        oferta: Lista de ofertas
        demanda: Lista de demandas
        etiquetas_filas: Nombres de orígenes
        etiquetas_cols: Nombres de destinos

    Returns:
        Figura de Plotly
    """
    fig = go.Figure()

    fig.add_trace(go.Bar(
        name='Oferta',
        x=etiquetas_filas,
        y=oferta,
        marker_color='#6C63FF',
        text=oferta,
        textposition='auto'
    ))

    fig.add_trace(go.Bar(
        name='Demanda',
        x=etiquetas_cols,
        y=demanda,
        marker_color='#00D4AA',
        text=demanda,
        textposition='auto'
    ))

    fig.update_layout(
        title='Oferta vs Demanda',
        yaxis_title='Cantidad',
        barmode='group',
        height=400
    )

    return fig


def crear_tabla_pasos(pasos, etiquetas_filas, etiquetas_cols):
    """
    Crea una tabla formateada con los pasos del algoritmo.

    Args:
        pasos: Lista de diccionarios con información de cada paso
        etiquetas_filas: Nombres de orígenes
        etiquetas_cols: Nombres de destinos

    Returns:
        DataFrame formateado
    """
    if not pasos:
        return pd.DataFrame()

    datos_tabla = []
    for paso in pasos:
        datos_tabla.append({
            'Paso': paso['iteracion'],
            'Origen': etiquetas_filas[paso['origen']],
            'Destino': etiquetas_cols[paso['destino']],
            'Cantidad': int(paso['cantidad']),
            'Costo Unit.': f"${paso['costo_unitario']:.2f}",
            'Costo Parcial': f"${paso['costo_parcial']:.2f}"
        })

    return pd.DataFrame(datos_tabla)


def crear_gauge_ahorro(porcentaje_ahorro):
    """
    Crea un gauge (medidor) mostrando el porcentaje de ahorro.

    Args:
        porcentaje_ahorro: Porcentaje ahorrado

    Returns:
        Figura de Plotly
    """
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=porcentaje_ahorro,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "Ahorro Logrado"},
        delta={'reference': 0, 'suffix': '%'},
        gauge={
            'axis': {'range': [None, 100]},
            'bar': {'color': "#51CF66"},
            'steps': [
                {'range': [0, 25], 'color': "#FFE66D"},
                {'range': [25, 50], 'color': "#C7F464"},
                {'range': [50, 100], 'color': "#51CF66"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 90
            }
        }
    ))

    fig.update_layout(height=300)
    return fig


def crear_grafico_distribucion_costos(costos):
    """
    Crea un histograma de la distribución de costos.

    Args:
        costos: Matriz de costos

    Returns:
        Figura de Plotly
    """
    costos_flat = np.array(costos).flatten()

    fig = go.Figure(data=[go.Histogram(
        x=costos_flat,
        nbinsx=20,
        marker_color='#6C63FF',
        opacity=0.7
    )])

    fig.update_layout(
        title='Distribución de Costos Unitarios',
        xaxis_title='Costo Unitario',
        yaxis_title='Frecuencia',
        height=350
    )

    return fig
