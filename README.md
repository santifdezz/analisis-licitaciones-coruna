# 🏛️ Sistema de Análisis Inteligente de Licitaciones Públicas - A Coruña

Sistema avanzado de análisis y predicción para licitaciones públicas del **Ayuntamiento de A Coruña**. Incluye extracción automatizada de datos, análisis predictivo con machine learning, detección de anomalías y API REST para consultas inteligentes.

## 🚀 Características Principales

- **🔍 Scraping Automatizado**: Extracción de datos desde el portal oficial de contratación
- **📈 Análisis Comparativo**: Herramientas para análisis histórico y tendencias


## 📋 Tabla de Contenidos


1. [Instalación y Configuración](#instalación-y-configuración)
2. [Análisis de Datos con Notebooks](#análisis-de-datos-con-notebooks)
3. [Ejemplos Prácticos](#ejemplos-prácticos)
4. [Contribuciones](#contribuciones)

---

git clone https://github.com/santifdezz/analisis-licitaciones-coruna.git
cd analisis-licitaciones-coruna

## 🛠️ Instalación y Configuración

### Requisitos del Sistema
- Python 3.8 o superior
- Navegador Firefox (solo si se desea ejecutar el scraping)
- Geckodriver (solo para scraping)
- 4GB RAM mínimo

### Instalación Rápida

```bash
# Clonar repositorio
git clone https://github.com/santifdezz/analisis-licitaciones-coruna.git
cd analisis-licitaciones-coruna

# Crear entorno conda
conda env create --file environment.yml
conda activate tenders-analysis
```


### Dependencias Principales
```
selenium
pandas
scikit-learn
sqlite3
matplotlib
seaborn
```
---


## 📊 Análisis de Datos con Notebooks

El análisis principal se realiza mediante los notebooks de Jupyter ubicados en la carpeta `notebooks/`. Estos notebooks permiten:

- Limpieza y preprocesamiento de los datos de licitaciones
- Análisis exploratorio y visualización
- Modelado predictivo y detección de anomalías

### ¿Cómo ejecutar los notebooks?

1. Activa el entorno conda:
	```bash
	conda activate licitaciones-coruna
	```
2. Abre los notebooks con JupyterLab, VS Code o tu editor favorito:
	```bash
	# Usando JupyterLab
	jupyter lab notebooks/
	```
	O simplemente abre los archivos `.ipynb` desde VS Code.
3. Ejecuta las celdas siguiendo el orden del notebook para realizar el análisis completo.


## 📄 Licencia

Este proyecto está licenciado bajo la **Licencia MIT**. Consulta el archivo `LICENSE` para más detalles.

---

## 📞 Soporte

- **Issues**: [GitHub Issues](https://github.com/santifdezz/analisis-licitaciones-coruna/issues)

---

**🎯 Objetivo**: Promover la transparencia y eficiencia en la contratación pública mediante análisis de datos avanzado y tecnologías de inteligencia artificial.

**📈 Impacto**: Herramienta para ciudadanos, investigadores y administraciones públicas para el análisis objetivo de procesos de contratación.
