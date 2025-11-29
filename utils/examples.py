# -*- coding: utf-8 -*-
"""
Módulo examples.py
Contiene problemas predefinidos por temática
"""

TEMAS = {
    "pizza": {
        "nombre": "🍕 Entregas de Pizza",
        "descripcion": "Optimiza las entregas desde tus pizzerías a los clientes",
        "color_primario": "#FF6B6B",
        "color_secundario": "#FFE66D",
        "emoji_origen": "🏪",
        "emoji_destino": "🏠",
        "unidad": "pizzas",
        "ejemplos": [
            {
                "nombre": "Viernes de Pizza",
                "oferta": [100, 80, 120],
                "demanda": [90, 70, 80, 60],
                "costos": [
                    [4, 8, 6, 5],
                    [5, 3, 7, 6],
                    [6, 5, 4, 3]
                ],
                "etiquetas_filas": ["Pizzería Centro", "Pizzería Norte", "Pizzería Sur"],
                "etiquetas_cols": ["Zona A", "Zona B", "Zona C", "Zona D"]
            },
            {
                "nombre": "Súper Bowl Night",
                "oferta": [200, 150],
                "demanda": [100, 120, 130],
                "costos": [
                    [3, 5, 7],
                    [6, 4, 2]
                ],
                "etiquetas_filas": ["Pizzería Megastore", "Pizzería Express"],
                "etiquetas_cols": ["Estadio", "Campus", "Centro Comercial"]
            }
        ]
    },
    "hospital": {
        "nombre": "🏥 Distribución de Vacunas",
        "descripcion": "Distribuye vacunas desde hospitales centrales a centros de salud",
        "color_primario": "#4ECDC4",
        "color_secundario": "#95E1D3",
        "emoji_origen": "🏥",
        "emoji_destino": "💉",
        "unidad": "dosis",
        "ejemplos": [
            {
                "nombre": "Campaña de Vacunación",
                "oferta": [500, 400, 300],
                "demanda": [250, 300, 350, 300],
                "costos": [
                    [2, 4, 6, 8],
                    [3, 2, 5, 7],
                    [5, 6, 3, 2]
                ],
                "etiquetas_filas": ["Hospital Central", "Hospital del Norte", "Hospital del Sur"],
                "etiquetas_cols": ["Centro Salud 1", "Centro Salud 2", "Centro Salud 3", "Centro Salud 4"]
            },
            {
                "nombre": "Emergencia Sanitaria",
                "oferta": [1000, 800],
                "demanda": [600, 500, 700],
                "costos": [
                    [5, 3, 7],
                    [4, 6, 2]
                ],
                "etiquetas_filas": ["Hospital Regional A", "Hospital Regional B"],
                "etiquetas_cols": ["Zona Urbana", "Zona Rural Norte", "Zona Rural Sur"]
            }
        ]
    },
    "navidad": {
        "nombre": "🎄 Logística Navideña",
        "descripcion": "Distribuye regalos desde bodegas a tiendas para la temporada navideña",
        "color_primario": "#C7365F",
        "color_secundario": "#2D882D",
        "emoji_origen": "🎁",
        "emoji_destino": "🏬",
        "unidad": "cajas",
        "ejemplos": [
            {
                "nombre": "Distribución Diciembre",
                "oferta": [300, 250, 200],
                "demanda": [180, 200, 170, 200],
                "costos": [
                    [10, 15, 12, 18],
                    [12, 10, 14, 16],
                    [14, 12, 10, 12]
                ],
                "etiquetas_filas": ["Bodega Principal", "Bodega Norte", "Bodega Sur"],
                "etiquetas_cols": ["Tienda Mall", "Tienda Centro", "Tienda Plaza", "Tienda Outlet"]
            },
            {
                "nombre": "Black Friday",
                "oferta": [500, 400, 300],
                "demanda": [350, 450, 400],
                "costos": [
                    [8, 12, 15],
                    [10, 8, 13],
                    [12, 14, 9]
                ],
                "etiquetas_filas": ["Centro Distribución A", "Centro Distribución B", "Centro Distribución C"],
                "etiquetas_cols": ["Megatienda 1", "Megatienda 2", "Megatienda 3"]
            }
        ]
    },
    "deportes": {
        "nombre": "⚽ Torneo Deportivo",
        "descripcion": "Asigna equipos a canchas minimizando costos de desplazamiento",
        "color_primario": "#6C63FF",
        "color_secundario": "#00D4AA",
        "emoji_origen": "🏃",
        "emoji_destino": "🏟️",
        "unidad": "equipos",
        "ejemplos": [
            {
                "nombre": "Liga Local",
                "oferta": [5, 4, 3],
                "demanda": [4, 3, 5],
                "costos": [
                    [5, 8, 12],
                    [7, 6, 10],
                    [10, 9, 4]
                ],
                "etiquetas_filas": ["Categoría A", "Categoría B", "Categoría C"],
                "etiquetas_cols": ["Cancha Norte", "Cancha Centro", "Cancha Sur"]
            },
            {
                "nombre": "Torneo Intercolegiado",
                "oferta": [8, 6],
                "demanda": [5, 4, 5],
                "costos": [
                    [3, 6, 9],
                    [7, 4, 5]
                ],
                "etiquetas_filas": ["Colegio X", "Colegio Y"],
                "etiquetas_cols": ["Polideportivo 1", "Polideportivo 2", "Polideportivo 3"]
            }
        ]
    },
    "almacen": {
        "nombre": "📦 Logística de Almacén",
        "descripcion": "Optimiza el transporte de mercancía entre almacenes y tiendas",
        "color_primario": "#F4A261",
        "color_secundario": "#E76F51",
        "emoji_origen": "🏭",
        "emoji_destino": "🏪",
        "unidad": "pallets",
        "ejemplos": [
            {
                "nombre": "Distribución Semanal",
                "oferta": [400, 350, 300],
                "demanda": [280, 320, 250, 200],
                "costos": [
                    [12, 15, 10, 18],
                    [14, 12, 16, 14],
                    [16, 18, 12, 10]
                ],
                "etiquetas_filas": ["Almacén Central", "Almacén Regional A", "Almacén Regional B"],
                "etiquetas_cols": ["Tienda 1", "Tienda 2", "Tienda 3", "Tienda 4"]
            },
            {
                "nombre": "Fin de Mes",
                "oferta": [600, 500],
                "demanda": [350, 400, 350],
                "costos": [
                    [8, 11, 14],
                    [10, 9, 12]
                ],
                "etiquetas_filas": ["Almacén Principal", "Almacén Secundario"],
                "etiquetas_cols": ["Sucursal A", "Sucursal B", "Sucursal C"]
            }
        ]
    }
}


