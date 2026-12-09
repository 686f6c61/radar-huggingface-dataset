# Sk-21/GFM-Flood

## Resumen

GFM-Flood (GroundSource Curated Flood Chips) es un conjunto de datos geoespaciales publicado en Hugging Face por el usuario Sk-21, no un modelo de lenguaje. Se trata de un corpus de recortes (chips) de imágenes satelitales Sentinel-1 y Sentinel-2 organizados en pilas temporales pre / during / post sobre eventos de inundación de GroundSource en Norteamérica, seleccionados específicamente para contener una señal real de cambio de agua superficial. Su propósito es servir como material de preentrenamiento autosupervisado para construir un modelo fundacional de inundaciones.

El dataset contiene 41.521 chips de Sentinel-1 (2019-2026) y 11.596 de Sentinel-2 (2019-2023), empaquetados en shards WebDataset de aproximadamente 512 chips cada uno. Cada chip es un GeoTIFF de 256x256 píxeles a 10 m de resolución (unos 2,56 km²) en proyección UTM con datos float32, acompañado de un JSON con metadatos de fechas de adquisición, IDs de escena, EPSG, bounds y bandas.

La relevancia del recurso reside en su curado: no es una recolección indiscriminada de escenas, sino un filtrado por señal de cambio de agua (NDWI para Sentinel-2, cambio SAR en VV para Sentinel-1) validado contra el producto OPERA DSWx-S1. El repositorio ocupa 104,1 GB y se distribuye bajo licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (conjunto de datos, no modelo) |
| Parametros totales | No aplica |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No aplica (datos geoespaciales) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GeoTIFF (256x256, 10 m GSD, UTM, float32) + JSON, empaquetados en shards WebDataset (.tar) |
| Tamano del repositorio | 104,1 GB |
| Numero de chips | 41.521 (S1) + 11.596 (S2) |
| Bandas S1 | 6 (pre/during/post x VV, VH) |
| Bandas S2 | 30 (pre/during/post x 10 bandas) |
| Cobertura temporal | S1: 2019-2026; S2: 2019-2023 |
| Region | Norteamerica, eventos posteriores a 2018 |

## Arquitectura y entrenamiento

No aplica en el sentido de un modelo entrenado: GFM-Flood es un corpus de datos. La "arquitectura" relevante es la estructura del dataset. Sentinel-1 se entrega como producto RTC (terrain-corrected gamma cero, lineal) obtenido vía Microsoft Planetary Computer, con 6 bandas que cubren las polarizaciones VV y VH en los tres momentos temporales. Sentinel-2 se entrega como L2A con 30 bandas: las diez bandas espectrales (blue, green, red, rededge_b5, rededge_b6, rededge_b7, nir, nir_narrow, swir1, swir2) replicadas en pre, during y post; las bandas de 20 m se remuestrean bilinealmente a 10 m.

El curado de la señal de inundación es el elemento técnico central. Para Sentinel-2 se calcula NDWI y se marca como agua nueva todo píxel con NDWI > 0 en during y NDWI <= 0 en pre; se asignan tiers moderate (2-10 % del chip) y strong (>10 %). Para Sentinel-1 se detecta agua nueva cuando VV cae al menos 3 dB entre pre y during y during queda por debajo de -15 dB (agua oscura), con suavizado de moteado 3x3. La validación contra OPERA DSWx-S1 en 2024-25 reporta que los chips etiquetados como inundación muestran un 32 % de agua superficial confirmada por DSWx frente a un 0,4 % en chips negligibles, con correlación de Spearman de 0,43 y precisión en el top de 0,64. El campo new_water_frac se almacena por chip para permitir reumbralizar o ponderar muestras.

## Capacidades

- Proporciona pares y pilas temporales pre / during / post listas para preentrenamiento autosupervisado de modelos fundacionales geoespaciales.
- Soporta tareas de detección de cambio (change detection) sobre agua superficial, tanto en óptico (NDWI) como en radar (cambio de retrodispersión VV).
- Permite entrenamiento de segmentación de agua e inundación con etiquetas derivadas del propio curado (new_water_frac y tier).
- Compatible con carga directa mediante WebDataset (wds.WebDataset) y con extracción manual de los GeoTIFF con tar.
- Incluye metadatos por chip (fechas de adquisición, IDs de escena, EPSG, bounds UTM, bandas) que habilitan filtrado, emparejamiento temporal y análisis de procedencia.
- Cubre dos modalidades sensoras complementarias (SAR y óptico) para entrenamiento multimodal o de fusión.
- No ofrece tool calling, agentes, capacidades multilingües ni modo de razonamiento: no es un modelo generativo.

## Casos de uso

