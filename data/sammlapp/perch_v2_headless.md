# sammlapp/Perch_v2_headless

## Resumen

Perch v2 headless es una variante sin cabeza de clasificación del modelo Perch V2 (google/bird-vocalization-classifier), desarrollado originalmente por Bart van Merriënboer, Tom Denton y equipo en Google. El modelo está orientado a bioacústica: convierte segmentos de audio de vocalizaciones animales (especialmente aves) en representaciones vectoriales (embeddings) de alta dimensión. Esta versión, publicada por el usuario sammlapp, elimina la cabeza de clasificación para reducir el tamaño y el coste computacional, y se distribuye en formato ONNX.

La relevancia de esta variante radica en su ligereza (el repositorio ocupa aproximadamente 0,1 GB) y en que expone únicamente el extractor de características, lo que permite reutilizar los embeddings para tareas personalizadas: búsqueda por similitud, clustering de cantos, detección de especies no cubiertas por el clasificador original o entrenamiento de cabezas propias. Al estar en ONNX, es portable a múltiples runtimes (ONNX Runtime, TensorRT, etc.) y despliegue en entornos con recursos limitados.

El modelo se apoya en la publicación "Perch 2.0: The bittern lesson for bioacoustics" (arXiv:2508.04665, 2025) y mantiene la licencia MIT del proyecto original. No se dispone de información detallada sobre arquitectura interna, número de parámetros ni longitud de contexto en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de audio para bioacústica; variante de Perch V2 sin cabeza de clasificación) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribuido en ONNX; cuantizaciones adicionales no documentadas) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible indica que este modelo es una variante de Perch V2 (google/bird-vocalization-classifier), un modelo de audio desarrollado por Google para clasificación de vocalizaciones de aves. La versión original se describe en el artículo "Perch 2.0: The bittern lesson for bioacoustics" (van Merriënboer, Denton et al., arXiv:2508.04665, 2025). No se detallan en la información proporcionada la arquitectura concreta (tipo de red, número de capas, mecanismo de atención), el volumen de datos de entrenamiento ni si se emplearon técnicas de ajuste como RLHF o DPO, que en cualquier caso no son habituales en modelos de audio de este tipo.

La modificación respecto al modelo original consiste en la eliminación de la cabeza de clasificación (atribuida a Matt Weldy) y la conversión a ONNX (atribuida a Justin Chuby, con referencia a https://huggingface.co/justinchuby/Perch-onnx). El resultado es un extractor de embeddings más pequeño y ligero, pensado para tareas que solo requieren representaciones vectoriales del audio y no predicciones de clase directas. No se documentan innovaciones técnicas adicionales en la información disponible.

## Capacidades

- Extracción de embeddings de audio: genera representaciones vectoriales a partir de segmentos de audio de vocalizaciones animales.
- Tareas de similitud y recuperación: los embeddings permiten búsqueda por similitud, clustering y detección de patrones acústicos.
- Reutilización para clasificación personalizada: al no incluir cabeza de clasificación, permite entrenar cabezas propias sobre los embeddings.
- Portabilidad mediante ONNX: ejecutable en ONNX Runtime y otros runtimes compatibles.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo de texto, por tratarse de un modelo de audio.
- No se documenta soporte de modo de razonamiento ni etiquetas think.

## Casos de uso

- Monitorización de biodiversidad acústica: desplegar el modelo en grabadoras de campo para convertir audio en embeddings y detectar cambios en la comunidad de aves a lo largo del tiempo mediante clustering o comparación con embeddings de referencia.
- Búsqueda de especies raras en archivos históricos: indexar grandes volúmenes de grabaciones con embeddings y recuperar por similitud los segmentos más parecidos a una vocalización de referencia, útil cuando la especie objetivo no está en el clasificador original.
- Clasificación de especies con datos propios: entrenar una cabeza ligera (regresión logística, MLP) sobre los embeddings para especies locales o para un nuevo taxón, aprovechando que la versión headless reduce el coste de extracción.
- Detección de eventos acústicos en tiempo casi real: al ser un modelo ONNX ligero (repo de ~0,1 GB), puede integrarse en dispositivos edge o Raspberry Pi para disparar alertas cuando el embedding se aleja de la distribución de fondo.
- Análisis de calidad y segmentación de grabaciones: usar la distancia entre embeddings de segmentos consecutivos para localizar transiciones entre cantos, silencios o ruido, y preprocesar datasets de bioacústica.
- Investigación comparativa de representaciones: evaluar la calidad de embeddings de Perch V2 frente a otros extractores en tareas de few-shot o transferencia, sin el sesgo que introduce una cabeza de clasificación preentrenada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa aproximadamente 0,1 GB, lo que sugiere un modelo pequeño y apto para CPU y GPUs de gama baja.
- GPU recomendadas: no disponible; por el tamaño del repositorio, es plausible su ejecución en GPUs consumer (RTX 3060, RTX 4090) e incluso en CPU, aunque no se documenta oficialmente.
- Cabe en GPU consumer: sí, según el tamaño del repositorio (0,1 GB), aunque no hay confirmación explícita en la información proporcionada.
- Opciones de despliegue: ONNX Runtime (formato nativo), y potencialmente otros runtimes compatibles con ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de audio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Perch v2 headless (este modelo) | Audio, extractor de embeddings | no disponible | no disponible | MIT | ONNX | Sin cabeza de clasificación; ~0,1 GB |
| Perch V2 (google/bird-vocalization-classifier) | Audio, clasificador | no disponible | no disponible | no disponible en la información | TensorFlow2 | Incluye cabeza de clasificación; mayor tamaño |
| justinchuby/Perch-onnx | Audio, conversión ONNX | no disponible | no disponible | no disponible en la información | ONNX | Conversión ONNX del modelo original, presumiblemente con cabeza |

No se dispone de información suficiente para comparar con otros modelos de bioacústica (por ejemplo, BirdNET) más allá de la referencia al proyecto original de Google.

## Limitaciones y advertencias

- Al carecer de cabeza de clasificación, el modelo no produce etiquetas de especie directamente; requiere una etapa posterior (clasificador, índice de similitud, etc.).
- No se documentan sesgos conocidos, pero al estar entrenado principalmente con vocalizaciones de aves, su rendimiento fuera de ese dominio (mamíferos, insectos, sonidos antropogénicos) es incierto.
- Riesgo de alucinación no aplicable en el sentido habitual (no genera texto), pero los embeddings pueden no separar bien especies acústicamente similares o grabaciones con ruido.
- No se documentan limitaciones de contexto o de idioma (modelo de audio).
- Licencia MIT: permite uso comercial con atribución, aunque conviene revisar las condiciones del modelo original de Google del que deriva.
- Caveat para producción: no hay benchmarks publicados ni documentación de latencia; conviene validar el modelo en el dominio concreto antes de desplegarlo. El repositorio tiene 0 descargas y 0 likes, lo que indica que es una publicación reciente o poco contrastada.

## Enlaces

- Hugging Face: https://huggingface.co/sammlapp/Perch_v2_headless
- Modelo original (Kaggle): https://www.kaggle.com/models/google/bird-vocalization-classifier/tensorFlow2/perch_v2/
- Conversión ONNX de referencia: https://huggingface.co/justinchuby/Perch-onnx
- Artículo: van Merriënboer, Bart, et al. "Perch 2.0: The bittern lesson for bioacoustics." arXiv:2508.04665 (2025) — https://arxiv.org/abs/2508.04665
