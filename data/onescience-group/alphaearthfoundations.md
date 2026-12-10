# OneScience-Group/AlphaEarthFoundations

## Resumen

AlphaEarthFoundations es un modelo de campo de embeddings espaciotemporal multi-fuente desarrollado por equipos de investigación de Google DeepMind y Google, orientado a la cartografía global de la Tierra. El modelo codifica conjuntamente observaciones dispersas y asíncronas —imágenes ópticas, radar, LiDAR, clima, elevación, cobertura del suelo y texto geográfico— en embeddings de 64 dimensiones sobre la esfera unitaria que sirven para clasificación, regresión y detección de cambios con pocas etiquetas.

El modelo se entrenó sobre más de tres mil millones de observaciones. Toma como entrada series temporales de Sentinel-2, Sentinel-1 y Landsat-8/9, y emplea datos como PALSAR-2, ERA5-Land, GEDI, GRACE, Copernicus DEM, NLCD y texto geográfico como objetivos de aprendizaje. El artículo asociado es «AlphaEarth Foundations: An embedding field model for accurate and efficient global mapping from sparse label data» (arXiv:2507.22291).

Es relevante ahora porque propone un enfoque de representación unificada para observación de la Tierra, permitiendo entrenar predictores kNN o lineales con muy pocas etiquetas puntuales. Conviene advertir que el repositorio de Hugging Face no incluye los pesos del modelo del artículo: Google y Google DeepMind no han publicado los checkpoints v2.0/v2.1, y el repositorio solo contiene un pipeline de validación de ingeniería con datos sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de campo de embeddings espaciotemporal multi-fuente (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada basada en series temporales: 65 frames Sentinel-2, 17 frames Sentinel-1, 21 frames Landsat) |
| Tipos de cuantizacion | Embeddings float32 y cuantizacion entera con signo de 8 bits (`s8²`) |
| Idiomas soportados | en (texto geografico en ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | `.pt` (PyTorch); no se distribuyen pesos entrenados ni sinteticos |
| Framework | PyTorch |
| Dimension de embedding | 64 (esfera unitaria) |
| Resolucion espacial | Extension de 1,28 km × 1,28 km con rejilla de 10 metros |
| Fuentes de entrada | Sentinel-2, Sentinel-1, Landsat-8/9 |
| Objetivos de aprendizaje | PALSAR-2, ERA5-Land, GEDI, GRACE, Copernicus DEM, NLCD, texto geografico |
| Volumen de entrenamiento | Mas de 3.000 millones de observaciones |

## Arquitectura y entrenamiento

La información disponible describe el modelo como un campo de embeddings espaciotemporal que fusiona observaciones asíncronas de múltiples sensores en un espacio latente común de 64 dimensiones restringido a la esfera unitaria. La geometría de esfera unitaria facilita comparaciones de similitud directa entre embeddings de distintas fechas y sensores, lo que habilita detección de cambios supervisada y no supervisada mediante comparación de vectores.

El entrenamiento se realizó sobre más de tres mil millones de observaciones. Las entradas son series temporales de Sentinel-2, Sentinel-1 y Landsat-8/9, mientras que las fuentes PALSAR-2, ERA5-Land, GEDI, GRACE, Copernicus DEM, NLCD y el texto geográfico se emplean como objetivos de aprendizaje, lo que configura un esquema de aprendizaje auto-supervisado multi-tarea con reconstrucción de múltiples dominios. No se dispone de detalles sobre el número exacto de tokens, la composición precisa del dataset ni el uso de RLHF o DPO, que no aplican a este tipo de modelo. La innovación destacable es la cuantización `s8²` de embeddings, que reduce el almacenamiento manteniendo la capacidad de reconstrucción de nueve categorías objetivo.

## Capacidades

- Generación de embeddings geoespaciales de 64 dimensiones sobre la esfera unitaria a partir de series temporales multi-sensor.
- Fusión de observaciones asíncronas de Sentinel-2, Sentinel-1 y Landsat-8/9 en un único espacio latente.
- Clasificación temática con etiquetas dispersas mediante kNN (k=1, k=3) y clasificadores lineales sin regularización.
- Regresión de variables biofísicas continuas, como emisividad de la superficie terrestre y evapotranspiración.
- Detección de cambios en la superficie terrestre comparando embeddings de distintos periodos de validez.
- Cuantización de embeddings a `s8²` (entero con signo de 8 bits) para almacenamiento y transporte eficientes.
- Entrenamiento distribuido con `torchrun` en múltiples GPU o DCU.
- Soporte de entorno GPU y DCU (este último con DTK 25.04.2 o superior).
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje; no es un modelo generativo de texto.

## Casos de uso

- Representación espaciotemporal multi-fuente: fusionar series temporales asíncronas de Sentinel-2, Sentinel-1 y Landsat-8/9 en un embedding único por ubicación y periodo, útil para construir catálogos de características geoespaciales a escala global.
- Cartografía temática con etiquetas dispersas: entrenar un clasificador kNN con k=1 o k=3 sobre los embeddings de 64 dimensiones usando un puñado de puntos etiquetados, lo que reduce drásticamente el coste de anotación en regiones remotas.
- Estimación de variables biofísicas: ajustar una regresión lineal sobre los embeddings para predecir variables continuas como emisividad o evapotranspiración, evaluando con R² sobre datos de validación.
- Detección de cambios en la superficie terrestre: comparar embeddings de la esfera unitaria correspondientes a distintos periodos de validez para identificar transiciones de cobertura del suelo de forma supervisada o no supervisada.
- Validación de ingeniería local: ejecutar el pipeline completo con datos sintéticos que preservan las dimensiones del artículo (1,28 km × 1,28 km, rejilla de 10 m, 65 frames Sentinel-2, 17 Sentinel-1, 21 Landsat) para verificar entrenamiento, inferencia, cuantización, evaluación y visualización antes de escalar.
- Entrenamiento distribuido a escala: lanzar entrenamiento con paralelismo de datos mediante `torchrun --nproc_per_node=8` en clústeres GPU o DCU para experimentos formales con datos multi-temporales completos.
- Análisis de compresión de representaciones: evaluar el error de cuantización `s8²` y la norma media del embedding para dimensionar el almacenamiento necesario en despliegues globales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio únicamente reporta métricas sobre datos sintéticos (MAE de reconstrucción, tasas de error de clasificación, Balanced Accuracy y R² de los predictores kNN y lineales), que no son comparables con resultados del artículo ni con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del modelo no se publica.
- GPU recomendadas: se recomienda GPU o DCU. Para entrenamiento e inferencia global se requieren recursos de aceleración a gran escala según la model card.
- CPU: válida solo para verificar conectividad con la configuración de muestra pequeña por defecto.
- DCU: requiere DTK 25.04.2 o superior, o la versión recomendada por OneScience para el clúster actual.
- Cabe en GPU de consumo: no disponible como dato confirmado; la configuración de validación con muestra pequeña y anchura interna reducida podría ejecutarse en GPU de consumo, pero no se especifica.
- Opciones de despliegue: scripts propios del repositorio (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`) sobre PyTorch; entrenamiento distribuido con `torchrun`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Salida | Licencia | Pesos disponibles |
|---|---|---|---|---|---|
| AlphaEarthFoundations | no disponible | Series temporales Sentinel-2/1 y Landsat-8/9 | Embeddings de 64 dimensiones | cc-by-4.0 | No (solo pipeline con datos sinteticos) |
| Modelos de embeddings geoespaciales tipo SatMAE / Prithvi | no disponible en esta busqueda | Imagenes multiespectrales | Embeddings de distinta dimension | no disponible | Parcialmente publicos |
| Modelos de fundacion climaticos (p. ej. ClimaX) | no disponible en esta busqueda | Rejillas climaticas | Predicciones climaticas | no disponible | Parcialmente publicos |

No se dispone de datos verificados de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- El repositorio no incluye los pesos del modelo del artículo: Google y Google DeepMind no han publicado los checkpoints v2.0/v2.1, por lo que no es posible la inferencia con el modelo real a partir de este repositorio.
- Los datos incluidos son sintéticos y solo preservan las dimensiones del artículo; los resultados obtenidos con ellos no son representativos del rendimiento real.
- La configuración por defecto reduce el número de muestras y la anchura interna del modelo, por lo que no reproduce los experimentos del artículo.
- Idioma limitado al inglés en el texto geográfico; no se declaran capacidades multilingües.
- Sesgos conocidos: no disponibles en la información proporcionada; cabe esperar sesgos derivados de la cobertura desigual de las misiones satelitales y de las fuentes de etiquetas (NLCD es de ámbito estadounidense).
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir reconstrucciones y clasificaciones erróneas en regiones con escasa cobertura de sensores o nubosidad persistente.
- Restricciones de licencia: cc-by-4.0 permite uso comercial con atribución; debe verificarse la licencia de los datos de origen de terceros (Sentinel, Landsat, PALSAR-2, GEDI, GRACE, NLCD) antes de un despliegue en producción.
- Para producción se requiere entrenamiento propio con datos multi-temporales completos, etiquetas de tarea y el calendario de entrenamiento del artículo.
- El entrenamiento e inferencia global exigen recursos de aceleración a gran escala; la CPU solo sirve para validación de conectividad.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/AlphaEarthFoundations
- Artículo: https://arxiv.org/abs/2507.22291
- Entorno OneCode (AI4S): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
