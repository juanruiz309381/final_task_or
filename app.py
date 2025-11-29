# -*- coding: utf-8 -*-
"""
Aplicación de Optimización de Transporte/Asignación
Investigación de Operaciones - ITM 2025-2
"""
import streamlit as st
import pandas as pd
import numpy as np
from utils import (
    balancear_modelo, algoritmo_costo_minimo, calcular_costo_naive,
    crear_dataframe_resultado, validar_datos,
    TEMAS, obtener_tema, obtener_ejemplo, listar_temas, generar_problema_aleatorio,
    crear_heatmap_costos, crear_heatmap_asignacion, crear_diagrama_sankey,
    crear_grafico_comparacion, crear_grafico_oferta_demanda, crear_tabla_pasos,
    crear_gauge_ahorro, crear_grafico_distribucion_costos
)

# Configuración de la página
st.set_page_config(
    page_title="OptiTransport - Optimizador de Transporte",
    page_icon="🚚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilos personalizados
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        background: linear-gradient(90deg, #6C63FF, #00D4AA);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        height: 3rem;
        font-weight: bold;
        font-size: 1.1rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

# Inicializar session_state
if 'historial' not in st.session_state:
    st.session_state.historial = []
if 'problema_resuelto' not in st.session_state:
    st.session_state.problema_resuelto = False
if 'resultado' not in st.session_state:
    st.session_state.resultado = None
if 'medallas' not in st.session_state:
    st.session_state.medallas = set()
if 'contador_problemas' not in st.session_state:
    st.session_state.contador_problemas = 0


def otorgar_medalla(tipo):
    """Otorga medallas por logros"""
    if tipo not in st.session_state.medallas:
        st.session_state.medallas.add(tipo)
        return True
    return False


def mostrar_bienvenida():
    """Muestra la pantalla de bienvenida"""
    st.markdown('<h1 class="main-header">🚚 OptiTransport</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Optimizador Inteligente de Problemas de Transporte y Asignación</p>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("📊 **Fácil de usar**\nInterfaz intuitiva y visual")
    with col2:
        st.success("⚡ **Rápido**\nResultados instantáneos")
    with col3:
        st.warning("🎯 **Preciso**\nAlgoritmo de costo mínimo")


def sidebar_menu():
    """Crea el menú lateral"""
    with st.sidebar:
        st.image("https://img.icons8.com/fluency/96/null/truck.png", width=80)
        st.title("OptiTransport")

        # Selector de modo
        st.markdown("### 🎯 Modo de Trabajo")
        modo = st.radio(
            "Selecciona cómo quieres trabajar:",
            ["🎨 Temas Predefinidos", "✏️ Problema Personalizado", "🎲 Modo Desafío"],
            label_visibility="collapsed"
        )

        st.divider()

        # Medallas desbloqueadas
        if st.session_state.medallas:
            st.markdown("### 🏆 Logros Desbloqueados")
            medallas_info = {
                'primer_problema': '🥇 Primer Problema',
                'ahorrador': '💰 Ahorrador Experto',
                'experto': '🎓 Experto en Optimización',
                'desafiante': '🎮 Maestro de Desafíos'
            }
            for medalla in st.session_state.medallas:
                if medalla in medallas_info:
                    st.success(medallas_info[medalla])

        st.divider()

        # Estadísticas
        st.markdown("### 📈 Estadísticas")
        st.metric("Problemas Resueltos", st.session_state.contador_problemas)

        st.divider()

        # Modo oscuro/claro (simulado)
        tema_visual = st.checkbox("🌙 Modo Oscuro", value=False)

        st.divider()
        st.markdown("---")
        st.markdown("**Desarrollado para:**")
        st.markdown("ITM - Investigación de Operaciones 2025-2")

    return modo, tema_visual


def cargar_tema_predefinido():
    """Interfaz para cargar temas predefinidos"""
    st.markdown("### 🎨 Selecciona un Tema")

    # Inicializar session_state para tema seleccionado
    if 'tema_seleccionado' not in st.session_state:
        st.session_state.tema_seleccionado = None
    if 'ejemplo_idx' not in st.session_state:
        st.session_state.ejemplo_idx = 0

    # Crear cards para cada tema
    temas_disponibles = listar_temas()

    # Mostrar temas en columnas
    cols = st.columns(3)

    for idx, tema_key in enumerate(temas_disponibles):
        tema = obtener_tema(tema_key)
        with cols[idx % 3]:
            if st.button(
                f"{tema['nombre']}\n\n{tema['descripcion']}",
                key=f"tema_{tema_key}",
                use_container_width=True
            ):
                st.session_state.tema_seleccionado = tema_key
                st.session_state.ejemplo_idx = 0  # Resetear ejemplo al cambiar tema

    if st.session_state.tema_seleccionado:
        tema = obtener_tema(st.session_state.tema_seleccionado)

        col1, col2 = st.columns([3, 1])
        with col1:
            st.success(f"✅ Tema seleccionado: {tema['nombre']}")
        with col2:
            if st.button("🔄 Cambiar Tema", key="cambiar_tema"):
                st.session_state.tema_seleccionado = None
                st.session_state.ejemplo_idx = 0
                st.rerun()

        # Selector de ejemplo
        st.markdown("#### Selecciona un Escenario")
        ejemplos = tema['ejemplos']
        nombres_ejemplos = [ej['nombre'] for ej in ejemplos]

        ejemplo_idx = st.selectbox(
            "Escenario:",
            range(len(nombres_ejemplos)),
            format_func=lambda x: nombres_ejemplos[x],
            key="selector_ejemplo"
        )

        # Guardar en session_state
        st.session_state.ejemplo_idx = ejemplo_idx

        ejemplo = ejemplos[ejemplo_idx]

        # Mostrar información del problema
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"**{tema['emoji_origen']} Orígenes:** {len(ejemplo['oferta'])}")
            st.markdown(f"**Oferta Total:** {sum(ejemplo['oferta'])} {tema['unidad']}")
        with col2:
            st.markdown(f"**{tema['emoji_destino']} Destinos:** {len(ejemplo['demanda'])}")
            st.markdown(f"**Demanda Total:** {sum(ejemplo['demanda'])} {tema['unidad']}")

        # Mostrar datos en tabs
        tab1, tab2, tab3 = st.tabs(["📊 Oferta", "📦 Demanda", "💰 Costos"])

        with tab1:
            df_oferta = pd.DataFrame({
                'Origen': ejemplo['etiquetas_filas'],
                'Disponibilidad': ejemplo['oferta']
            })
            st.dataframe(df_oferta, use_container_width=True, hide_index=True)

        with tab2:
            df_demanda = pd.DataFrame({
                'Destino': ejemplo['etiquetas_cols'],
                'Requerimiento': ejemplo['demanda']
            })
            st.dataframe(df_demanda, use_container_width=True, hide_index=True)

        with tab3:
            df_costos = pd.DataFrame(
                ejemplo['costos'],
                index=ejemplo['etiquetas_filas'],
                columns=ejemplo['etiquetas_cols']
            )
            st.dataframe(df_costos, use_container_width=True)

            # Heatmap de costos
            fig_costos = crear_heatmap_costos(
                ejemplo['costos'],
                ejemplo['etiquetas_filas'],
                ejemplo['etiquetas_cols']
            )
            st.plotly_chart(fig_costos, use_container_width=True)

        # Botón para resolver
        if st.button("🚀 ¡OPTIMIZAR AHORA!", type="primary", use_container_width=True):
            resolver_problema(
                ejemplo['oferta'],
                ejemplo['demanda'],
                ejemplo['costos'],
                ejemplo['etiquetas_filas'],
                ejemplo['etiquetas_cols'],
                tema
            )


def crear_problema_personalizado():
    """Interfaz para crear problemas personalizados"""
    st.markdown("### ✏️ Crea tu Problema Personalizado")

    col1, col2 = st.columns(2)
    with col1:
        num_origenes = st.slider("Número de Orígenes", 2, 5, 3)
    with col2:
        num_destinos = st.slider("Número de Destinos", 2, 5, 3)

    # Nombres personalizados
    st.markdown("#### 🏷️ Nombres Personalizados (Opcional)")
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Orígenes:**")
        etiquetas_filas = []
        for i in range(num_origenes):
            nombre = st.text_input(
                f"Origen {i+1}",
                value=f"Origen {i+1}",
                key=f"origen_{i}",
                label_visibility="collapsed"
            )
            etiquetas_filas.append(nombre)

    with col2:
        st.markdown("**Destinos:**")
        etiquetas_cols = []
        for j in range(num_destinos):
            nombre = st.text_input(
                f"Destino {j+1}",
                value=f"Destino {j+1}",
                key=f"destino_{j}",
                label_visibility="collapsed"
            )
            etiquetas_cols.append(nombre)

    # Ingreso de datos
    st.markdown("#### 📊 Datos del Problema")

    tab1, tab2, tab3 = st.tabs(["Oferta", "Demanda", "Costos"])

    with tab1:
        st.markdown("**Ingresa la oferta (disponibilidad) en cada origen:**")
        oferta = []
        cols_oferta = st.columns(num_origenes)
        for i in range(num_origenes):
            with cols_oferta[i]:
                val = st.number_input(
                    etiquetas_filas[i],
                    min_value=0,
                    value=100,
                    step=10,
                    key=f"oferta_{i}"
                )
                oferta.append(val)

    with tab2:
        st.markdown("**Ingresa la demanda (requerimiento) en cada destino:**")
        demanda = []
        cols_demanda = st.columns(num_destinos)
        for j in range(num_destinos):
            with cols_demanda[j]:
                val = st.number_input(
                    etiquetas_cols[j],
                    min_value=0,
                    value=100,
                    step=10,
                    key=f"demanda_{j}"
                )
                demanda.append(val)

    with tab3:
        st.markdown("**Ingresa la matriz de costos unitarios:**")
        costos = []

        # Crear tabla editable
        data_costos = {}
        for j, col_name in enumerate(etiquetas_cols):
            data_costos[col_name] = [10.0] * num_origenes

        df_costos_input = pd.DataFrame(data_costos, index=etiquetas_filas)

        edited_df = st.data_editor(
            df_costos_input,
            use_container_width=True,
            num_rows="fixed"
        )

        costos = edited_df.values.tolist()

        # Preview del heatmap
        if st.checkbox("👁️ Vista Previa del Mapa de Calor"):
            fig_preview = crear_heatmap_costos(costos, etiquetas_filas, etiquetas_cols, "Vista Previa - Matriz de Costos")
            st.plotly_chart(fig_preview, use_container_width=True)

    # Verificar balance
    total_oferta = sum(oferta)
    total_demanda = sum(demanda)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Oferta", total_oferta)
    with col2:
        st.metric("Total Demanda", total_demanda)
    with col3:
        diferencia = abs(total_oferta - total_demanda)
        st.metric("Diferencia", diferencia)

    if total_oferta != total_demanda:
        st.warning("⚠️ El problema está desbalanceado. Se agregará un nodo ficticio automáticamente.")

    # Botón resolver
    if st.button("🚀 ¡RESOLVER PROBLEMA!", type="primary", use_container_width=True):
        # Validar datos
        es_valido, mensaje = validar_datos(oferta, demanda, costos)
        if not es_valido:
            st.error(f"❌ Error en los datos: {mensaje}")
        else:
            resolver_problema(oferta, demanda, costos, etiquetas_filas, etiquetas_cols)


def modo_desafio():
    """Modo desafío con problema aleatorio"""
    st.markdown("### 🎲 Modo Desafío")
    st.info("¡Pon a prueba tus habilidades! Genera un problema aleatorio y resuélvelo.")

    col1, col2 = st.columns(2)
    with col1:
        dificultad = st.select_slider(
            "Nivel de Dificultad",
            options=["Fácil", "Medio", "Difícil", "Extremo"]
        )

    # Parámetros según dificultad
    params = {
        "Fácil": (2, 3, 150, 15),
        "Medio": (3, 4, 200, 20),
        "Difícil": (4, 5, 300, 30),
        "Extremo": (5, 5, 500, 50)
    }

    num_orig, num_dest, max_of, max_cost = params[dificultad]

    with col2:
        st.metric("Configuración", f"{num_orig}×{num_dest}")

    if st.button("🎲 GENERAR DESAFÍO", use_container_width=True):
        problema = generar_problema_aleatorio(num_orig, num_dest, max_of, max_cost)

        st.session_state.desafio_actual = problema
        st.success("✅ ¡Desafío generado!")

    if 'desafio_actual' in st.session_state:
        problema = st.session_state.desafio_actual

        # Mostrar el problema
        st.markdown("#### 📋 Problema a Resolver")

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**Oferta:**")
            df_of = pd.DataFrame({
                'Origen': problema['etiquetas_filas'],
                'Disponibilidad': problema['oferta']
            })
            st.dataframe(df_of, hide_index=True, use_container_width=True)

        with col2:
            st.markdown("**Demanda:**")
            df_dem = pd.DataFrame({
                'Destino': problema['etiquetas_cols'],
                'Requerimiento': problema['demanda']
            })
            st.dataframe(df_dem, hide_index=True, use_container_width=True)

        st.markdown("**Matriz de Costos:**")
        df_cost = pd.DataFrame(
            problema['costos'],
            index=problema['etiquetas_filas'],
            columns=problema['etiquetas_cols']
        )
        st.dataframe(df_cost, use_container_width=True)

        if st.button("🚀 RESOLVER DESAFÍO", type="primary", use_container_width=True):
            resolver_problema(
                problema['oferta'],
                problema['demanda'],
                problema['costos'],
                problema['etiquetas_filas'],
                problema['etiquetas_cols']
            )

            # Otorgar medalla
            if otorgar_medalla('desafiante'):
                st.balloons()
                st.success("🎮 ¡Desbloqueaste la medalla 'Maestro de Desafíos'!")


def resolver_problema(oferta, demanda, costos, etiquetas_filas, etiquetas_cols, tema=None):
    """Resuelve el problema y muestra los resultados"""

    with st.spinner("🔄 Optimizando... ¡Espera un momento!"):
        # Balancear
        of_bal, dem_bal, cost_bal, lbl_filas, lbl_cols, info_balance = balancear_modelo(
            oferta, demanda, costos, etiquetas_filas, etiquetas_cols
        )

        # Resolver
        matriz_asig, costo_optimo, pasos = algoritmo_costo_minimo(of_bal, dem_bal, cost_bal)

        # Calcular costo naive
        costo_naive = calcular_costo_naive(of_bal, dem_bal, cost_bal)

        # Crear DataFrame resultado
        df_resultado = crear_dataframe_resultado(matriz_asig, lbl_filas, lbl_cols)

        # Guardar en session_state
        st.session_state.resultado = {
            'df_resultado': df_resultado,
            'costo_optimo': costo_optimo,
            'costo_naive': costo_naive,
            'pasos': pasos,
            'info_balance': info_balance,
            'lbl_filas': lbl_filas,
            'lbl_cols': lbl_cols,
            'tema': tema,
            'oferta_bal': of_bal,
            'demanda_bal': dem_bal,
            'costos_bal': cost_bal
        }
        st.session_state.problema_resuelto = True
        st.session_state.contador_problemas += 1

        # Otorgar medallas
        if st.session_state.contador_problemas == 1:
            if otorgar_medalla('primer_problema'):
                st.balloons()
                st.success("🥇 ¡Desbloqueaste tu primera medalla: 'Primer Problema'!")

        ahorro_porcentaje = ((costo_naive - costo_optimo) / costo_naive * 100) if costo_naive > 0 else 0
        if ahorro_porcentaje > 30:
            if otorgar_medalla('ahorrador'):
                st.success("💰 ¡Desbloqueaste la medalla 'Ahorrador Experto' (>30% de ahorro)!")

        if st.session_state.contador_problemas >= 5:
            if otorgar_medalla('experto'):
                st.success("🎓 ¡Desbloqueaste la medalla 'Experto en Optimización' (5+ problemas resueltos)!")

    mostrar_resultados()


def mostrar_resultados():
    """Muestra los resultados de la optimización"""
    if not st.session_state.problema_resuelto or st.session_state.resultado is None:
        return

    resultado = st.session_state.resultado
    st.markdown("---")
    st.markdown("## 🎉 ¡Problema Resuelto!")

    # Información de balance
    st.info(resultado['info_balance']['mensaje'])

    # Métricas principales
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "💰 Costo Óptimo",
            f"${resultado['costo_optimo']:,.2f}",
            delta=None
        )

    with col2:
        st.metric(
            "📊 Costo Naive",
            f"${resultado['costo_naive']:,.2f}",
            delta=None
        )

    with col3:
        ahorro = resultado['costo_naive'] - resultado['costo_optimo']
        porcentaje = (ahorro / resultado['costo_naive'] * 100) if resultado['costo_naive'] > 0 else 0
        st.metric(
            "💎 Ahorro",
            f"${ahorro:,.2f}",
            delta=f"-{porcentaje:.1f}%",
            delta_color="inverse"
        )

    # Tabs de resultados
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📊 Matriz Solución",
        "🌊 Diagrama de Flujo",
        "📈 Comparación",
        "🔍 Paso a Paso",
        "📥 Exportar"
    ])

    with tab1:
        st.markdown("### Matriz de Asignación Óptima")
        st.dataframe(resultado['df_resultado'], use_container_width=True)

        # Heatmap
        color_scheme = 'YlGnBu'
        if resultado['tema']:
            # Intentar usar colores del tema
            color_scheme = 'Blues'

        fig_heatmap = crear_heatmap_asignacion(
            resultado['df_resultado'],
            resultado['costo_optimo'],
            color_scheme
        )
        st.plotly_chart(fig_heatmap, use_container_width=True)

    with tab2:
        st.markdown("### Diagrama de Sankey - Flujo de Asignaciones")
        fig_sankey = crear_diagrama_sankey(
            resultado['df_resultado'],
            resultado['lbl_filas'],
            resultado['lbl_cols'],
            resultado['tema']
        )
        st.plotly_chart(fig_sankey, use_container_width=True)

    with tab3:
        st.markdown("### Comparación de Métodos")

        col1, col2 = st.columns([2, 1])

        with col1:
            fig_comparacion = crear_grafico_comparacion(
                resultado['costo_naive'],
                resultado['costo_optimo']
            )
            st.plotly_chart(fig_comparacion, use_container_width=True)

        with col2:
            ahorro_pct = ((resultado['costo_naive'] - resultado['costo_optimo']) / resultado['costo_naive'] * 100) if resultado['costo_naive'] > 0 else 0
            fig_gauge = crear_gauge_ahorro(ahorro_pct)
            st.plotly_chart(fig_gauge, use_container_width=True)

        # Gráfico oferta vs demanda
        fig_of_dem = crear_grafico_oferta_demanda(
            resultado['oferta_bal'],
            resultado['demanda_bal'],
            resultado['lbl_filas'],
            resultado['lbl_cols']
        )
        st.plotly_chart(fig_of_dem, use_container_width=True)

    with tab4:
        st.markdown("### Proceso de Optimización Paso a Paso")

        if resultado['pasos']:
            df_pasos = crear_tabla_pasos(
                resultado['pasos'],
                resultado['lbl_filas'],
                resultado['lbl_cols']
            )
            st.dataframe(df_pasos, use_container_width=True, hide_index=True)

            st.success(f"✅ Proceso completado en {len(resultado['pasos'])} iteraciones")
        else:
            st.warning("No hay pasos para mostrar")

    with tab5:
        st.markdown("### Exportar Resultados")

        col1, col2 = st.columns(2)

        with col1:
            # Exportar como CSV
            csv = resultado['df_resultado'].to_csv(index=True)
            st.download_button(
                label="📥 Descargar CSV",
                data=csv,
                file_name="resultado_optimizacion.csv",
                mime="text/csv",
                use_container_width=True
            )

        with col2:
            # Exportar como Excel
            # Crear un buffer
            from io import BytesIO
            buffer = BytesIO()
            with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
                resultado['df_resultado'].to_excel(writer, sheet_name='Asignación')

                if resultado['pasos']:
                    df_pasos = crear_tabla_pasos(
                        resultado['pasos'],
                        resultado['lbl_filas'],
                        resultado['lbl_cols']
                    )
                    df_pasos.to_excel(writer, sheet_name='Pasos', index=False)

            st.download_button(
                label="📥 Descargar Excel",
                data=buffer.getvalue(),
                file_name="resultado_optimizacion.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                use_container_width=True
            )

        # Generar código Python
        st.markdown("#### 🐍 Código Python del Problema")
        codigo = f"""# Código generado por OptiTransport
import numpy as np

# Datos del problema
oferta = {resultado['oferta_bal']}
demanda = {resultado['demanda_bal']}
costos = {resultado['costos_bal']}

# Etiquetas
etiquetas_filas = {resultado['lbl_filas']}
etiquetas_cols = {resultado['lbl_cols']}

# Resultado óptimo: ${resultado['costo_optimo']:,.2f}
"""
        st.code(codigo, language='python')

        st.download_button(
            label="📥 Descargar Código Python",
            data=codigo,
            file_name="problema_optimizacion.py",
            mime="text/plain",
            use_container_width=True
        )

    # Botón para resolver otro problema
    st.markdown("---")
    if st.button("🔄 Resolver Otro Problema", use_container_width=True):
        st.session_state.problema_resuelto = False
        st.session_state.resultado = None
        st.rerun()


# =========================
# FUNCIÓN PRINCIPAL
# =========================

def main():
    """Función principal de la aplicación"""

    # Mostrar bienvenida
    mostrar_bienvenida()

    # Menú lateral
    modo, tema_visual = sidebar_menu()

    st.markdown("---")

    # Renderizar según el modo seleccionado
    if not st.session_state.problema_resuelto:
        if modo == "🎨 Temas Predefinidos":
            cargar_tema_predefinido()
        elif modo == "✏️ Problema Personalizado":
            crear_problema_personalizado()
        elif modo == "🎲 Modo Desafío":
            modo_desafio()
    else:
        mostrar_resultados()


if __name__ == "__main__":
    main()