- Preentrenamiento autosupervisado de un modelo fundacional de inundaciones: usar los shards S1 y S2 como corpus para tareas de enmascaramiento y reconstrucción temporal, aprovechando la estructura pre/during/post para aprender dinámica de agua superficial.
- Detección de cambio de agua con SAR: entrenar un modelo de segmentación binaria de agua nueva usando las bandas VV/VH y el umbral de caída de 3 dB como referencia, útil en escenarios con nubosidad donde el óptico falla.
- Segmentación de inundaciones con óptico: emplear el NDWI derivado y los tiers moderate/strong para entrenar y evaluar segmentadores sobre Sentinel-2 L2A a 10 m.
- Validación y benchmarking de productos de agua: comparar predicciones propias contra OPERA DSWx-S1 usando los chips ya validados (32 % de agua confirmada en positivos), como conjunto de evaluación controlado.
- Fusión de sensores SAR-óptico: alinear pares S1 y S2 del mismo evento para investigar modelos que combinen radar y óptico en la detección de inundación.
- Análisis de series temporales de eventos: explotar las fechas de adquisición y los IDs de escena para estudiar la evolución de un evento concreto o construir tareas de forecasting a corto plazo.
- Filtrado y ponderación por señal: reumbralizar new_water_frac para generar subconjuntos de dificultad creciente o balancear el entrenamiento entre chips con señal fuerte y moderada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos en la informacion disponible. El único dato de validación del propio dataset es el contraste con OPERA DSWx-S1 en 2024-25:

| Metrica | Valor |
|---|---|
| Agua superficial confirmada por DSWx en chips etiquetados como inundacion | ~32 % |
| Agua superficial confirmada por DSWx en chips negligibles | ~0,4 % |
| Correlacion de Spearman | 0,43 |
| Precision en el top | 0,64 |

## Requisitos de hardware

- Almacenamiento: 104,1 GB para el repositorio completo; conviene reservar espacio adicional para descompresión y preprocesado.
- Memoria: la carga mediante WebDataset permite streaming por shards, de modo que la RAM necesaria depende del batch y no del tamaño total; para entrenamiento con lotes grandes se recomienda al menos 32-64 GB de RAM.
- GPU: no aplica para el dataset en sí; el entrenamiento derivado se beneficia de GPUs con memoria amplia (A100 40/80 GB, H100) para lotes de chips 256x256 con múltiples bandas; una RTX 4090 de 24 GB es viable con lotes moderados.
- Despliegue: no aplica inferencia de modelo; el acceso se realiza con la librería webdataset o con tar. Para el pipeline de datos se recomienda almacenamiento en paralelo (NVMe) por el volumen de lectura secuencial de shards.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Recurso | Tipo | Tamano | Cobertura | Licencia |
|---|---|---|---|---|
| GFM-Flood (Sk-21) | Dataset Sentinel-1/2 curado por senal de inundacion | 104,1 GB; 53.117 chips | Norteamerica, 2019-2026 | CC-BY-4.0 |
| Sen1Floods11 | Dataset de inundaciones Sentinel-1/2 con etiquetas manuales | No disponible en la informacion | Global, eventos acotados | No disponible en la informacion |
| OPERA DSWx-S1 | Producto operacional de agua superficial | No aplica | Global | No disponible en la informacion |

No se dispone de informacion suficiente para una comparativa cuantitativa con otros corpus de inundacion; los anteriores se citan solo como referencia de categoria.

## Limitaciones y advertencias

- No es un modelo entrenado: no genera texto ni realiza inferencia; cualquier uso requiere entrenar un modelo sobre los datos.
- Cobertura geografica limitada a Norteamerica y a eventos posteriores a 2018; puede no generalizar a otras regiones.
- Sentinel-2 solo cubre 2019-2023 (2024-2025 pendientes), mientras que Sentinel-1 llega hasta 2026; los rangos temporales no son simetricos entre sensores.
- La senal de inundacion se deriva de umbrales heuristicos (NDWI, caida de 3 dB en VV), no de etiquetas manuales; la precision en el top es 0,64 y la correlacion con DSWx es moderada (0,43), por lo que existen falsos positivos.
- El ruido de moteado en SAR y la presencia de nubes en optico pueden degradar la calidad de la senal en chips concretos.
- Licencia CC-BY-4.0: el uso comercial es posible pero exige atribuir los datos de Copernicus Sentinel y GroundSource.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni model card de modelo; la madurez y el soporte de la comunidad son minimos.
- No se especifican sesgos, riesgos de alucinacion ni limitaciones de idioma por no tratarse de un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/Sk-21/GFM-Flood
- Copernicus Sentinel-1: no disponible enlace directo en la informacion
- Copernicus Sentinel-2: no disponible enlace directo en la informacion
- Microsoft Planetary Computer (fuente de imagenes): no disponible enlace directo en la informacion
- Google GroundSource (geometrias de eventos): no disponible enlace directo en la informacion
- OPERA DSWx-S1 (producto de validacion): no disponible enlace directo en la informacion
