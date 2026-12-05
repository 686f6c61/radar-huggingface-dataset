# Vishva007/dots.mocr-NVFP4

## Resumen

dots.mocr-NVFP4 es una cuantizacion de precision NVFP4 (4 bits) del modelo multimodal dots.mocr, desarrollado originalmente por dots-studio. Se trata de un modelo de vision-lenguaje especializado en OCR y parseo de documentos, capaz de convertir imagenes de documentos en Markdown estructurado, tablas HTML, formulas LaTeX y graficos SVG. La cuantizacion la firma Vishva007 mediante Intel AutoRound, con el objetivo de ofrecer pesos listos para produccion con vLLM a bajo coste de memoria.

El modelo base cuenta con aproximadamente 3.039 millones de parametros (3,04 B) y una ventana de contexto de 32.768 tokens segun la configuracion de despliegue recomendada. La cuantizacion preserva el codificador visual en precision completa (`quant_nontext_module=False`), una decision tecnica clave para no degradar el anclaje visual necesario en tareas de grounding documental.

Su relevancia actual radica en que demuestra que un modelo OCR multimodal de 3 B puede cuantizarse a 4 bits NVFP4 manteniendo un rendimiento competitivo (83,9 en olmOCR-Bench para el modelo base) y desplegarse con vLLM en GPUs de consumo, lo que abarata pipelines de digitalizacion documental a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision tower + LLM), pesos con `custom_code` |
| Parametros totales | 3.039.179.264 (~3,04 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun `--max-model-len` recomendado en vLLM) |
| Tipos de cuantizacion | NVFP4 (4 bits), group size 16, simetrica; AutoRound + GPTQ |
| Idiomas soportados | en, zh, hi, ta, te (segun model card); calibracion adicional en 12 idiomas indicos |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors) |
| Tamano del repo | 4,2 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base dots.mocr es un modelo multimodal de tipo vision-lenguaje orientado a parseo documental. La model card no detalla la arquitectura interna del transformer (numero de capas, dimensiones, atencion), pero si confirma que existe un "vision tower" (codificador visual) que en esta cuantizacion se mantiene en precision completa. El modelo usa `custom_code`, lo que implica que requiere `--trust-remote-code` en vLLM.

La cuantizacion AutoRound se realizo con 1.200 iteraciones sobre 512 muestras de calibracion con longitud de secuencia 4096 y aceleracion `torch.compile`. El dataset de calibracion combina 224 muestras de `allenai/olmOCR-mix-1025` en ingles (mas 39 de relleno), 144 muestras multilingues del mismo dataset y 12 muestras por idioma de `CohereForAI/aya_dataset` en 12 lenguas indicas (hindi, tamil, telugu, malayalam, kannada, marathi, bengali, gujarati, punyabi, odia, urdu y assamese). No se especifican datos sobre el entrenamiento original del modelo base (tokens, RLHF/DPO) en la informacion disponible.

## Capacidades

- OCR de documentos: conversion directa de imagenes a Markdown con estructura preservada.
- Generacion nativa de tablas HTML a partir de tablas en imagenes.
- Transcripcion de formulas matematicas a LaTeX.
- Generacion de graficos SVG a partir de contenido visual.
- Parseo de documentos con orden de lectura (read order) preservado.
- Capacidades multilingues en ingles, chino, hindi, tamil y telugu, con calibracion adicional en 12 idiomas indicos.
- Salida estructurada nativa (Markdown, HTML, LaTeX, SVG).
- Soporte de conversacion multi-turno (pipeline image-text-to-text, tag `conversational`).
- No se menciona soporte explicito de tool calling ni de agentes multi-step en la informacion disponible.

## Casos de uso

