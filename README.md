# 🚚 OptiTransport - Optimizador de Problemas de Transporte

Aplicación web interactiva para resolver problemas de transporte y asignación utilizando el método de costo mínimo.

**Desarrollado para:** Investigación de Operaciones - ITM 2025-2

## 🌟 Características

### 🎨 Temas Predefinidos
- **🍕 Entregas de Pizza**: Optimiza entregas desde pizzerías a clientes
- **🏥 Distribución de Vacunas**: Distribuye vacunas desde hospitales a centros de salud
- **🎄 Logística Navideña**: Optimiza distribución de regalos para temporada navideña
- **⚽ Torneo Deportivo**: Asigna equipos a canchas minimizando desplazamientos
- **📦 Logística de Almacén**: Optimiza transporte de mercancía entre almacenes y tiendas

### ✨ Funcionalidades Principales
- ✏️ **Problema Personalizado**: Crea tus propios problemas con nombres personalizados
- 🎲 **Modo Desafío**: Genera problemas aleatorios con diferentes niveles de dificultad
- 📊 **Visualizaciones Interactivas**: Heatmaps, diagramas Sankey, gráficos comparativos
- 🏆 **Sistema de Logros**: Desbloquea medallas por tus logros
- 📥 **Exportación**: Descarga resultados en CSV, Excel o código Python
- 🔍 **Paso a Paso**: Visualiza el proceso de optimización detalladamente

### 🎯 Algoritmo
- Método de Costo Mínimo (Least Cost Method)
- Balanceo automático de problemas desbalanceados
- Comparación con método naive para mostrar el ahorro
- Validación de datos de entrada

## 📋 Requisitos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)

## 🚀 Instalación

### 1. Clona o descarga el proyecto

```bash
cd /ruta/al/proyecto
```

### 2. Instala las dependencias

```bash
pip install -r requirements.txt
```

### 3. Ejecuta la aplicación

```bash
streamlit run app.py
```

La aplicación se abrirá automáticamente en tu navegador en `http://localhost:8501`

## 📁 Estructura del Proyecto

```
final_task/
│
├── app.py                      # Aplicación principal de Streamlit
├── requirements.txt            # Dependencias del proyecto
├── README.md                   # Este archivo
│
├── utils/                      # Módulos de utilidades
│   ├── __init__.py            # Inicializador del paquete
│   ├── solver.py              # Algoritmo de transporte/asignación
│   ├── examples.py            # Problemas predefinidos y temas
│   └── visualizations.py      # Funciones de visualización con Plotly
│
├── themes/                     # Configuraciones de temas (para futuro)
└── assets/                     # Recursos visuales (para futuro)
```

## 🎮 Cómo Usar

### Modo Temas Predefinidos
1. Selecciona "🎨 Temas Predefinidos" en el menú lateral
2. Elige un tema (Pizza, Hospital, Navidad, etc.)
3. Selecciona un escenario predefinido
4. Presiona "🚀 ¡OPTIMIZAR AHORA!"
5. Explora los resultados en las diferentes pestañas

### Modo Problema Personalizado
1. Selecciona "✏️ Problema Personalizado" en el menú lateral
2. Ajusta el número de orígenes y destinos con los sliders
3. Personaliza los nombres (opcional)
4. Ingresa la oferta, demanda y matriz de costos
5. Presiona "🚀 ¡RESOLVER PROBLEMA!"

### Modo Desafío
1. Selecciona "🎲 Modo Desafío" en el menú lateral
2. Elige el nivel de dificultad (Fácil, Medio, Difícil, Extremo)
3. Presiona "🎲 GENERAR DESAFÍO"
4. Resuelve el problema generado aleatoriamente
5. ¡Desbloquea la medalla "Maestro de Desafíos"!

## 🏆 Sistema de Logros

Desbloquea medallas mientras usas la aplicación:

- 🥇 **Primer Problema**: Resuelve tu primer problema
- 💰 **Ahorrador Experto**: Logra más del 30% de ahorro
- 🎓 **Experto en Optimización**: Resuelve 5 o más problemas
- 🎮 **Maestro de Desafíos**: Completa un desafío aleatorio

## 📊 Resultados y Exportación

Después de resolver un problema, puedes:

- Ver la **matriz de asignación óptima** en formato tabla y heatmap
- Visualizar el **diagrama de flujo Sankey** de las asignaciones
- Comparar el **costo óptimo vs naive** con gráficos interactivos
- Revisar el **proceso paso a paso** del algoritmo
- **Exportar resultados** en CSV o Excel
- **Descargar código Python** del problema resuelto

## 🔧 Tecnologías Utilizadas

- **Streamlit**: Framework para aplicaciones web interactivas
- **Pandas**: Manipulación de datos tabulares
- **NumPy**: Computación numérica eficiente
- **Plotly**: Visualizaciones interactivas y modernas
- **OpenPyXL**: Exportación a Excel

## 📚 Algoritmo Implementado

### Método de Costo Mínimo

1. **Balanceo**: Si la oferta total ≠ demanda total, se agrega un nodo ficticio
2. **Asignación iterativa**:
   - Encuentra la celda con menor costo
   - Asigna la máxima cantidad posible
   - Actualiza oferta y demanda restantes
   - Marca celdas agotadas
3. **Repetir** hasta satisfacer toda la oferta y demanda

### Comparación Naive

Para mostrar el ahorro, se compara con una asignación secuencial simple (primera disponible).

## 🎨 Personalización

Puedes personalizar la aplicación modificando:

- **Temas**: Edita `utils/examples.py` para agregar nuevos temas
- **Colores**: Modifica los colores en `app.py` (sección de estilos CSS)
- **Visualizaciones**: Ajusta las funciones en `utils/visualizations.py`

## 🐛 Solución de Problemas

### Error: "ModuleNotFoundError"
```bash
pip install -r requirements.txt
```

### La aplicación no se abre en el navegador
Abre manualmente: `http://localhost:8501`

### Error con los gráficos
Asegúrate de tener la versión correcta de Plotly:
```bash
pip install --upgrade plotly
```

## 📝 Notas

- Los problemas desbalanceados se equilibran automáticamente
- Los costos deben ser no negativos
- La oferta y demanda deben ser valores positivos o cero
- Para mejores visualizaciones, usa 2-5 orígenes y destinos

## 🤝 Créditos

Desarrollado para la asignatura **Investigación de Operaciones**
Instituto Tecnológico Metropolitano (ITM) - 2025-2

Basado en el algoritmo de transporte del parcial final (parcialfinalio.py)

## 📧 Soporte

Si encuentras problemas o tienes sugerencias, por favor:
1. Revisa la sección de solución de problemas
2. Verifica que todas las dependencias estén instaladas
3. Consulta con tu profesor de Investigación de Operaciones

---

**¡Disfruta optimizando! 🚀**
