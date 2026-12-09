# OneScience-Group/ClayFoundation

## Resumen

Clay Foundation Model es una reproducción de ingeniería independiente de la especificación pública Clay v1.5, publicada por OneScience-Group. Se trata de un modelo fundacional de observación de la Tierra que codifica conjuntamente imágenes de satélite de distintos sensores (Sentinel-2, Landsat, Sentinel-1, NAIP, LINZ y MODIS), junto con metadatos de longitud de onda central de banda, resolución espacial (GSD), tiempo y coordenadas geográficas, para generar embeddings de observación terrestre.

El modelo emplea una arquitectura de autoencoder enmascarado (MAE) sobre un transformer, que reconstruye las bandas de entrada a partir de parches enmascarados. Su utilidad principal es servir como backbone de representación para tareas posteriores de teledetección: clasificación de coberturas del suelo, regresión, detección de cambios y reconstrucción multiespectral.

Es relevante porque aborda uno de los problemas clásicos de la teledetección: la heterogeneidad de sensores, con distinto número de bandas y longitudes de onda. El modelo genera patch embeddings dinámicos a partir de las longitudes de onda centrales de cada sensor, lo que permite procesar imágenes de sensores no vistos durante el entrenamiento. La versión oficial se entrenó con aproximadamente 70 millones de chips de teledetección globales. El repositorio de Hugging Face, sin embargo, es una implementación reducida de validación de ingeniería, no incluye pesos y no es compatible con el checkpoint oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con autoencoder enmascarado (MAE) y patch embeddings dinámicos por longitud de onda |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por defecto de 64×64 píxeles en la implementación reducida) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (metadatos y documentación) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (.pt/.ckpt); el repositorio no incluye pesos |

## Arquitectura y entrenamiento

La arquitectura se basa en un transformer con autoencoder enmascarado (MAE). El modelo codifica conjuntamente imágenes de satélite de múltiples sensores, junto con metadatos de longitud de onda central de banda, ground sample distance, semana, hora y latitud/longitud, y reconstruye las bandas de entrada a partir de los parches enmascarados. Una innovación destacable es la generación dinámica de patch embeddings a partir de las longitudes de onda centrales de las bandas de entrada, lo que permite procesar sensores con distinto número de bandas y validar la integración de nuevos sensores.

