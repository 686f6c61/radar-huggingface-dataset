# OneScience-Group/PrithviEO

## Resumen

Prithvi-EO-2.0 es un modelo fundacional para observación de la Tierra multi-temporal desarrollado conjuntamente por IBM, NASA y el Jülich Supercomputing Centre. Codifica series temporales multiespectrales del producto HLS (Harmonized Landsat Sentinel-2), junto con metadatos de adquisición (año, día del año, latitud y longitud), en representaciones unificadas mediante un Transformer con autoencoder enmascarado 3D. Está diseñado para tareas de clasificación, segmentación semántica, regresión y monitorización de cambios ambientales sobre imágenes de teledetección.

El modelo se entrenó sobre 4,2 millones de muestras globales con cuatro pasos temporales cada una, procedentes del dataset HLS de NASA. Cada muestra contiene seis bandas espectrales comunes (Blue, Green, Red, Narrow NIR, SWIR1 y SWIR2) con dimensiones espaciotemporales de 4×224×224. La versión publicada en este repositorio de Hugging Face es una implementación de ingeniería reducida e independiente, orientada a validar el flujo completo de entrenamiento, inferencia y evaluación con datos sintéticos; no incluye pesos oficiales ni es compatible con ellos.

La relevancia de este modelo radica en su enfoque multi-temporal: a diferencia de los modelos de visión por satélite de una sola imagen, Prithvi-EO-2.0 aprende dinámicas temporales y contexto geográfico, lo que lo hace adecuado para seguimiento de cultivos, respuesta a desastres y análisis de ecosistemas. La licencia Apache 2.0 facilita su adopción en entornos comerciales y de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con autoencoder enmascarado 3D (Masked Autoencoder) para parches espaciotemporales |
| Parametros totales | Configuraciones oficiales de 100M, 300M y 600M (la version tiny no especifica cifra); este repositorio es una implementacion reducida sin pesos oficiales |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto de texto; entrada de 4 pasos temporales × 6 bandas × 224×224 píxeles |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (metadatos y documentacion); el modelo procesa datos de teledeteccion, no texto |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints PyTorch (`.pt`); los pesos oficiales se distribuyen via Hugging Face y TerraTorch |

## Arquitectura y entrenamiento

La arquitectura es un Transformer que procesa parches espaciotemporales mediante un 3D Patch Embedding, codificación posicional espaciotemporal y codificación de metadatos temporales y de localización (año, día del año, latitud y longitud). El entrenamiento sigue el paradigma de Masked Autoencoder: se enmascaran parches y el modelo debe reconstruirlos, lo que fuerza el aprendizaje de representaciones conjuntas de espacio, tiempo y espectro. El modelo oficial se entrenó sobre 4,2 millones de muestras globales de cuatro pasos temporales del dataset HLS de NASA, con soporte para descartar aleatoriamente metadatos durante el entrenamiento (metadata dropout), lo que mejora la robustez cuando la información auxiliar no está disponible.

Este repositorio concreto es una reimplementación de ingeniería reducida: utiliza datos sintéticos que preservan las dimensiones 4×224×224 y las seis bandas HLS, pero reduce el número de muestras, la anchura y profundidad del modelo y las épocas de entrenamiento. Su propósito es validar el flujo de trabajo (3D Patch Embedding, codificación posicional, codificación de metadatos y entrenamiento MAE), no reproducir la distribución ni la escala del entrenamiento oficial. Los pesos oficiales (tiny, 100M, 300M y 600M, incluidas las versiones TL con codificaciones temporales y de localización) están publicados por IBM y NASA y requieren TerraTorch o el repositorio oficial para su uso, ya que los nombres y dimensiones de parámetros de esta implementación no son compatibles.

## Capacidades

- Codificación de representaciones multi-temporales: procesa conjuntamente información espacial y temporal de cuatro pasos temporales.
- Reconstrucción de imágenes de teledetección: reconstruye parches multiespectrales espaciotemporales enmascarados mediante el autoencoder 3D.
- Modelado de metadatos espaciotemporales: integra año, día del año, latitud y longitud, con soporte de descarte aleatorio de metadatos durante el entrenamiento.
- Clasificación de imágenes de teledetección.
- Segmentación semántica de coberturas del suelo.
- Regresión sobre variables ambientales o biofísicas.
- Monitorización de cambios ambientales y dinámicas de ecosistemas.
- Extracción de embeddings (CLS y parches espaciotemporales) para tareas downstream.
- Entrenamiento distribuido multi-GPU mediante `torchrun` (data parallel).
- Soporte de aceleración en GPU y DCU (con DTK 25.04.2 o superior).

## Casos de uso

