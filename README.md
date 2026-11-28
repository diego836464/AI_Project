# AI_Project – Sistema de recomendación con GitHub Copilot

Actividad formativa: tendencias emergentes en IA usando GitHub Copilot como herramienta práctica.
Autor: Diego Mendoza – Ingeniería Eléctrica

## Objetivo
Crear un repositorio, generar con GitHub Copilot un sistema de recomendación básico en Python y versionarlo con Git.

## Proceso seguido
1. **Cuenta GitHub y plan gratuito:** ingreso a https://github.com/, sección *Pricing* y selección del plan *Free*; validación del correo. _(captura: capturas/01_cuenta.png)_
2. **Activación de Copilot:** acceso a GitHub Copilot con la cuenta (plan gratuito/estudiante). _(captura: capturas/02_copilot.png)_
3. **Repositorio:** botón *New*, nombre `AI_Project`, README y .gitignore (Python) agregados, clic en *Create repository*. _(captura: capturas/03_repositorio.png)_
4. **Clonado local en VS Code:**
   ```bash
   git clone https://github.com/diego836464/AI_Project.git
   cd AI_Project
   ```
   _(captura: capturas/04_clone.png)_
5. **Archivo `recommendation_system.py`:** creado desde el explorador de VS Code. _(captura: capturas/05_archivo.png)_
6. **Código inicial con Copilot:** se escribió un comentario descriptivo y Copilot sugirió el flujo completo (carga de datos, división train/test, KNN, evaluación y función `recommend`). _(captura: capturas/06_copilot_codigo.png)_
7. **Ejecución:** `python recommendation_system.py` → `Accuracy: 100.00%` y `Recommended Product: 0`. _(captura: capturas/07_ejecucion.png)_
8. **Commit y push:**
   ```bash
   git add .
   git commit -m "Add recommendation system example"
   git push -u origin main
   ```
   _(captura: capturas/08_push.png)_

## Cómo funciona el código
- Se usan tres características numéricas por producto y una etiqueta de categoría.
- Los datos se dividen 80 % entrenamiento / 20 % prueba.
- El modelo `KNeighborsClassifier` (k = 5) recomienda la categoría de los 5 vecinos más cercanos.
- Si no existe `products.csv`, el script genera un dataset sintético reproducible.

## Ejecución
```bash
pip install numpy pandas scikit-learn
python recommendation_system.py
```

## Conclusión
Copilot acelera la escritura de código base y reduce errores de sintaxis, pero el resultado debe revisarse: por ejemplo, el dataset de ejemplo no existía y hubo que generarlo, y la evaluación con datos sintéticos no equivale a un caso real.
