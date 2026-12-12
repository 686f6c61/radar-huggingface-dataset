# yue-neg-613/Qwen4-35B-A3B-abliterated-Ja-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-Ja-GGUF es una cuantizacion GGUF del modelo orcarouter/Qwen4-35B-A3B-abliterated, una variante "abliterated" (con las direcciones de rechazo suprimidas) de la familia Qwen4 en configuracion Mixture-of-Experts con 35B parametros nominales y aproximadamente 3B activos por token. El modelo original procede del linaje Qwen y ha sido modificado por el usuario orcarouter; esta version GGUF la publica yue-neg-613, un tercero que documenta el proceso de conversion y ajuste.

El repositorio aplica dos transformaciones sobre el modelo base: la conversion a GGUF en BF16 y una cuantizacion UD-IQ4_XS con datos imatrix de Unsloth, seguida de un ajuste orientado a reforzar el japones mediante el script patch_qwen4_ja.py de mattyatea, que fija a 0.0 los valores de 28.428 tokens del LM Head. El modelo pesa 56.376.690.560 parametros segun los safetensors del repo base y ocupa 31 GB en el repositorio.

Es relevante ahora porque combina tres tendencias del ecosistema abierto: cuantizaciones de baja precision con imatrix para reducir huella, modelos MoE eficientes en inferencia y ajustes linguisticos especificos para japones. La licencia Apache 2.0 heredada facilita su uso comercial, aunque el autor advierte que no ha realizado mediciones de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), linaje Qwen4 |
| Parametros totales | 56.376.690.560 |
| Parametros activos | Aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | Hasta 524.288 tokens en la configuracion de prueba documentada |
| Tipos de cuantizacion | UD-IQ4_XS (unica publicada en este repo) |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts: 35B parametros nominales con aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. La variante "abliterated" implica que se han eliminado o atenuado las direcciones de activacion asociadas al rechazo de peticiones, un procedimiento habitual en la comunidad para obtener modelos mas permisivos.

Sobre esa base, esta publicacion realiza: conversion a GGUF ejecutada en BF16, cuantizacion UD-IQ4_XS empleando los ficheros imatrix publicados por Unsloth en Unsloth/Qwen4-35B-A3B-GGUF, y un parche linguistico japones tomado de mattyatea/Qwen4-35B-A3B-UD-IQ4_XS-JA-NoZhLeak-GGUF. Ese parche fija a 0.0 los valores del LM Head correspondientes a 28.428 tokens, presumiblemente para evitar filtraciones de tokens chinos (el sufijo "NoZhLeak" sugiere "no Chinese leak") y reforzar la generacion en japones. No se documentan detalles sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational" del repositorio.
- Razonamiento y respuesta a preguntas factuales en japones e ingles.
- Capacidad de sintesis y explicacion de temas complejos (el ejemplo de la model card aborda el terremoto de Kumamoto de 2016).
- Soporte de contexto largo: la configuracion de prueba emplea 524.288 tokens.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que facilita su despliegue como servicio.
- Ajuste especifico para reducir filtraciones de tokens no japoneses en la generacion en japones.
- Capacidades de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades de vision: la configuracion de prueba desactiva explicitamente la vision (--vision off), por lo que no se garantiza en esta cuantizacion.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistencia conversacional en japones: el parche del LM Head y la cuantizacion estan orientados a producir respuestas naturales en japones con menos contaminacion de tokens de otros idiomas, adecuado para chatbots de atencion al cliente en ese mercado.
- Procesamiento de documentos largos: con contexto de hasta 524.288 tokens puede resumir o extraer informacion de contratos, informes o expedientes extensos en una sola pasada.
- Generacion de contenido editorial en japones: redaccion de articulos, fichas o resumenes donde se requiere registro formal y coherencia terminologica.
- Analisis de texto tecnico o cientifico: el ejemplo de la model card muestra capacidad para estructurar explicaciones sobre sismologia; sirve para divulgacion y documentacion tecnica.
- Despliegue en hardware de gama media: al ser MoE con 3B activos y cuantizacion IQ4_XS, puede ejecutarse en GPUs de 32 GB (el autor lo prueba en una Intel Arc Pro B70) o en configuraciones consumer con suficiente VRAM.
- Investigacion sobre alineacion y modelos abliterated: util para estudiar el comportamiento de modelos sin direcciones de rechazo en entornos controlados.
- Integracion en pipelines via endpoints: la compatibilidad con endpoints permite exponerlo como API interna para tareas de generacion por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no ha realizado mediciones de rendimiento ni verificaciones, y que no puede garantizar su comportamiento.

## Requisitos de hardware

- VRAM estimada: la cuantizacion UD-IQ4_XS de un modelo de 56.376 millones de parametros requiere aproximadamente 30-32 GB de VRAM para los pesos, mas overhead de contexto.
- GPU recomendadas: Intel Arc Pro B70 32GB (entorno documentado por el autor), NVIDIA A100 40GB, H100, RTX 6000 Ada 48GB.
- GPU consumer: cabe en RTX 4090 24GB solo con contextos reducidos o cuantizaciones mas agresivas no publicadas en este repo; con 32 GB (RTX 5090 o similar) es viable.
- Opciones de despliegue: llama.cpp, Ollama, y el motor Strata-Engine (SYCL) documentado por el autor; compatibilidad con vLLM o TGI no confirmada para GGUF.
- Latencia y throughput: no disponibles; el autor no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Ja-GGUF (este) | 56,4B totales / ~3B activos | hasta 524.288 | Apache 2.0 | GGUF IQ4_XS | Ajuste japones, abliterated |
| orcarouter/Qwen4-35B-A3B-abliterated | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| mattyatea/Qwen4-35B-A3B-UD-IQ4_XS-JA-NoZhLeak-GGUF | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | GGUF IQ4_XS | Origen del parche japones |
| Unsloth/Qwen4-35B-A3B-GGUF | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | GGUF (varias) | Proporciona imatrix |

## Limitaciones y advertencias

- El autor declara no haber realizado verificaciones de rendimiento ni pruebas de calidad; no hay garantias de comportamiento.
- Al ser un modelo "abliterated", se han suprimido las direcciones de rechazo, lo que incrementa el riesgo de generar contenido inapropiado, sesgado o danino sin filtros.
- Riesgo de alucinacion propio de los modelos generativos; el ejemplo de la model card contiene errores factuales y mezclas de idiomas (terminos en ingles y chino intercalados), lo que evidencia inestabilidad linguistica.
- El ajuste japones fija 28.428 tokens del LM Head a 0.0, lo que puede degradar la generacion en otros idiomas distintos del japones y del ingles.
- Idiomas soportados limitados a japones e ingles; el castellano no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el parche deben verificarse de forma independiente; el autor asume la licencia de ambos.
- El contexto maximo de 524.288 tokens esta documentado en la configuracion de prueba, pero no se garantiza su calidad en toda la ventana.
- Compatibilidad con motores distintos de Strata-Engine, llama.cpp u Ollama no esta confirmada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yue-neg-613/Qwen4-35B-A3B-abliterated-Ja-GGUF
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Origen del parche japones: https://huggingface.co/mattyatea/Qwen4-35B-A3B-UD-IQ4_XS-JA-NoZhLeak-GGUF
- Imatrix de Unsloth: https://huggingface.co/Unsloth/Qwen4-35B-A3B-GGUF
