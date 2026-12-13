# saturngod/surya-ocr-2.5-shan

## Resumen

Surya OCR 2.5 — Shan es un ajuste fino del modelo base `datalab-to/surya-ocr-2.5` de Datalab, especializado en el reconocimiento optico de caracteres (OCR) del idioma shan (tai long, ISO 639-3 `shn`), escrito en la variante shan del alfabeto birmano. El autor del ajuste es saturngod, que lo publica en Hugging Face bajo el identificador `saturngod/surya-ocr-2.5-shan`. El problema que resuelve es concreto y medible: el modelo base apenas lee texto shan, con una tasa de error de caracteres (CER) del 59,11%, mientras que tras el ajuste esta cae al 0,55% sobre el conjunto de validacion.

Arquitectonicamente es un modelo de vision-lenguaje de estilo Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con aproximadamente 689 millones de parametros en pesos bfloat16, un codificador visual de 12 capas con parches de 16 pixeles y un modelo de lenguaje de 24 capas con atencion hibrida (lineal y completa) y tamano oculto de 1024. La tarea es image-text-to-text: recibe una imagen de texto y devuelve la transcripcion.

Su relevancia es doble. Por un lado, demuestra que un ajuste fino relativamente asequible (una sola GPU Tesla T4 en Kaggle, dos etapas de curriculo, 686 pasos en total) puede llevar un modelo base de OCR casi inutil en un idioma a un rendimiento practicamente perfecto sobre datos sinteticos. Por otro, cubre un idioma de bajos recursos para el que existen pocos modelos de OCR especificos, lo que lo hace util para digitalizacion de documentos en shan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer de estilo Qwen3.5 (`Qwen3_5ForConditionalGeneration`), atencion hibrida lineal y completa en el LM |
| Parametros totales | 689.356.864 (~0,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (longitud maxima de destino en entrenamiento: 1024 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | shan (`shn`); no evaluado en birmano ni otras lenguas del alfabeto birmano |
| Licencia | surya-ocr-license (derivada de la licencia del modelo base; consultar restricciones de uso comercial en la model card del base) |
| Formato de pesos | safetensors (`model.safetensors`, 1,4 GB) |

## Arquitectura y entrenamiento

El modelo combina un codificador visual de 12 capas con parches de 16x16 y un modelo de lenguaje de 24 capas con tamano oculto 1024, que alterna atencion lineal y atencion completa (hibrida). El procesador es `Qwen3VLProcessor` y la libreria de referencia es `transformers` (entrenado con la version 5.17.0). La generacion recomendada es greedy (`do_sample=False`) con un maximo de 1024 tokens nuevos.

El ajuste fino fue completo (no LoRA) y se organizo en dos etapas de curriculo sobre una sola GPU Tesla T4 en Kaggle. La etapa 0 entreno sobre el dataset `shan-ocr-v1` durante 347 pasos, alcanzando un CER de validacion del 3,54%. La etapa 1 continuo hasta el paso 686 con el nuevo dataset `shan-ocr-v2` mas un 30% de repeticion (replay) de `shan-ocr-v1`, bajando el CER al 0,55%. Se uso el optimizador AdamW de 8 bits con weight decay 0,01 y recorte de norma de gradiente en 1,0; tasa de aprendizaje de 1e-4 para el modelo de lenguaje y 3e-5 para el codificador visual (solo se entrenaron las ultimas 12 capas de vision), escalada por 0,5 en la etapa 1; calentamiento de 300 pasos y decaimiento coseno hasta el 10% del pico; tamano de lote efectivo de 32 (8 x 4 de acumulacion), checkpointing de gradientes y semilla 1234.

## Capacidades

- Reconocimiento optico de caracteres (OCR) de texto shan en la variante shan del alfabeto birmano, tanto en lineas sueltas como en bloques de multiples lineas.
- Transcripcion de imagenes de texto renderizado con las fuentes Padauk, Pyidaungsu 2.5.3 y Noto Sans Myanmar.
- Procesamiento de imagenes limpias y aumentadas (rotaciones, ruido y otras transformaciones del conjunto de validacion).
- Interfaz conversacional multimodal mediante plantilla de chat (`apply_chat_template`) con contenido de tipo imagen.
- No dispone de tool calling ni de function calling documentados.
- No dispone de modo de razonamiento explicito (thinking mode) ni de capacidades de audio.
- Capacidad multilingue limitada al shan; el ajuste puede haber degradado el rendimiento del modelo base en otros idiomas.

## Casos de uso

- Digitalizacion de documentos historicos y administrativos en shan: el modelo transcribe lineas y parrafos con un CER del 0,55% sobre datos sinteticos, lo que lo hace adecuado para convertir archivos escaneados en texto editable, siempre que se validen muestras reales.
- Construccion de pipelines de OCR por bloques: para paginas completas conviene detectar primero lineas o bloques (por ejemplo con los modelos de layout o deteccion de Surya) y reconocer cada recorte por separado, aprovechando que el modelo rinde mejor en recortes de linea o parrafo.
- Creacion de corpus linguisticos en shan: la alta tasa de coincidencia exacta (128 de 150 muestras) permite generar texto etiquetado para entrenamiento de modelos de lenguaje o para estudios lexicograficos.
- Traduccion asistida y localizacion: integrado como primer paso de un pipeline que transcribe la imagen y despues pasa el texto a un modelo de traduccion, facilita la localizacion de contenidos a shan o desde shan.
- Accesibilidad para hablantes de shan: conversion de material impreso (libros, folletos, carteles) a texto que pueda leerse con sintetizadores de voz o lectores de pantalla.
- Indexacion y busqueda de archivos escaneados: al producir texto plano, permite alimentar motores de busqueda o sistemas de gestion documental con contenido en shan que de otro modo quedaria inaccesible.
- Automatizacion de tramites y formularios: extraccion de campos de texto de formularios impresos en shan, con revision humana posterior dada la advertencia sobre datos sinteticos.

## Benchmarks y rendimiento

Conjunto de validacion: 150 muestras de los datasets de OCR en shan (lineas y bloques de texto, limpias y aumentadas, tres fuentes).

| Modelo | CER | WER | Coincidencia exacta |
|---|---|---|---|
| `surya-ocr-2.5` (base) | 59,11% | 130,23% | 1 / 150 |
| Etapa 0 (shan-ocr-v1) | 3,54% | no disponible | no disponible |
| Este modelo (etapa 1) | 0,55% | 5,00% | 128 / 150 |

Desglose por segmento:

| Segmento | n | CER | WER | Exactas |
|---|---|---|---|---|
| Lineas de texto | 105 | 0,28% | 2,59% | 101 |
| Bloques de texto (multilinea) | 45 | 0,64% | 5,82% | 27 |
| Imagenes limpias | 30 | 0,50% | 5,43% | 23 |
| Imagenes aumentadas | 120 | 0,56% | 4,85% | 105 |
| Fuente Padauk | 39 | 0,29% | 3,33% | 32 |
| Fuente Pyidaungsu 2.5.3 | 58 | 0,53% | 4,71% | 50 |
| Fuente Noto Sans Myanmar | 53 | 0,76% | 6,61% | 46 |
| Dataset shan-ocr-v1 | 58 | 0,38% | 4,56% | 48 |
| Dataset shan-ocr-v2 | 92 | 0,67% | 5,31% | 80 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son especificas de la tarea de OCR en shan.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 (1,4 GB) el modelo cabe holgadamente en GPUs de 8 GB o menos; en cuantizacion de 8 bits o 4 bits el requisito baja a unos 1-2 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM; el propio autor entreno en una Tesla T4. Tambien es viable en A100, H100, RTX 4090, RTX 3090 y GPUs consumer de gama media como RTX 3060.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4070 y similares.
- Opciones de despliegue: `transformers` (requiere version reciente, entrenado con 5.17.0) con `AutoModelForImageTextToText`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER en shan | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `saturngod/surya-ocr-2.5-shan` | ~0,7B | no disponible | 0,55% | surya-ocr-license | Hugging Face |
| `datalab-to/surya-ocr-2.5` (base) | ~0,7B | no disponible | 59,11% | surya-ocr-license | Hugging Face |
| Otros modelos de OCR multilingue | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa mas relevante es con el modelo base, del que este es un ajuste fino: la mejora en CER pasa del 59,11% al 0,55% sobre el mismo conjunto de validacion. No se dispone de informacion sobre otros modelos de OCR especificos para shan con los que contrastar.

## Limitaciones y advertencias

- Los datos de entrenamiento y evaluacion son sinteticos (texto renderizado con fuentes y aumentado), por lo que cabe esperar tasas de error mas altas en escaneos reales, fotografias, caligrafia o fuentes poco habituales.
- Solo se evaluaron las fuentes Padauk, Pyidaungsu 2.5.3 y Noto Sans Myanmar; otras fuentes no estan cubiertas.
- No soporta texto manuscrito.
- No se ha evaluado en birmano ni en otras lenguas del alfabeto birmano, y el ajuste puede haber debilitado la capacidad del modelo base en esos idiomas.
- Riesgo de alucinacion: como modelo generativo de vision-lenguaje, puede producir texto plausible pero incorrecto en imagenes de baja calidad o con caracteres poco frecuentes; se recomienda validacion humana en produccion.
- La licencia es `surya-ocr-license`, heredada del modelo base; es imprescindible consultar la model card de `datalab-to/surya-ocr-2.5` para conocer las restricciones de uso comercial antes de desplegarlo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.
- Requiere una version reciente de `transformers` (entrenado con 5.17.0); versiones anteriores pueden no cargar la arquitectura `Qwen3_5ForConditionalGeneration`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saturngod/surya-ocr-2.5-shan
- Modelo base: https://huggingface.co/datalab-to/surya-ocr-2.5
- Metricas completas: https://huggingface.co/saturngod/surya-ocr-2.5-shan/blob/main/metrics.json
- Datalab: https://www.datalab.to/
- Repositorio de Surya OCR: https://github.com/datalab-to/surya
