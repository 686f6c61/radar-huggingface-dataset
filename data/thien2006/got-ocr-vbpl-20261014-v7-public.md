# thien2006/got-ocr-vbpl-20261014-v7-public

## Resumen

GOT-OCR2.0 full finetune es un ajuste fino completo del modelo de OCR general stepfun-ai/GOT-OCR-2.0-hf, orientado a la digitalizacion de documentos administrativos en vietnamita. Lo publica el usuario thien2006 en Hugging Face como `got-ocr-vbpl-20261014-v7-public` y se distribuye en formato transformers/safetensors con 560.528.640 parametros totales (1,1 GB de repositorio).

El modelo resuelve la tarea de image-text-to-text aplicada a OCR: recibe una imagen de documento (preprocesada a 1024x1024 con 256 tokens de imagen) y devuelve el contenido transcrito en markdown, HTML o texto plano segun el prompt de formato. Es relevante porque demuestra un flujo de fine-tuning completo sobre el checkpoint base de GOT-OCR 2.0 con datos mixtos (paginas sinteticas y scans reales, ~6,7K paginas), reportando curvas de perdida en dos conjuntos de evaluacion separados.

El checkpoint declarado como mejor es el paso 700 (epoca 1,92 de 3), con perdida de 0,0354 en 137 scans reales y 0,0140 en 200 muestras sinteticas. No se proporcionan datos de licencia ni de idiomas en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GOT-OCR 2.0, tarea image-text-to-text; tipo de arquitectura no detallado en la informacion) |
| Parametros totales | 560.528.640 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el pipeline procesa 1 imagen a 1024x1024 con 256 tokens de imagen; longitud de contexto textual no indicada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; entrenamiento con fp32 master + bf16) |
| Idiomas soportados | no disponibles en metadatos; la model card indica entrenamiento para OCR de vietnamita |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Se trata de un ajuste fino completo del modelo base stepfun-ai/GOT-OCR-2.0-hf, que se usa como pipeline image-text-to-text. La model card no detalla la arquitectura interna (por ejemplo, tipo de vision encoder o backbone de lenguaje), por lo que este dato queda como no disponible. El preprocesamiento descrito es fijo: una imagen redimensionada a 1024x1024 y representada con 256 tokens de imagen mediante el marcado de imagen del sistema base.

El entrenamiento se realizo con learning rate 2e-5, scheduler cosine, batch efectivo de 16 y precision fp32 master mas bf16, durante 3 epocas. Los datos son `ocr_data/gop`, unas 6,7K paginas compuestas por contenido generado por codigo y scans reales transcritos con Gemini, descartando plantillas JSON con multiples imagenes. El prompt de sistema es el original de GOT ("You should follow the instructions carefully and explain your answers in detail."), la parte de usuario contiene el marcado de imagen con 256 tokens de relleno y un prompt de plantilla de formato (md, html o txt), y la salida termina con el token de fin de turno del formato de chat. Se reportan perdidas en 137 scans reales y en 200 muestras sinteticas; la perdida en scans reales desciende de 0,0399 (paso 100) a 0,0354 (paso 700), y la perdida sintetica de 0,0160 a 0,0140.

## Capacidades

- Reconocimiento optico de caracteres (OCR) de documentos administrativos en vietnamita sobre imagenes de entrada.
- Transcripcion de contenido de imagen a texto plano, markdown o HTML, seleccionable mediante el prompt de formato.
- Procesamiento de paginas escaneadas reales y de paginas generadas sinteticamente.
- Salida con formato estructurado (markdown/HTML) a partir de una sola imagen por inferencia.
- Integracion como pipeline image-text-to-text en transformers.
- Compatibilidad declarada con endpoints (tag endpoints_compatible).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision general fuera de OCR, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalizacion de expedientes administrativos: cada pagina escaneada se envia al modelo con el prompt de formato markdown para obtener texto estructurado indexable en un gestor documental, aprovechando el ajuste especifico sobre scans reales de documentos administrativos vietnamitas.
- Extraccion de texto para busqueda enterprise: se procesan lotes de 1024x1024 por pagina y se almacena la salida en markdown/HTML para alimentar motores de busqueda o RAG, ya que el formato de salida se controla desde el prompt.
- Conversion de formularios a HTML: usando el prompt de plantilla HTML, el modelo puede devolver tablas y campos como marcado util para renderizado web o comparacion posterior contra plantillas.
- Validacion de pipelines de OCR: el modelo sirve como referencia de calidad en tareas de regresion, dado que la model card publica perdidas sobre dos conjuntos distinguidos (137 scans reales y 200 muestras sinteticas).
- Generacion de datos sinteticos etiquetados: como fue entrenado con una mezcla de paginas generadas por codigo y scans reales, puede emplearse para transcribir paginas sinteticas de prueba en entornos de desarrollo sin datos sensibles.
- Prototipado con transformers y endpoints: el tag endpoints_compatible permite desplegar el modelo como endpoint de inferencia image-text-to-text para demostraciones o pruebas de concepto internas.
- Automatizacion de archivo historico en vietnamita: conversion masiva de documentos antiguos escaneados a texto plano o markdown para reduccion de almacenamiento y consulta rapida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica evaluacion publicada son perdidas (loss) internas del ajuste:

