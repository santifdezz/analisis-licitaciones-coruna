# 🏛️ Sistema de Análisis Inteligente de Licitaciones Públicas - A Coruña

Sistema avanzado de análisis y predicción para licitaciones públicas del **Ayuntamiento de A Coruña**. Incluye extracción automatizada de datos, análisis predictivo con machine learning, detección de anomalías y API REST para consultas inteligentes.

## 🚀 Características Principales

- **🔍 Scraping Automatizado**: Extracción de datos desde el portal oficial de contratación
- **📈 Análisis Comparativo**: Herramientas para análisis histórico y tendencias


## 📋 Tabla de Contenidos

1. [Instalación y Configuración](#instalación-y-configuración)
2. [API REST](#api-rest)
3. [Interfaz Visual Gradio](#interfaz-visual-gradio)
4. [Consultas Inteligentes](#consultas-inteligentes)
5. [Detección de Anomalías](#detección-de-anomalías)
6. [Uso con Docker](#uso-con-docker)
7. [Análisis de Datos](#análisis-de-datos)
8. [Ejemplos Prácticos](#ejemplos-prácticos)
9. [Contribuciones](#contribuciones)

---

## 🛠️ Instalación y Configuración

### Requisitos del Sistema
- Python 3.8 o superior
- Navegador Firefox (para scraping)
- Geckodriver
- 4GB RAM mínimo

### Instalación Rápida

```bash
# Clonar repositorio
git clone https://github.com/santifdezz/analisis-licitaciones-coruna.git
cd analisis-licitaciones-coruna

# Crear entorno conda
conda env create --file environment.yml
conda activate licitaciones-coruna

# Iniciar API
python api_server.py
```

### Dependencias Principales
```
- selenium
- pandas
- scikit-learn
- flask
- sqlite3
- matplotlib
- seaborn
```
---

## 📄 Licencia

Este proyecto está licenciado bajo la **Licencia MIT**. Consulta el archivo `LICENSE` para más detalles.

---

## 📞 Soporte

- **Issues**: [GitHub Issues](https://github.com/santifdezz/analisis-licitaciones-coruna/issues)

---

**🎯 Objetivo**: Promover la transparencia y eficiencia en la contratación pública mediante análisis de datos avanzado y tecnologías de inteligencia artificial.

**📈 Impacto**: Herramienta para ciudadanos, investigadores y administraciones públicas para el análisis objetivo de procesos de contratación.
