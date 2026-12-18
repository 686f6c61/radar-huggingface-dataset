# Xylolabs/gemma-4-31B-it-GGUF

## Resumen

Xylolabs/gemma-4-31B-it-GGUF es la version cuantizada en formato GGUF del modelo multimodal google/gemma-4-31B-it, publicada por Xylolabs. El modelo base es un modelo de 30.697.345.596 parametros (aproximadamente 31B) con capacidad image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. Esta version GGUF esta pensada para ejecutarse con llama.cpp en CUDA, Metal o CPU, lo que permite desplegar el modelo en hardware de consumo y estaciones de trabajo sin necesidad de GPUs de centro de datos.

La relevancia de esta publicacion radica en que ofrece un abanico de cuantizaciones (desde Q2_K de 11,9 GB hasta Q8_0 de 32,6 GB) con metricas de fidelidad frente al modelo BF16 de referencia (divergencia KL media y acuerdo top-1), lo que permite elegir el equilibrio entre calidad y memoria. Incluye ademas sidecars multimodales (mmproj en F16 y Q8_0) para habilitar la entrada de imagenes, y un fichero imatrix para cuantizacion con importancia matricial.

El modelo esta etiquetado con licencia Apache 2.0 y soporte de idiomas ingles y coreano. La arquitectura subyacente del modelo base no se detalla en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-31B-it; no se detalla en la informacion proporcionada) |
| Parametros totales | 30.697.345.596 (aproximadamente 31B) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 64K segun la tabla de hardware del autor (32K en configuraciones de 24-32 GB, 64K con Q8_0 en 48 GB); no se especifica el maximo oficial del modelo base |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q3_K_M, IQ4_XS-imat, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); sidecars mmproj en F16 y Q8_0; fichero imatrix |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base google/gemma-4-31B-it en la informacion proporcionada: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones o mecanismo de atencion. Tampoco se detallan los datos de entrenamiento (numero de tokens, composicion del dataset) ni si se aplicaron tecnicas de RLHF o DPO.

Lo que si se documenta es el proceso de cuantizacion realizado por Xylolabs: conversion de los pesos originales a GGUF y cuantizacion con distintas precisiones, incluyendo una variante IQ4_XS con imatrix (matriz de importancia) para mejorar la fidelidad en cuantizaciones bajas. El modelo base es multimodal (pipeline image-text-to-text), y la version GGUF incluye sidecars mmproj (proyector multimodal) en F16 (1.199 GB) y Q8_0 (0.810 GB) para procesar imagenes. El autor indica que la referencia de calidad es el pase BF16 del modelo en Transformers sobre conversacion en ingles y coreano.

## Capacidades

- Generacion de texto conversacional (etiqueta conversational en el Hub).
- Procesamiento de imagenes y texto (image-text-to-text) mediante los sidecars mmproj.
- Razonamiento y respuesta directa; el autor documenta un parametro `enable_thinking` para desactivar el modo de razonamiento extendido (etiquetas think).
- Soporte multilingue limitado a ingles y coreano segun las etiquetas del modelo.
- Compatible con endpoints (tag endpoints_compatible) y con llama-server.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional local en ingles o coreano: el modelo puede ejecutarse con llama-cli o llama-server en una GPU de 24 GB usando Q3_K_M con contexto de 32K, lo que permite desplegar un chatbot privado sin conexion a servicios externos.
- Analisis de imagenes con descripcion textual: gracias a los sidecars mmproj, se pueden enviar imagenes junto con preguntas en texto para tareas de descripcion, extraccion de informacion o respuesta visual, todo dentro de un flujo llama.cpp.
- Prototipado de aplicaciones multimodales en estaciones de trabajo: con Q5_K_M (21,8 GB) y 32 GB de memoria se obtiene un equilibrio razonable de fidelidad (94,02% de acuerdo top-1) para desarrollar y validar pipelines image-text-to-text antes de pasar a produccion.
- Despliegue en servidores con GPU de 48 GB: la variante Q8_0 (32,6 GB) con contexto de 64K permite atender conversaciones largas con alta fidelidad (97,36% top-1) en entornos de inferencia controlados.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye BENCHMARKS.md con metricas KL y top-1 por cuantizacion, util para investigadores que quieran medir el impacto de la compresion en tareas concretas antes de elegir un fichero.
- Ejecucion en CPU o Metal: al ser GGUF compatible con llama.cpp en CPU y Metal, el modelo puede usarse en portatiles Apple Silicon o servidores sin CUDA para tareas de inferencia por lotes no criticas en latencia.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente al modelo BF16 de referencia en Transformers (ingles y coreano), con divergencia KL media y acuerdo top-1:

