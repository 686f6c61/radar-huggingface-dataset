# VALOR0316/mt_slm_doc_parse-4b-general

## Resumen

`mt_slm_doc_parse-4b-general` es un modelo especializado en el parseo de documentos, desarrollado por el usuario VALOR0316 para el arena `doc_parse-4b-general` de la plataforma Microtensor. Se trata de un fine-tuning del modelo multimodal Qwen3.5-4B de Alibaba, con aproximadamente 4.660 millones de parametros, orientado especificamente a convertir imagenes de paginas en Markdown y tablas HTML, operando siempre con el modo de razonamiento desactivado.

El modelo parte de una arquitectura transformer multimodal (image-text-to-text) heredada de Qwen3.5-4B, con un encoder de vision congelado durante el entrenamiento y actualizaciones LoRA en la parte textual que se han fusionado en los pesos finales publicados en BF16. Esta orientado a tareas de extraccion estructurada de contenido documental, un nicho con demanda creciente en pipelines de digitalizacion, RAG sobre documentos escaneados y automatizacion de procesos administrativos.

Su relevancia actual es limitada: se trata de una submission de competicion con cero descargas y cero likes en el Hub, publicada en diciembre de 2026, con una licencia propia de la plataforma (`microtensor-submission`) que restringe su uso fuera del contexto del arena. No se han publicado resultados de benchmarks ni evaluaciones publicas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5-4B |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (licencia custom, enlace a terminos de Microtensor) |
| Formato de pesos | safetensors |
| Encoder de vision | congelado durante el fine-tuning |
| Modo de razonamiento | desactivado (thinking disabled) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, un transformer multimodal que combina un encoder de vision con un decoder de lenguaje. En este fine-tuning, el encoder de vision se mantuvo congelado y las actualizaciones se aplicaron exclusivamente en la parte textual mediante LoRA, cuyas matrices se fusionaron posteriormente en los pesos finales publicados en BF16. Esto implica que las capacidades de percepcion visual son las del modelo base sin modificar, mientras que el comportamiento de generacion se ha ajustado al formato de salida esperado (Markdown y tablas HTML).

La model card menciona que el directorio de entrenamiento contiene la receta, las fuentes de datos y las metricas de optimizacion registradas, pero no se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta ninguna innovacion arquitectonica adicional mas alla del propio fine-tuning supervisado. El modelo opera con el modo de razonamiento desactivado, lo que sugiere un entrenamiento orientado a respuestas directas sin cadenas de pensamiento extensas.

## Capacidades

- Conversion de imagenes de paginas de documento a Markdown estructurado.
- Extraccion de tablas y conversion a formato HTML.
- Procesamiento de entrada multimodal (imagen + texto) segun el pipeline `image-text-to-text`.
- Generacion de texto condicionada por imagen, con el encoder de vision heredado de Qwen3.5-4B.
- Operacion en modo sin razonamiento (thinking disabled), optimizada para salida directa.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): vision si; audio no disponible; thinking mode explicitamente desactivado.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo recibe la imagen de una pagina y devuelve Markdown con la estructura preservada, lo que permite convertir archivos fisicos o PDFs escaneados en texto editable y estructurado para su indexacion.
- Extraccion de tablas financieras o administrativas: al generar HTML, las tablas de facturas, balances o formularios pueden parsearse directamente con librerias de scraping HTML y volcarse a bases de datos relacionales.
- Pipelines de RAG sobre documentos corporativos: la salida Markdown facilita el troceado (chunking) por secciones y encabezados, mejorando la calidad de recuperacion en sistemas de preguntas y respuestas sobre documentacion interna.
- Automatizacion de procesos de back office: procesamiento de formularios, albaranes o contratos escaneados para extraer contenido estructurado y reducir la introduccion manual de datos.
- Construccion de corpus de entrenamiento: generacion de pares imagen-Markdown a escala para entrenar o evaluar otros modelos de parseo documental dentro del arena de Microtensor.
- Preprocesamiento en sistemas de accesibilidad: conversion de documentos visuales a texto estructurado para lectores de pantalla o interfaces de consulta.
- Evaluacion comparativa en el arena: participacion como submission en `doc_parse-4b-general` para medir su rendimiento frente a otros especialistas en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclaman puntuaciones de evaluacion privadas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,3 GB solo para pesos (4,66 mil millones de parametros a 2 bytes), mas overhead de activaciones y del encoder de vision; en la practica, se recomienda un minimo de 12-16 GB de VRAM.
- En cuantizacion de 8 bits: alrededor de 4,7 GB de pesos; en 4 bits, alrededor de 2,3 GB, aunque no se documentan versiones cuantizadas oficiales.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para inferencia en BF16 sin problemas de memoria.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB) o RTX 4080 (16 GB) con cuantizacion; en GPUs de 8 GB requeriria cuantizacion agresiva no documentada.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servir en produccion; llama.cpp u Ollama solo si se generan pesos GGUF, que no se distribuyen en el repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mt_slm_doc_parse-4b-general | 4,66 B | no disponible | microtensor-submission | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | Apache 2.0 | Hugging Face |
| Otros especialistas del arena doc_parse-4b-general | no disponible | no disponible | no disponible | no disponible |

La comparacion con alternativas de la misma categoria no esta disponible en la informacion proporcionada. El unico punto de referencia claro es el modelo base Qwen3.5-4B, del que este fine-tuning hereda arquitectura y encoder de vision, con licencia Apache 2.0 mas permisiva que la licencia custom de la submission.

## Limitaciones y advertencias

- Licencia restrictiva: `microtensor-submission` remite a los terminos de Microtensor; el uso comercial fuera del arena no esta garantizado y debe revisarse en el enlace de licencia.
- Modelo de competicion sin validacion externa: cero descargas y cero likes, sin evaluaciones publicas ni benchmarks reportados.
- Especializacion estrecha: entrenado exclusivamente para parseo de documentos a Markdown y tablas HTML; su rendimiento en otras tareas no esta documentado y probablemente sea inferior al del modelo base.
- Modo de razonamiento desactivado: no es adecuado para tareas que requieran cadenas de pensamiento o razonamiento multi-paso.
- Encoder de vision congelado: las limitaciones visuales del modelo base (resolucion, tipos de documento, idiomas en imagen) se heredan sin mejoras.
- Idiomas soportados no documentados: riesgo de degradacion en documentos en idiomas distintos de los vistos en el entrenamiento, cuya composicion no se detalla.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar contenido en tablas o texto cuando la imagen es de baja calidad, esta rotada o contiene ruido.
- Sesgos: no se documentan sesgos conocidos, pero al derivar de Qwen3.5-4B puede heredar los del modelo base.
- Sin garantias de soporte: repositorio con una unica actualizacion y sin mantenimiento aparente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VALOR0316/mt_slm_doc_parse-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Terminos de licencia de Microtensor: https://www.microtensor.cloud/terms
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