- Mapeo de coberturas del suelo: el modelo genera segmentaciones semánticas a partir de series temporales HLS, aprovechando la información multi-temporal para distinguir clases con firmas espectrales estacionales similares (por ejemplo, cultivos frente a vegetación natural).
- Seguimiento de cultivos y agricultura de precisión: la codificación de cuatro pasos temporales y de metadatos (día del año, latitud/longitud) permite estimar fenología y estado de los cultivos, útil para predicción de rendimiento y detección de estrés hídrico.
- Respuesta a desastres: la monitorización de cambios ambientales permite detectar inundaciones, incendios o deforestación comparando representaciones antes y después de un evento sobre series temporales HLS.
- Dinámica de ecosistemas: el modelo puede emplearse para analizar cambios en la vegetación y productividad primaria a lo largo del tiempo, integrando las bandas SWIR y NIR en tareas de regresión.
- Extracción de embeddings para modelos downstream: los embeddings CLS y de parches generados por el modelo pueden alimentar clasificadores ligeros o modelos de regresión en pipelines de investigación, reduciendo la necesidad de entrenar desde cero.
- Validación de pipelines de teledetección: esta implementación reducida permite verificar flujos de entrenamiento, inferencia, evaluación y visualización con muestras sintéticas antes de escalar a los pesos oficiales de 300M o 600M.
- Investigación en modelos fundacionales geoespaciales: sirve como base reproducible para experimentar con variantes de MAE, codificación de metadatos y estrategias de enmascaramiento en datos HLS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio no incluye métricas comparativas (MMLU, HumanEval, etc. no aplican a este dominio); únicamente describe que la evaluación mide MSE de parches enmascarados y MAE de reconstrucción espaciotemporal completa, sin reportar cifras. El paper asociado (arXiv:2412.02732) podría contener resultados, pero no se han proporcionado en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Para las configuraciones oficiales de 300M y 600M se requiere GPU o DCU; el repositorio recomienda aceleradores para el entrenamiento a escala oficial.
- GPU recomendadas: no se especifican modelos concretos; la model card indica que se recomienda GPU o DCU y que una CPU solo sirve para verificar conectividad con la configuración de muestra pequeña.
- Cabe en GPU de consumo: no disponible; la implementación reducida de este repositorio podría ejecutarse en hardware modesto con la configuración por defecto, pero no se confirma.
- Opciones de despliegue: PyTorch con el paquete `onescience` (extras `earth-gpu` o `earth-dcu`); entrenamiento distribuido con `torchrun`. Para los pesos oficiales se recomienda TerraTorch o el repositorio oficial de IBM/NASA.
- Latencia y throughput: no disponibles.
- Requisitos de entorno: Python 3.11, DTK 25.04.2 o superior para DCU, y librerías del sistema (`libstdcxx-ng=12`, `libgcc-ng=12`, `gcc_linux-64=12`, `gxx_linux-64=12`) en el entorno GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Prithvi-EO-2.0 (oficial, IBM/NASA) | 100M, 300M, 600M (y tiny) | 4 pasos temporales × 6 bandas × 224×224 | Apache 2.0 | Pesos en Hugging Face (`ibm-nasa-geospatial/Prithvi-EO-2.0-300M-TL`) |
| Este repositorio (OneScience-Group/PrithviEO) | Implementacion reducida, sin cifra | 4 pasos temporales × 6 bandas × 224×224 | Apache 2.0 | Codigo y datos sinteticos; sin pesos oficiales |
| Otros modelos fundacionales de teledeteccion | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada; la comparativa se limita a distinguir entre los pesos oficiales de IBM/NASA y esta reimplementación reducida.

## Limitaciones y advertencias

- Este repositorio no incluye pesos entrenados: los checkpoints de `weight/` están vacíos y los pesos oficiales deben obtenerse por separado de IBM/NASA.
- Los nombres y dimensiones de parámetros de esta implementación no son compatibles con los pesos oficiales; no se pueden cargar directamente.
- Los datos de entrenamiento incluidos son sintéticos y no representan la distribución ni la escala de los 4,2 millones de muestras HLS oficiales; los resultados obtenidos con ellos no son extrapolables.
- El modelo está especializado en datos HLS (Landsat/Sentinel-2 armonizados) con seis bandas concretas; su uso con otros sensores o bandas requiere adaptación.
- La documentación está únicamente en inglés y el modelo no procesa lenguaje natural; las capacidades multilingües no aplican.
- Riesgo de sesgo geográfico y temporal inherente a la cobertura del dataset HLS, que puede no representar uniformemente todas las regiones del planeta.
- Riesgo de alucinación en el sentido de reconstrucciones o predicciones plausibles pero incorrectas en zonas con cobertura de datos escasa o condiciones atmosféricas extremas.
- Aunque la licencia Apache 2.0 permite uso comercial, la implementación reducida no está validada para producción; para uso real deben emplearse los pesos oficiales y el pipeline de TerraTorch.
- No se han publicado métricas de rendimiento en la información disponible, por lo que no es posible evaluar su calidad frente a alternativas sin consultar el paper.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OneScience-Group/PrithviEO
- Paper: https://arxiv.org/abs/2412.02732
- Pesos oficiales (IBM/NASA, 300M-TL): https://huggingface.co/ibm-nasa-geospatial/Prithvi-EO-2.0-300M-TL
- Entorno OneCode (programación AI4S): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
- Indice de paquetes OneScience: http://mirrors.onescience.ai:3141/pypi/simple/