| Cuantizacion | Tamano | KL media | Top-1 |
|---|---:|---:|---:|
| Xylolabs Q2_K | 11.916 GB | 0.4023 | 71.12% |
| Xylolabs IQ3_M | 14.424 GB | 0.1230 | 83.13% |
| Xylolabs Q3_K_M | 15.287 GB | 0.1086 | 83.72% |
| Xylolabs IQ4_XS-imat | 16.736 GB | 0.0493 | 88.24% |
| Xylolabs Q5_K_M | 21.846 GB | 0.0116 | 94.02% |
| Xylolabs Q6_K | 25.201 GB | 0.0048 | 95.78% |
| Xylolabs Q8_0 | 32.636 GB | 0.0015 | 97.36% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun la tabla del autor:
  - 24 GB: Q3_K_M (15,3 GB) con contexto de 32K.
  - 32 GB: Q5_K_M (21,8 GB) con contexto de 32K.
  - 48 GB: Q8_0 (32,6 GB) con contexto de 64K.
- Cuantizaciones mas bajas (Q2_K de 11,9 GB, IQ3_M de 14,4 GB, IQ4_XS-imat de 16,7 GB) permiten ajustarse a GPUs de 16-24 GB, a costa de menor fidelidad.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (por ejemplo RTX 4090) con Q3_K_M o IQ4_XS-imat; en 16 GB solo con Q2_K o IQ3_M y contexto reducido.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) en CUDA, Metal o CPU; requiere commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior. El tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- Sidecars necesarios para vision: mmproj-gemma-4-31B-it-F16.gguf (1.199 GB) o mmproj-gemma-4-31B-it-Q8_0.gguf (0.810 GB), que anaden memoria adicional.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (no se incluyen parametros, contexto ni rendimiento de alternativas). La unica comparacion documentada es interna al repositorio, entre las distintas cuantizaciones del mismo modelo (ver tabla de benchmarks).

## Limitaciones y advertencias

- Idiomas limitados a ingles y coreano; no se garantiza calidad en castellano ni en otros idiomas.
- Las cuantizaciones bajas (Q2_K, IQ3_M, Q3_K_M) muestran una degradacion notable de fidelidad (top-1 entre 71% y 84%), por lo que no son recomendables para tareas sensibles a la precision.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan medidas especificas de mitigacion en la informacion disponible.
- La arquitectura, datos de entrenamiento y posibles sesgos del modelo base no estan documentados en la informacion proporcionada, lo que dificulta evaluar riesgos de sesgo.
- Requiere una version concreta de llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior); versiones anteriores pueden no cargar correctamente los ficheros.
- El uso de vision requiere cargar los sidecars mmproj, que consumen memoria adicional (hasta 1,199 GB en F16).
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero LICENSE del repositorio y las condiciones del modelo base google/gemma-4-31B-it.
- El repositorio ocupa 272,5 GB en total; descargar solo los ficheros necesarios para evitar consumo excesivo de disco.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Organizacion Xylolabs en GitHub (referenciada en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio Hugging Face
- Licencia: LICENSE dentro del repositorio Hugging Face
