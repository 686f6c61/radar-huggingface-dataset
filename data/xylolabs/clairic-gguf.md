# Xylolabs/clairic-GGUF

## Resumen

Clairic GGUF es la distribucion cuantizada en formato GGUF de Cloudflare/clairic, un modelo multimodal de 27.000 millones de parametros derivado de un fine-tune de Qwen/Qwen3.8-27B orientado a extraccion estructurada de informacion. El trabajo de conversion y cuantizacion lo firma Xylolabs, que publica los pesos en llama.cpp con soporte para el codificador de vision y salida JSON guiada por esquema.

El modelo resuelve el problema de extraer datos estructurados a partir de entradas que combinan texto e imagen (pipeline image-text-to-text), con enfasis en salida conforme a un JSON Schema. Su relevancia practica reside en que permite desplegar un modelo de 27B con vision en estaciones de trabajo de 24 GB de VRAM (cuantizacion Q4_K_M, 16,78 GB) manteniendo una fidelidad alta frente a BF16: KL media de 0,0190 y 94,72% de acuerdo top-1 en la evaluacion publicada por el autor de la cuantizacion.

La ficha documenta la version GGUF; los datos de arquitectura, entrenamiento y benchmarks del modelo base Cloudflare/clairic no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5/Qwen3.8-27B segun los tags de la model card; detalles de capas y atencion no disponibles |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 128K segun la tabla de hardware del autor; 32K en configuracion de 24 GB y 64K en 32 GB |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, Q2_K; cuantizacion con imatrix (sidecar `clairic.imatrix.gguf`, 23,38 MB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con `mmproj` separado para el codificador de vision |

## Arquitectura y entrenamiento

La informacion disponible describe un modelo multimodal de 27B construido como fine-tune de Qwen/Qwen3.8-27B para extraccion estructurada, con un codificador de vision que se distribuye como archivo `mmproj` independiente en formato GGUF. Los tags del repositorio apuntan a una base de la familia Qwen3.5 y a capacidades de salida estructurada; no se publican datos sobre numero de capas, tipo de atencion, dimensiones de embedding ni mecanismo de fusion de la modalidad visual.

No hay informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla ninguna innovacion tecnica del modelo base. Lo que si esta documentado es el proceso de cuantizacion: conversion a GGUF y cuantizacion con imatrix, con mediciones de divergencia KL y acuerdo top-1 frente a BF16 sobre WikiText-2 (80 x 512) y un conjunto held-out (40 x 512), ejecutadas con llama.cpp e4b620af y `-ngl 99`.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Entrada multimodal imagen-texto: pipeline `image-text-to-text` con codificador de vision en `mmproj`.
- Extraccion de informacion estructurada como caso de uso principal del fine-tune.
- Salida JSON restringida por esquema: `response_format` con `json_schema` en llama-server o `--json-schema` en llama-cli.
- Modo de razonamiento configurable mediante `enable_thinking` en los kwargs de la plantilla de chat (etiquetas think).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de plantilla Jinja (`--jinja`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y uso como agente: no documentados explicitamente en la model card.

## Casos de uso

- Extraccion de campos desde documentos escaneados: el modelo recibe la imagen de una factura o formulario y devuelve un JSON ajustado a un esquema definido en la peticion, lo que elimina el parseo posterior y reduce errores de formato en pipelines de digitalizacion.
- Procesamiento de tickets y justificantes de gasto: con Q4_K_M en 24 GB de VRAM se pueden procesar lotes de imagenes a 32K de contexto, extrayendo importes, fechas y proveedores de forma consistente.
- Clasificacion y enrutado de correo con adjuntos: el modelo analiza texto e imagen del adjunto y devuelve una etiqueta estructurada que alimenta un sistema de triaje.
- Digitalizacion de inventarios y etiquetas: lectura de etiquetas o fotografias de producto para generar registros estructurados con campos normalizados.
- Asistencia a la revision documental en back office: extraccion de clausulas y metadatos de contratos o polizas con salida validable contra esquema, integrable en un flujo de aprobacion humano.
- Servicio local de extraccion en estacion de trabajo: despliegue con llama-server en una GPU de 24 GB usando Q4_K_M (16,78 GB) y contexto de 32K, sin dependencia de API externa, para datos sensibles que no deben salir de la organizacion.
- Generacion de datasets sinteticos etiquetados: uso del modo sin thinking para producir pares imagen-JSON a gran volumen y entrenar modelos auxiliares de extraccion.

## Benchmarks y rendimiento

El autor de la cuantizacion publica metricas de fidelidad frente a BF16 (no benchmarks de tarea como MMLU o HumanEval, que no estan disponibles).

| Cuantizacion | Tamano | KL WikiText-2 | KL held-out | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 28,62 GB | 0,0009 | 0,0009 | 0,0009 | 98,76% |
| Q6_K | 22,11 GB | 0,0021 | 0,0030 | 0,0025 | 97,93% |
| Q5_K_M | 19,36 GB | 0,0041 | 0,0071 | 0,0056 | 97,07% |
| Q4_K_M | 16,78 GB | 0,0128 | 0,0252 | 0,0190 | 94,72% |
| Q4_K_S | 15,63 GB | 0,0157 | 0,0302 | 0,0230 | 94,29% |
| IQ4_XS | 15,35 GB | 0,0158 | 0,0307 | 0,0233 | 93,98% |
| Q3_K_M | 13,55 GB | 0,0498 | 0,0822 | 0,0660 | 90,24% |
| IQ3_M | 12,82 GB | 0,0671 | 0,0949 | 0,0810 | 89,36% |
| Q2_K | 11,10 GB | 0,1361 | 0,2139 | 0,1750 | 83,55% |

Las cuantizaciones por debajo de 4,5 bits por peso (Q3_K_M, IQ3_M y Q2_K) estan marcadas por el autor como destinadas a equipos con memoria limitada. Mediciones realizadas con llama.cpp e4b620af, `-ngl 99`, sobre WikiText-2 (80 x 512) y held-out (40 x 512).

## Requisitos de hardware

- VRAM para inferencia: desde 11,10 GB (Q2_K) hasta 28,62 GB (Q8_0) solo para los pesos; hay que sumar el `mmproj` de vision, la cache KV y el overhead de llama.cpp.
- Configuraciones recomendadas por el autor: 24 GB con Q4_K_M (16,8 GB) y contexto de 32K; 32 GB con Q6_K (22,1 GB) y 64K; 48 GB con Q8_0 (28,6 GB) y 128K.
- GPU de consumo: cabe en una RTX 4090 o RTX 3090 de 24 GB con Q4_K_M o inferior; Q6_K y Q8_0 requieren GPUs de 32 GB o 48 GB (por ejemplo, A6000, L40S, A100 40 GB).
- Despliegue: llama.cpp (llama-server, llama-cli) con version e4b620af1 o posterior; el formato GGUF permite tambien su uso en entornos compatibles con llama.cpp como Ollama o LM Studio, aunque no estan documentados por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El repositorio completo ocupa 156,9 GB, por lo que conviene descargar solo el archivo de cuantizacion y el `mmproj` necesarios.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos de modelos comparables en la misma categoria (extraccion estructurada multimodal de ~27B). La unica referencia directa es el modelo base del que deriva:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/clairic-GGUF (Q8_0) | 26,9B | hasta 128K | GGUF | Apache 2.0 | KL media 0,0009 frente a BF16 |
| Cloudflare/clairic (BF16) | 26,9B | no disponible | pesos originales | Apache 2.0 | Modelo base; requiere mas VRAM |
| Qwen/Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible | Base del fine-tune segun la model card |

## Limitaciones y advertencias

- No hay informacion sobre sesgos del modelo ni sobre el dataset de entrenamiento, por lo que no se puede evaluar su comportamiento en dominios sensibles.
- Riesgo de alucinacion en extraccion: la salida guiada por esquema reduce errores de formato, pero no garantiza que los valores extraidos existan en la imagen; conviene validar campos criticos.
- Las cuantizaciones Q3_K_M, IQ3_M y Q2_K degradan notablemente la fidelidad (KL media de 0,0660 a 0,1750 y top-1 de 90,24% a 83,55%) y no se recomiendan para produccion con requisitos de exactitud.
- El contexto maximo de 128K solo es alcanzable con Q8_0 y 48 GB de VRAM; en 24 GB la ventana practica baja a 32K.
- Idiomas soportados no disponibles: no se puede asumir un rendimiento multilingue equivalente al de la familia Qwen sin evaluacion propia.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el fine-tune pueden arrastrar condiciones adicionales no reflejadas en la informacion disponible; conviene revisar la licencia de Cloudflare/clairic y de Qwen.
- La model card no documenta tool calling ni comportamiento agentico; no debe asumirse su soporte sin pruebas.
- Dependencia de una version concreta de llama.cpp (e4b620af1 o superior) para el soporte correcto de vision y plantilla Jinja.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/clairic-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Modelo Qwen de referencia: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del autor de la cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/clairic-GGUF/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/clairic-GGUF/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/clairic-GGUF/blob/main/LICENSE
