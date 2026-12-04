# v1nayh3g/active-gravity-surrogate

## Resumen

Active Gravity Surrogate es un modelo surrogate de física computacional desarrollado por el usuario v1nayh3g. No es un modelo de lenguaje: es un ensemble de cinco perceptrones multicapa (MLP) con activación SiLU entrenados mediante aprendizaje activo para predecir la evolución de perfiles radiales de cúmulos estelares en órbita alrededor de la Vía Láctea. Dado un conjunto de tres parámetros de entrada (Q0, r0_pc y R_gal_kpc), el modelo devuelve 16 bins de perfil evolucionado: masa encerrada y dispersión de velocidades unidimensional, junto con desviaciones estándar separadas para incertidumbre epistémica y aleatórica.

El modelo resuelve un problema clásico de la astrofísica computacional: la simulación de sistemas de N cuerpos es computacionalmente prohibitiva cuando se necesita explorar grandes espacios de parámetros. Este surrogate sustituye esas simulaciones con una inferencia de aproximadamente 0,13 ms en CPU, lo que permite barridos paramétricos masivos, visualización interactiva a 60 fps en navegador y análisis de incertidumbre en tiempo real.

Es relevante por su enfoque de eficiencia muestral: con solo 25 ejecuciones de simulación etiquetadas mediante aprendizaje activo, supera en precisión a un ensemble de muestreo aleatorio por hipercubo latino entrenado con 100 ejecuciones. El repositorio tiene un tamaño de 0,0 GB y los pesos se distribuyen en formato JSON, lo que permite la carga con NumPy puro sin necesidad de frameworks de deep learning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 5 MLP con activacion SiLU (2 capas ocultas por miembro) |
| Parametros totales | No disponible (pesos serializados en JSON; tamano de repo 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de regresion, entrada fija de 3 variables) |
| Tipos de cuantizacion | No disponible (pesos en JSON de precision completa) |
| Idiomas soportados | No aplica (modelo numerico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | JSON (browser_surrogate.json); framework PyTorch para entrenamiento |
| Entrada | Vector de 3 dimensiones: Q0, r0_pc, R_gal_kpc |
| Salida | 16 valores: 8 bins de log10(M+1) y 8 bins de sigma_v (km/s) |
| Incertidumbre | Desviacion estandar epistemica y aleatorica separadas por bin |
| Latencia de inferencia | ~0,13 ms en CPU |
| Libreria | PyTorch (entrenamiento); NumPy puro (inferencia) |

## Arquitectura y entrenamiento

El modelo es un ensemble de cinco redes neuronales de tipo MLP, cada una con dos capas ocultas y activación SiLU. Cada miembro produce una predicción de media y parámetros de incertidumbre, lo que configura un esquema heteroscedástico: la red aprende simultáneamente la predicción central y la varianza asociada a cada bin de salida. La separación entre incertidumbre epistémica (dispersión entre miembros del ensemble) y aleatorórica (predicha por cada miembro) permite distinguir entre falta de datos y ruido intrínseco del proceso físico.

El entrenamiento se realizó mediante aprendizaje activo sobre un dataset de 100 cúmulos estelares en órbita galáctica, cada uno con 1.000 estrellas y una evolución de 80 Myr. La estrategia de aprendizaje activo selecciona iterativamente las simulaciones más informativas, lo que explica la eficiencia muestral observada: el ensemble entrenado con 50 ejecuciones alcanza un RMSE estandarizado de 0,311 y un R² medio de 0,903, superando al ensemble de muestreo aleatorio entrenado con 100 ejecuciones (RMSE 0,395, R² 0,844). No se dispone de información sobre el número exacto de tokens de entrenamiento (no aplica) ni sobre el volumen total de datos de simulación más allá de los 100 cúmulos mencionados.

## Capacidades

- Predicción de perfiles radiales evolucionados de cúmulos estelares: 8 bins de masa encerrada (log10(M+1)) y 8 bins de dispersión de velocidades (km/s).
- Cuantificación de incertidumbre desdoblada en epistémica y aleatorórica por cada bin de salida.
- Inferencia ultrarápida en CPU (~0,13 ms por predicción), adecuada para bucles de optimización y barridos paramétricos.
- Carga sin dependencias de frameworks: los pesos se leen desde JSON y se evalúan con NumPy puro.
- Exploración interactiva en navegador a 60 fps mediante el Space asociado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo de regresión numérica especializado.
- No dispone de modo thinking ni capacidades de visión o audio.

## Casos de uso

- Barridos paramétricos de gran escala: sustituir simulaciones de N cuerpos por inferencias de 0,13 ms permite explorar millones de combinaciones de (Q0, r0_pc, R_gal_kpc) en minutos, algo inviable con el simulador original.
- Ajuste de parámetros observacionales: dado un perfil radial medido de un cúmulo real, el surrogate permite invertir el modelo para estimar Q0 y r0_pc mediante optimización iterativa, usando la incertidumbre predicha como función de coste.
- Visualización científica interactiva: el Space a 60 fps permite a investigadores e ilustradores explorar familias de perfiles en tiempo real sin infraestructura GPU.
- Enseñanza y divulgación: la carga en NumPy puro y el reducido tamaño del JSON facilitan su uso en cuadernos docentes sin instalación de PyTorch ni GPU.
- Generación de datasets sintéticos aumentados: el surrogate puede poblar regiones del espacio de parámetros poco muestreadas para entrenar modelos posteriores o priorizar nuevas simulaciones.
- Análisis de sensibilidad y propagación de incertidumbre: la separación entre incertidumbre epistémica y aleatorórica permite identificar qué regiones del espacio de parámetros requieren más simulaciones.
- Integración en pipelines de inferencia bayesiana: la latencia de 0,13 ms hace viable usarlo como verosimilitud aproximada dentro de cadenas de Markov o muestreo variacional.

## Benchmarks y rendimiento

Resultados en test ciego sobre 48 cúmulos no vistos, según la model card:

| Metodo | Ejecuciones GPU | RMSE estandarizado | R² medio |
|---|---|---|---|
| Regresion lineal OLS | 100 | 0,535 | 0,714 |
| GNN de particulas E(3)-invariante | 100 | 0,573 | 0,672 |
| Ensemble LHS aleatorio | 100 | 0,395 | 0,844 |
| Ensemble con aprendizaje activo | 25 | 0,381 | 0,855 |
| Ensemble con aprendizaje activo | 50 | 0,311 | 0,903 |
| Ensemble con aprendizaje activo | 100 | 0,320 | 0,898 |

El mejor resultado se obtiene con 50 ejecuciones (RMSE 0,311, R² 0,903); con 100 ejecuciones el rendimiento no mejora, lo que sugiere saturación del aprendizaje activo en ese régimen.

## Requisitos de hardware

- Inferencia en CPU: ~0,13 ms por predicción; no requiere GPU.
- VRAM estimada: no aplica para inferencia en NumPy; el JSON de pesos ocupa una fracción despreciable de memoria (repo de 0,0 GB).
- GPU recomendadas: no necesarias. Cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU (navegador, Raspberry Pi, cuadernos ligeros).
- Opciones de despliegue: NumPy puro (recomendado por el autor), PyTorch para reentrenamiento, Hugging Face Space para demo interactiva.
- Throughput: aproximadamente 7.700 predicciones por segundo en CPU según la latencia declarada.
- No se dispone de datos de latencia en GPU ni de throughput en hardware específico.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | RMSE estandarizado | R² medio | Licencia |
|---|---|---|---|---|---|
| Active Gravity Surrogate (50 runs) | Ensemble MLP + aprendizaje activo | 50 simulaciones | 0,311 | 0,903 | MIT |
| Ensemble LHS aleatorio | Ensemble MLP + muestreo aleatorio | 100 simulaciones | 0,395 | 0,844 | No disponible |
| GNN de particulas E(3)-invariante | Red de grafos sobre particulas | 100 simulaciones | 0,573 | 0,672 | No disponible |
| Regresion lineal OLS | Regresion lineal | 100 simulaciones | 0,535 | 0,714 | No disponible |

La comparativa se limita a las líneas base reportadas en la model card; no se dispone de información sobre otros surrogates públicos de astrofísica con los que contrastar parámetros, contexto o disponibilidad.

## Limitaciones y advertencias

- Ámbito restringido: el modelo solo es válido para cúmulos estelares en órbita alrededor de la Vía Láctea con las condiciones del dataset de entrenamiento (1.000 estrellas, 80 Myr, rango de Q0, r0_pc y R_gal_kpc cubierto). Fuera de ese dominio las predicciones no son fiables.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no tiene capacidades de razonamiento general.
- Riesgo de extrapolación: al ser un surrogate entrenado con 100 simulaciones, las regiones del espacio de parámetros poco muestreadas pueden producir predicciones con alta incertidumbre epistémica; el usuario debe consultar las desviaciones estándar reportadas.
- Sin benchmarks externos independientes: los resultados proceden de la model card del autor; no se ha verificado su reproducibilidad de forma independiente.
- Licencia MIT: permite uso comercial y modificación, pero no ofrece garantías; el autor no asume responsabilidad por el uso en producción científica sin validación.
- Sin información sobre sesgos: no se reportan análisis de sesgo sistemático en la predicción de perfiles ni en la calibración de la incertidumbre.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación por terceros.
- Fecha de creación futura (2026-11-30) en los metadatos de Hugging Face: conviene verificar la integridad y procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/v1nayh3g/active-gravity-surrogate
- Repositorio de código en GitHub: https://github.com/v1nayh3g/active-gravity-surrogate
- Demo interactiva (Space): https://huggingface.co/spaces/v1nayh3g/active-gravity-surrogate
- Dataset de entrenamiento: https://huggingface.co/datasets/v1nayh3g/milkyway-cluster-active-learning
