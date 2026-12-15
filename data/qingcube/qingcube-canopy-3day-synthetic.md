# qingcube/qingcube-canopy-3day-synthetic

## Resumen

QingCube Canopy 3-day Synthetic es un modelo de regresión tabular basado en XGBoost, desarrollado por qingcube, que predice el área proyectada de la copa de una planta tres días hacia delante a partir de su historial de observaciones numéricas. El modelo se entrenó y evaluó exclusivamente con datos sintéticos generados mediante una curva logística con ruido, sin validación en cultivos reales.

El problema que aborda es la previsión a corto plazo de crecimiento vegetal en sistemas de hidroponía y fenotipado, usando únicamente variables tabulares (área en píxeles, sensores de temperatura, humedad, TDS y ocho canales espectrales simulados). Es relevante como demostración reproducible de un pipeline completo de generación de datos sintéticos, entrenamiento, validación y análisis de estabilidad, no como un modelo listo para producción agrícola.

El modelo consta de 180 árboles de regresión con profundidad máxima 3, estima el incremento de área y lo suma al área actual con truncamiento a cero. El repositorio incluye código de inferencia, verificación y reentrenamiento que funciona con la biblioteca estándar de Python 3.12.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost (gradient boosted trees), 180 árboles de profundidad máxima 3 |
| Parametros totales | no disponible (modelo de árboles; el manifiesto incluye resúmenes SHA-256 de los pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada basada en historial de al menos 2 observaciones y hasta 7 días de características derivadas |
| Tipos de cuantizacion | no disponible (formato JSON de pesos XGBoost) |
| Idiomas soportados | zh, en (documentación y metadatos; el modelo no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON (pesos XGBoost serializados), con manifiesto `xgboost_growth.manifest.json` |

## Arquitectura y entrenamiento

El modelo es un regresor XGBoost con 180 árboles de profundidad máxima 3 que estima el incremento de área proyectada a tres días y lo suma al área más reciente, truncando valores negativos a cero. Utiliza 28 características: área actual, área previa, pendiente entre las dos últimas observaciones, pendiente entre los extremos de los últimos siete días, días transcurridos, número de observaciones, y valores actuales más medias de tres días para 11 canales de sensores (temperatura, humedad, TDS y ocho canales espectrales simulados `as_f1` a `as_f8`). Los valores ausentes siguen la rama por defecto de los árboles y se omiten en las medias.

Los datos sintéticos constan de 4 lotes de 6 plantas cada uno, con 35 observaciones diarias por planta (840 filas totales). Cada planta genera 31 ventanas de predicción superpuestas (días 2 a 32), resultando en 744 ventanas; 558 de los lotes 1 a 3 se usan para entrenamiento y 186 del lote 4 se reservan íntegramente para validación. Las áreas se generan con una curva logística con ruido; la temperatura sigue un patrón temporal y el resto de sensores son aleatorios. La fórmula generadora del área no utiliza los sensores, por lo que los resultados solo validan el flujo de software.

## Capacidades

- Predicción de área proyectada de copa a tres días mediante regresión tabular.
- Procesamiento de series temporales irregulares con al menos dos observaciones por planta.
- Manejo de valores ausentes en columnas opcionales de sensores.
- Agrupación por lote y planta para emitir una predicción JSON por serie basada en la última observación.
- Generación de datos sintéticos reproducibles (semilla 42) mediante el comando `generate`.
- Verificación de integridad de pesos y datos mediante SHA-256.
- Reentrenamiento completo con dependencias opcionales y runtime OpenMP.
- No soporta tool calling, agentes, visión, audio ni procesamiento de texto o imágenes.

## Casos de uso

- Validación de pipelines de fenotipado tabular: el modelo sirve como referencia reproducible para comprobar que la ingesta de datos, la extracción de características y la inferencia funcionan de extremo a extremo antes de sustituir el modelo por uno entrenado con datos reales.
- Prototipado de sistemas de previsión en hidroponía: permite integrar una predicción a tres días en un panel de monitorización usando el historial de área y sensores, con la advertencia de que no hay validación de campo.
- Docencia y experimentación con XGBoost: el repositorio incluye generación de datos, entrenamiento, validación y análisis de sensibilidad (prueba de desplazamiento de fase de temperatura), útil para enseñar buenas prácticas de evaluación.
- Análisis de estabilidad ante cambios de distribución: los scripts de experimentos permiten reproducir el estudio de desplazamiento de la señal de temperatura y comparar métodos de entrenamiento robustos.
- Benchmark de referencia para modelos de regresión tabular: las métricas de persistencia (980,03 px), extrapolación lineal (162,92 px) y XGBoost con 6 características (68,48 px) sirven como líneas base en tareas similares.
- Integración en pipelines CI/CD de modelos tabulares: los comandos `verify` y `retrain` permiten comprobar digests y detectar derivas numéricas entre entornos antes de desplegar.

## Benchmarks y rendimiento

Resultados del experimento original (semilla de datos 42, lote 4 de validación, 186 ventanas):

| Modelo | MAE (píxeles) |
|---|---:|
| Persistencia (área actual) | 980,03 |
| Extrapolación lineal con pendiente de dos puntos | 162,92 |
| XGBoost con 6 características históricas | 68,48 |
| XGBoost del repositorio con 28 características | 75,43 |

Prueba de desplazamiento de fase de la temperatura (media de MAE en píxeles sobre 100 conjuntos sintéticos nuevos, semillas 2000-2099):

| Método de entrenamiento | Sin desplazamiento | Retraso 7 días | Adelanto 7 días |
|---|---:|---:|---:|
| Método original | 72,19 | 150,04 | 152,62 |
| Fase de temperatura aleatoria en entrenamiento | 71,94 | 72,06 | 72,15 |

## Requisitos de hardware

- Inferencia: CPU únicamente; el código de predicción, verificación y generación funciona con la biblioteca estándar de Python 3.12, sin GPU.
- VRAM estimada: 0 GB (modelo de árboles XGBoost en formato JSON).
- GPU recomendadas: no aplica; no requiere aceleración gráfica.
- Cabe en cualquier equipo consumer, incluidos portátiles sin GPU dedicada.
- Despliegue: ejecución local mediante `python forecast.py predict`, `verify` y `generate`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Reentrenamiento: requiere dependencias de `requirements-train.txt` y un runtime OpenMP compatible (en macOS, `libomp`).
- Latencia y throughput: no disponibles en la documentación; el conjunto de validación tiene 186 ventanas y el modelo tiene 180 árboles de profundidad 3.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | MAE (px) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QingCube Canopy 3-day Synthetic | XGBoost tabular | 180 árboles, profundidad 3 | Historial de serie temporal | 75,43 (original) / 71,94 (con fase aleatoria) | Apache 2.0 | Hugging Face |
| Extrapolación lineal de dos puntos | Baseline estadístico | no aplica | Dos últimas observaciones | 162,92 | no aplica | Implementado en el repositorio |
| Persistencia | Baseline trivial | no aplica | Última observación | 980,03 | no aplica | Implementado en el repositorio |
| XGBoost con 6 características históricas | XGBoost tabular | no disponible | Historial de área | 68,48 | no aplica | Implementado en el repositorio |

No se dispone de comparativas con modelos externos de previsión de crecimiento vegetal en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y validado exclusivamente con datos sintéticos; no hay validación en cultivos reales.
- La fórmula generadora del área no utiliza los sensores, por lo que los resultados no demuestran que las variables de sensor aporten ganancia predictiva.
- El modelo original puede usar la temperatura como indicador de la edad de la planta: al desplazar la curva de temperatura 7 días, el MAE sube de 75,43 a 164,07 o 181,88 píxeles según el sentido del desplazamiento.
- El XGBoost con solo 6 características históricas obtiene menor error (68,48 px) que el modelo completo en las condiciones originales.
- Las ventanas de validación no son independientes entre sí: son mediciones repetidas de seis plantas simuladas.
- No debe usarse para estimar rendimiento, peso fresco, fecha de cosecha ni para decidir parámetros de control de equipos.
- No procesa imágenes originales; requiere que el área en píxeles se haya segmentado previamente.
- Los valores ausentes siguen la rama por defecto de los árboles y se omiten en las medias, lo que puede introducir sesgo si la ausencia no es aleatoria.
- El reentrenamiento puede producir diferencias numéricas entre entornos por punto flotante y requiere OpenMP.
- La licencia Apache 2.0 cubre pesos, código de inferencia y scripts de experimentos; las dependencias de terceros mantienen sus propias licencias.

## Enlaces

- Hugging Face: https://huggingface.co/qingcube/qingcube-canopy-3day-synthetic
- DOI: https://doi.org/10.57967/hf/12449
- Tabla de experimentos originales: `experiments/anchor_mae.csv` (referenciada en la model card)
- Resultados de confirmación: `experiments/confirm_summary.csv` (referenciado en la model card)
- README de experimentos: `experiments/README.md` (referenciado en la model card)
- Manifiesto de características: `xgboost_growth.manifest.json` (referenciado en la model card)
- Predicciones de validación: `validation_predictions.csv` (referenciado en la model card)
