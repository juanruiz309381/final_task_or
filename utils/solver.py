# -*- coding: utf-8 -*-
"""
Módulo solver.py
Contiene la lógica del algoritmo de transporte/asignación
"""
import numpy as np
import pandas as pd

def balancear_modelo(oferta, demanda, costos, etiquetas_filas=None, etiquetas_cols=None):
    """
    Equilibra el modelo agregando nodos ficticios si Oferta != Demanda.

    Args:
        oferta: Lista de disponibilidades en cada origen
        demanda: Lista de requerimientos en cada destino
        costos: Matriz de costos unitarios
        etiquetas_filas: Nombres personalizados de orígenes
        etiquetas_cols: Nombres personalizados de destinos

    Returns:
        Tupla con datos balanceados y etiquetas actualizadas
    """
    sum_oferta = sum(oferta)
    sum_demanda = sum(demanda)

    oferta_final = list(oferta)
    demanda_final = list(demanda)
    costos_final = [fila[:] for fila in costos]

    # Inicializar etiquetas si no se proporcionan
    if etiquetas_filas is None:
        etiquetas_filas = [f"Origen {i+1}" for i in range(len(oferta))]
    else:
        etiquetas_filas = list(etiquetas_filas)

    if etiquetas_cols is None:
        etiquetas_cols = [f"Destino {j+1}" for j in range(len(demanda))]
    else:
        etiquetas_cols = list(etiquetas_cols)

    desbalance = None

    if sum_oferta > sum_demanda:
        diff = sum_oferta - sum_demanda
        desbalance = {
            'tipo': 'exceso_oferta',
            'cantidad': diff,
            'mensaje': f"⚠️ Exceso de Oferta: +{diff} unidades. Creando Destino Ficticio."
        }
        demanda_final.append(diff)
        etiquetas_cols.append("Destino Ficticio")
        for fila in costos_final:
            fila.append(0)  # Costo 0 para el ficticio

    elif sum_demanda > sum_oferta:
        diff = sum_demanda - sum_oferta
        desbalance = {
            'tipo': 'exceso_demanda',
            'cantidad': diff,
            'mensaje': f"⚠️ Exceso de Demanda: +{diff} unidades. Creando Origen Ficticio."
        }
        oferta_final.append(diff)
        etiquetas_filas.append("Origen Ficticio")
        fila_ficticia = [0] * len(demanda_final)
        costos_final.append(fila_ficticia)
    else:
        desbalance = {
            'tipo': 'balanceado',
            'cantidad': 0,
            'mensaje': "✅ El sistema está perfectamente balanceado."
        }

    return oferta_final, demanda_final, costos_final, etiquetas_filas, etiquetas_cols, desbalance


def algoritmo_costo_minimo(oferta, demanda, costos):
    """
    Implementa el método de costo mínimo para resolver el problema de transporte.

    Args:
        oferta: Lista de disponibilidades
        demanda: Lista de requerimientos
        costos: Matriz de costos unitarios

    Returns:
        Tupla (matriz_asignacion, costo_total, pasos)
    """
    oferta_rest = list(oferta)
    demanda_rest = list(demanda)
    costos_matriz = np.array(costos, dtype=float)
    filas, cols = costos_matriz.shape
    asignacion = np.zeros((filas, cols))
    costo_total = 0
    pasos = []  # Para mostrar el proceso paso a paso

    iteracion = 1

    # Iterar mientras exista oferta y demanda por asignar
    while sum(oferta_rest) > 0 and sum(demanda_rest) > 0:
        min_cost = np.min(costos_matriz)
        if min_cost == np.inf:
            break

        # Encontrar coordenadas del costo mínimo
        posiciones = np.argwhere(costos_matriz == min_cost)
        r, c = posiciones[0]

        # Determinar cantidad a asignar
        cantidad = min(oferta_rest[r], demanda_rest[c])

        if cantidad > 0:
            asignacion[r, c] = cantidad
            costo_parcial = cantidad * min_cost

            # Guardar paso
            pasos.append({
                'iteracion': iteracion,
                'origen': r,
                'destino': c,
                'cantidad': cantidad,
                'costo_unitario': min_cost,
                'costo_parcial': costo_parcial
            })

            oferta_rest[r] -= cantidad
            demanda_rest[c] -= cantidad
            costo_total += costo_parcial
            iteracion += 1

        # Tachar filas o columnas agotadas
        if oferta_rest[r] == 0:
            costos_matriz[r, :] = np.inf
        if demanda_rest[c] == 0:
            costos_matriz[:, c] = np.inf

    return asignacion, costo_total, pasos


def calcular_costo_naive(oferta, demanda, costos):
    """
    Calcula el costo de una asignación naive (primera disponible) para comparación.
    """
    oferta_rest = list(oferta)
    demanda_rest = list(demanda)
    filas = len(oferta)
    cols = len(demanda)
    costo_total = 0

    for i in range(filas):
        for j in range(cols):
            if oferta_rest[i] > 0 and demanda_rest[j] > 0:
                cantidad = min(oferta_rest[i], demanda_rest[j])
                costo_total += cantidad * costos[i][j]
                oferta_rest[i] -= cantidad
                demanda_rest[j] -= cantidad

    return costo_total


def crear_dataframe_resultado(asignacion, etiquetas_filas, etiquetas_cols):
    """
    Convierte la matriz de asignación en un DataFrame de pandas.
    """
    return pd.DataFrame(asignacion, index=etiquetas_filas, columns=etiquetas_cols)


def validar_datos(oferta, demanda, costos):
    """
    Valida que los datos ingresados sean correctos.

    Returns:
        Tupla (es_valido, mensaje_error)
    """
    # Validar que las listas no estén vacías
    if not oferta or not demanda or not costos:
        return False, "Los datos no pueden estar vacíos"

    # Validar que todos los valores sean positivos
    if any(x < 0 for x in oferta):
        return False, "La oferta no puede tener valores negativos"

    if any(x < 0 for x in demanda):
        return False, "La demanda no puede tener valores negativos"

    # Validar dimensiones de la matriz de costos
    if len(costos) != len(oferta):
        return False, "La matriz de costos debe tener tantas filas como orígenes"

    for fila in costos:
        if len(fila) != len(demanda):
            return False, "Cada fila de costos debe tener tantas columnas como destinos"
        if any(x < 0 for x in fila):
            return False, "Los costos no pueden ser negativos"

    return True, "Datos válidos"