- Digitalizacion masiva de facturas y albaranes: el modelo convierte imagenes de documentos administrativos en Markdown o tablas HTML estructuradas, listas para ingesta en sistemas ERP, gracias a su salida estructurada nativa y su ventana de 32 K tokens.
- Procesamiento de articulos cientificos: extraccion de formulas LaTeX y tablas HTML de papers en PDF renderizados como imagen, adecuado por su capacidad especifica de generar LaTeX y tablas.
- Digitalizacion de documentacion multilingue en India: cobertura calibrada en hindi, tamil, telugu y otras nueve lenguas indicas, util para administraciones o empresas con corpus en esos idiomas.
- Conversion de graficos y diagramas a SVG: generacion de SVG a partir de figuras en documentos, util para reconstruir contenido visual en formatos editables.
- Pipeline de atencion al ciudadano: extraccion de datos de formularios escaneados en ingles y chino con contexto largo, integrable en flujos de back-office.
- Servicio de OCR de alto rendimiento: despliegue con vLLM usando `--max-num-seqs 128` y prefix caching para servir peticiones concurrentes de parseo documental a bajo coste, ya que los pesos NVFP4 ocupan unos 4,2 GB.
- Archivado y busqueda documental: conversion de lotes de documentos a Markdown indexable para motores de busqueda internos.

## Benchmarks y rendimiento

Resultados publicados para el modelo base (no para la version cuantizada):

| Benchmark | Resultado |
|---|---|
| olmOCR-Bench (Overall) | 83,9 |
| OmniDocBench v1.5 (TextEdit) | 0,031 |
| OmniDocBench v1.5 (Read OrderEdit) | 0,029 |

No se han publicado resultados de benchmarks especificos para la version NVFP4 cuantizada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos NVFP4 ocupan aproximadamente 4,2 GB en disco; en inferencia se necesita ademas el KV cache y el codificador visual en bfloat16, por lo que se recomienda un minimo de 8-12 GB de VRAM efectiva.
- GPU recomendadas: A100, H100 o L40S para produccion con alta concurrencia; RTX 4090 valida para despliegues de un solo flujo.
- GPU de consumo: cabe en GPUs consumer con al menos 12 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090). El codificador visual en precision completa eleva el requisito respecto a un LLM puro de 3 B.
- Despliegue: vLLM es la opcion documentada y recomendada (`--trust-remote-code`, `--dtype bfloat16`, `--kv-cache-dtype auto`). No se documenta soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Advertencia critica de despliegue: no usar `--kv-cache-dtype fp8` ni formatos de baja precision para el KV cache; el modelo devuelve respuestas vacias.
- Throughput y latencia: no disponibles de forma numerica; la configuracion recomendada usa `--max-num-seqs 128`, `--gpu-memory-utilization 0.90`, prefix caching y chunked prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| dots.mocr-NVFP4 (este) | ~3,04 B | 32.768 | MIT | Cuantizado 4 bits, especializado en OCR |
| dots.mocr (base) | ~3,04 B | no disponible | MIT | Precision completa, referencia de calidad |
| Modelos OCR multimodales genericos | no disponible | no disponible | variable | No se dispone de datos comparativos en la informacion |

No se dispone de datos de benchmarks de alternativas comparables en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La cuantizacion NVFP4 puede introducir degradacion respecto al modelo base; no se publican metricas de la version cuantizada frente a la original.
- El KV cache debe mantenerse en `auto` o `bfloat16`; el uso de fp8 provoca salidas vacias, una restriccion operativa importante en produccion.
- Requiere `--trust-remote-code` por el uso de `custom_code`, lo que implica ejecutar codigo del repositorio y eleva el riesgo de seguridad.
- Cobertura idiomatica declarada limitada a cinco idiomas (en, zh, hi, ta, te); el resto de idiomas indicos solo aparecen en la calibracion, no como soporte oficial.
- Riesgo de alucinacion en documentos con baja calidad de imagen, manuscritos o layouts atipicos; no se documentan tasas de error especificas.
- Modelo especializado en OCR y parseo documental; no es un modelo de razonamiento general ni se documenta soporte de tool calling.
- Licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base dots-studio/dots.mocr de forma independiente.
- El repositorio tiene pocas descargas (128) y un solo like, lo que sugiere validacion comunitaria limitada.

## Enlaces

- Modelo cuantizado: https://huggingface.co/Vishva007/dots.mocr-NVFP4
- Modelo base: https://huggingface.co/dots-studio/dots.mocr
- Intel AutoRound: https://github.com/intel/auto-round
- Dataset de calibracion OCR: https://huggingface.co/datasets/allenai/olmOCR-mix-1025
- Dataset de calibracion indico: https://huggingface.co/datasets/CohereForAI/aya_dataset
- RunPod (referido del autor): https://runpod.io?ref=iabrlp7z
