#!/bin/bash

# Script de inicio rápido para OptiTransport

echo "🚚 OptiTransport - Iniciando aplicación..."
echo ""

# Verificar si Python está instalado
if ! command -v python3 &> /dev/null
then
    echo "❌ Python 3 no está instalado. Por favor, instálalo primero."
    exit 1
fi

# Verificar si pip está instalado
if ! command -v pip &> /dev/null && ! command -v pip3 &> /dev/null
then
    echo "❌ pip no está instalado. Por favor, instálalo primero."
    exit 1
fi

# Instalar dependencias si no están instaladas
echo "📦 Verificando dependencias..."
pip3 install -q -r requirements.txt

# Limpiar terminal
clear

# Ejecutar aplicación
echo "✅ Dependencias instaladas"
echo "🚀 Iniciando OptiTransport..."
echo ""
echo "La aplicación se abrirá en tu navegador en http://localhost:8501"
echo ""
echo "Para detener la aplicación, presiona Ctrl+C"
echo ""

streamlit run app.py