def obtener_tema(nombre_tema):
    """
    Obtiene la configuración de un tema específico.

    Args:
        nombre_tema: Clave del tema (ej: "pizza", "hospital")

    Returns:
        Diccionario con la configuración del tema o None si no existe
    """
    return TEMAS.get(nombre_tema)


def obtener_ejemplo(nombre_tema, indice=0):
    """
    Obtiene un ejemplo específico de un tema.

    Args:
        nombre_tema: Clave del tema
        indice: Índice del ejemplo dentro del tema

    Returns:
        Diccionario con el ejemplo o None si no existe
    """
    tema = TEMAS.get(nombre_tema)
    if tema and 0 <= indice < len(tema["ejemplos"]):
        return tema["ejemplos"][indice]
    return None


def listar_temas():
    """
    Lista todos los temas disponibles.

    Returns:
        Lista de nombres de temas
    """
    return list(TEMAS.keys())


def generar_problema_aleatorio(num_origenes=3, num_destinos=4, max_oferta=200, max_costo=20):
    """
    Genera un problema aleatorio para el modo desafío.

    Args:
        num_origenes: Número de orígenes
        num_destinos: Número de destinos
        max_oferta: Oferta/demanda máxima
        max_costo: Costo unitario máximo

    Returns:
        Diccionario con el problema generado
    """
    import random

    oferta = [random.randint(50, max_oferta) for _ in range(num_origenes)]
    demanda = [random.randint(50, max_oferta) for _ in range(num_destinos)]

    # Balancear aproximadamente
    sum_oferta = sum(oferta)
    sum_demanda = sum(demanda)
    if sum_oferta > sum_demanda:
        # Ajustar demanda
        factor = sum_oferta / sum_demanda
        demanda = [int(d * factor) for d in demanda]
    elif sum_demanda > sum_oferta:
        # Ajustar oferta
        factor = sum_demanda / sum_oferta
        oferta = [int(o * factor) for o in oferta]

    costos = [[random.randint(1, max_costo) for _ in range(num_destinos)] for _ in range(num_origenes)]

    etiquetas_filas = [f"Origen {i+1}" for i in range(num_origenes)]
    etiquetas_cols = [f"Destino {j+1}" for j in range(num_destinos)]

    return {
        "nombre": "Problema Aleatorio",
        "oferta": oferta,
        "demanda": demanda,
        "costos": costos,
        "etiquetas_filas": etiquetas_filas,
        "etiquetas_cols": etiquetas_cols
    }