Según la model card, el modelo oficial se entrenó sobre datos de observación de la Tierra multi-sensor (Sentinel-2, Landsat, Sentinel-1, NAIP, LINZ y MODIS) con aproximadamente 70 millones de chips de teledetección globales. El repositorio de Hugging Face, en cambio, incluye únicamente datos sintéticos (4 muestras de entrenamiento y 2 de test, entrada de 64×64, con 10 bandas Sentinel-2, 6 bandas Landsat y 2 bandas Sentinel-1) destinados a validar el flujo de ingeniería: interfaz de bandas dinámicas, codificación de metadatos espaciotemporales, entrenamiento MAE e inferencia multi-sensor. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset oficial ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de embeddings de observación terrestre a partir de imágenes multiespectrales de múltiples sensores.
- Codificación dinámica de bandas: genera patch embeddings a partir de las longitudes de onda centrales, permitiendo procesar sensores con distinto número de bandas.
- Reconstrucción multiespectral mediante autoencoder enmascarado (MAE).
- Codificación de metadatos espaciotemporales: semana, hora, latitud y longitud.
- Servir como backbone de representación para clasificación de coberturas del suelo, regresión y detección de cambios.
- Entrenamiento distribuido multi-GPU mediante `torchrun` (data-parallel).
- Soporte de ejecución en GPU y DCU (aceleradores chinos, con DTK 25.04.2 o superior).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Clasificación de coberturas del suelo: usar los embeddings del encoder como entrada a un clasificador ligero para etiquetar tipos de superficie (vegetación, agua, urbano) en mosaicos Sentinel-2 y Landsat, aprovechando la codificación conjunta multi-sensor.
- Detección de cambios: comparar embeddings de la misma zona geográfica en dos fechas distintas para identificar alteraciones en la superficie, gracias a la codificación de metadatos temporales (semana y hora).
- Reconstrucción de imágenes con nubes o huecos: emplear el MAE para reconstruir parches enmascarados en imágenes multiespectrales con datos faltantes o contaminados.
- Integración de nuevos sensores: validar la incorporación de un sensor no visto durante el entrenamiento generando patch embeddings a partir de sus longitudes de onda centrales, sin reentrenar el backbone.
- Regresión de variables biofísicas: estimar magnitudes continuas (por ejemplo, índices de vegetación o humedad) mediante un cabezal de regresión sobre los embeddings del encoder.
- Validación de pipelines de ingeniería: usar los datos sintéticos incluidos para verificar el flujo completo de entrenamiento, inferencia, evaluación, visualización y checkpoints antes de escalar a datos reales.
- Procesamiento multi-sensor unificado: alimentar con Sentinel-2 (10 bandas), Landsat (6 bandas) y Sentinel-1 (2 bandas) un único modelo, evitando pipelines separados por sensor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del modelo oficial no se especifica; el checkpoint oficial del encoder ocupa aproximadamente 1,25 GB).
- GPU recomendadas: no disponible de forma específica; la model card recomienda GPU o DCU. El entrenamiento del modelo a tamaño oficial requiere recursos de aceleración a gran escala.
- CPU: válida únicamente para verificar conectividad con la configuración de muestra pequeña por defecto.
- DCU: requiere DTK 25.04.2 o superior (o la versión recomendada por OneScience para el clúster actual).
- Cabe en GPU de consumo: no disponible; la implementación reducida con entrada de 64×64 y 4 muestras puede ejecutarse en hardware modesto, pero no representa el modelo oficial.
- Opciones de despliegue: scripts propios del repositorio (`scripts/train.py`, `scripts/inference.py`) y `torchrun` para entrenamiento distribuido. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Clay Foundation Model (este repositorio) | no disponible | 64×64 por defecto (implementación reducida) | Apache 2.0 | Pesos no incluidos en el repo |
| Clay v1.5 oficial (made-with-clay/Clay) | no disponible | no disponible | no disponible | Checkpoint oficial publicado |
| Otros modelos fundacionales de teledetección | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos comparativos de benchmarks ni especificaciones de modelos alternativos de la misma categoría, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- El repositorio de Hugging Face es una implementación de ingeniería reducida, no el modelo oficial: no incluye pesos y sus nombres de parámetros y dimensiones son incompatibles con los pesos oficiales del encoder (aproximadamente 1,25 GB).
- Los datos incluidos son sintéticos (4 muestras de entrenamiento, 2 de test, entrada de 64×64) y no representan la distribución ni la escala de entrenamiento del modelo oficial (unos 70 millones de chips).
- Para usar los pesos oficiales es necesario emplear la implementación y el preprocesamiento del repositorio oficial de Clay.
- El modelo está orientado a observación de la Tierra; no es un modelo de lenguaje general ni soporta generación de texto, código o tool calling.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero las reconstrucciones MAE pueden producir estimaciones inexactas en zonas con datos faltantes o sensores no representados en el entrenamiento.
- Sesgos conocidos: no documentados; la cobertura geográfica y de sensores del dataset oficial condiciona el rendimiento en regiones o sensores poco representados.
- Limitaciones de idioma: los metadatos y la documentación están en inglés (en).
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse el cumplimiento de las licencias de los datos de origen de los sensores (Sentinel, Landsat, NAIP, LINZ, MODIS) para aplicaciones en producción.
- No se documentan requisitos de VRAM, latencia ni throughput para el modelo a tamaño oficial.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/ClayFoundation
- Documentación oficial de la especificación Clay v1.5: https://clay-foundation.github.io/model/release-notes/specification.html
- Checkpoint oficial Clay v1.5: https://huggingface.co/made-with-clay/Clay/resolve/main/v1.5/clay-v1.5.ckpt
- Entorno OneCode (AI4S): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