| Paso | Epoca | eval_scan_that_loss (137 scans reales) | eval_sinh_loss (200 muestras sinteticas) |
|---|---|---|---|
| 100 | 0,27 | 0,0399 | 0,0160 |
| 200 | 0,55 | 0,0381 | 0,0163 |
| 300 | 0,82 | 0,0374 | 0,0160 |
| 400 | 1,10 | 0,0367 | 0,0149 |
| 500 | 1,37 | 0,0362 | 0,0142 |
| 600 | 1,65 | 0,0357 | 0,0141 |
| 700 | 1,92 | 0,0354 | 0,0140 |

No hay comparativa con modelos similares publicada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 560,5M de parametros, la inferencia en bf16 requiere en torno a 1,1 GB solo de pesos, mas activaciones y memoria del vision encoder y del procesador de imagenes, por lo que una GPU consumer de 8-12 GB es suficiente para una imagen a 1024x1024.
- GPU recomendadas: no se indican en la model card. Por tamano de pesos, cualquier GPU con al menos 6-8 GB de VRAM deberia poder cargar el modelo en bf16; GPU de centro de datos (A100, H100) no son necesarias para inferencia.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090), aunque esta estimacion no esta confirmada por el autor.
- Opciones de despliegue: transformers (libreria declarada), integracion endpoints-compatible; vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thien2006/got-ocr-vbpl-20261014-v7-public | 560.528.640 | no disponible | loss 0,0354 (137 scans reales), loss 0,0140 (200 muestras sinteticas) | no disponible | Hugging Face, transformers, safetensors |
| stepfun-ai/GOT-OCR-2.0-hf (modelo base) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de OCR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas queda como no disponible por falta de datos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un finetune especifico para OCR de documentos administrativos en vietnamita; su rendimiento fuera de ese dominio y idioma no esta documentado.
- La licencia no esta indicada en los metadatos ni en la model card, por lo que no queda acreditado el uso comercial; debe consultarse al autor o al modelo base stepfun-ai/GOT-OCR-2.0-hf antes de produccion.
- Los idiomas soportados no estan declarados en los metadatos; solo la model card menciona el entrenamiento en vietnamita.
- El preprocesamiento exige imagenes de 1024x1024 y 256 tokens de imagen, lo que impone restricciones al formato de la entrada y puede penalizar documentos de resolucion muy alta o con multiples imagenes (las plantillas JSON con multiples imagenes fueron excluidas del entrenamiento).
- Riesgo de alucinacion: no hay evaluacion de tasa de error por caracteres ni de fidelidad en escaneos degradados; los unicos indicadores son perdidas, que no garantizan exactitud en la transcripcion.
- Sesgos conocidos: no disponibles; al entrenarse sobre datos sinteticos generados por codigo y transcritos con Gemini, puede heredar sesgos de esas fuentes.
- Repositorio muy reciente (creado y actualizado el 2026-12-29) y sin descargas ni likes, lo que implica una validacion comunitaria nula.
- No se documentan capacidades de agentes, tool calling ni razonamiento multi-paso, por lo que no es adecuado para tareas conversacionales generales.

## Enlaces

- Hugging Face: https://huggingface.co/thien2006/got-ocr-vbpl-20261014-v7-public
- Modelo base: https://huggingface.co/stepfun-ai/GOT-OCR-2.0-hf
- No se encontraron otros enlaces relevantes (papers, blogs, repositorios o demos) en la informacion proporcionada.
