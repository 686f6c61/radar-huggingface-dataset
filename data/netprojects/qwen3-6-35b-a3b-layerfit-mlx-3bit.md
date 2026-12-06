# netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-3bit

## Resumen

Qwen3.6-35B-A3B-LayerFit-MLX-3bit es una cuantizacion de 3 bits del modelo Qwen3.6-35B-A3B de Qwen (Alibaba Cloud), publicada por NetProjects (Paris Michalas) para su ejecucion en Apple Silicon mediante el framework MLX. Se trata de un modelo de mezcla de expertos (MoE) con 35.107.181.936 parametros totales y aproximadamente 3.000 millones de parametros activos por token, lo que permite un equilibrio entre capacidad y coste computacional en hardware de consumo.

La innovacion principal de esta build es LayerFit, una tecnica de cuantizacion de precision mixta que asigna bits de forma no uniforme por capa: mide primero la sensibilidad de cada componente (expertos enrutados, experto compartido, bloques de atencion lineal y atencion, embeddings y cabeza de salida) y distribuye un presupuesto fijo de tamano alli donde mas reduce el error. Segun el autor, esto eleva la concordancia top-1 con el modelo bf16 de referencia del 80,4% (cuantizacion uniforme de 3 bits) al 91,1%, manteniendo el mismo tamano de 15,2 GB para los pesos del modelo de lenguaje.

La relevancia actual radica en que permite ejecutar un modelo MoE multimodal de 35B parametros con ventana de contexto de 262K en Macs de 32 GB de RAM unificada, algo inviable con cuantizaciones de mayor precision. El repositorio ocupa 16,1 GB e incluye la torre de vision en bf16, por lo que soporta tareas image-text-to-text con mlx-vlm, ademas de generacion de texto con mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) con atencion lineal y atencion completa, torre de vision |
| Parametros totales | 35.107.181.936 |
| Parametros activos | ~3B por token |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 3 bits con precision mixta LayerFit (existen builds de 2, 2.5 y 4 bits del mismo autor) |
| Idiomas soportados | no disponible (la model card menciona pruebas en ingles, otros idiomas, codigo, tool calls y matematicas, sin listado oficial) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), vision tower en bf16 |

## Arquitectura y entrenamiento

El modelo base es Qwen3.6-35B-A3B, un transformer de mezcla de expertos con aproximadamente 3B parametros activos por token sobre un total de 35B. La arquitectura combina bloques de atencion lineal y atencion completa, e incluye una torre de vision para entrada image-text-to-text. El modo thinking esta activado por defecto y puede desactivarse mediante `enable_thinking: false` en los argumentos del chat template.

Esta build concreta no ha sido reentrenada: es una cuantizacion del checkpoint `Qwen/Qwen3.6-35B-A3B` (revision `345d467`). LayerFit realiza una busqueda por capa que mide la degradacion de cada componente a baja precision y asigna bits de forma no uniforme bajo un presupuesto fijo de tamano. El router y la compuerta del experto compartido se mantienen en bf16. La receta exacta esta publicada en `layerfit-recipe.json`. No se dispone de informacion sobre el dataset de entrenamiento original (numero de tokens, composicion, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable o desactivable.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con soporte de multiples imagenes por peticion.
- Razonamiento matematico: el autor reporta 18/20 en GSM8K-20 con thinking desactivado.
- Generacion de codigo y soporte de tool calls (incluidos en el conjunto de pruebas de LayerFit).
- Capacidades multilingues (probadas en ingles y otros idiomas, sin listado oficial).
- Carga en mlx-vlm (multimodal) y mlx-lm (texto) sin modificaciones.
- Compatibilidad con LM Studio segun los tags del repositorio.

## Casos de uso

- Asistente local en Mac: ejecutar un MoE de 35B con 262K de contexto en un Mac de 32 GB permite mantener conversaciones multi-turno con documentos largos sin salir del dispositivo.
- Analisis de documentos con imagenes: la torre de vision en bf16 permite extraer informacion de capturas, diagramas o PDFs escaneados junto con texto en una sola pasada.
- Generacion de codigo en local: el soporte de tool calls y el modo thinking lo hacen util para tareas de refactorizacion o generacion asistida dentro de editores que consuman una API local compatible con MLX.
- Prototipado de agentes: la ventana de 262K y el razonamiento multi-paso permiten cadenas de herramientas con historial extenso sin truncar el contexto.
- Investigacion en cuantizacion: el repositorio incluye la receta LayerFit y metricas de concordancia top-1 y KL, lo que lo convierte en un caso de estudio reproducible para evaluar precision mixta.
- Procesamiento por lotes en estaciones de trabajo Apple: con 16,1 GB en disco y carga en mlx-lm, se pueden ejecutar pipelines de clasificacion o resumen de texto en hardware de consumo sin GPU dedicada.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion (no son benchmarks oficiales de Qwen):

| Metrica | 3-bit uniforme | LayerFit 3-bit (esta build) |
|---|---|---|
| Pesos del modelo de lenguaje | 15,2 GB | 15,2 GB |
| Concordancia top-1 con bf16 | 80,4% | 91,1% |
| Error KL | 0,2258 | 0,0445 |
| GSM8K-20 (thinking off) | no disponible | 18/20 |

El arnes de evaluacion emplea 32 pasajes de 512 tokens en ingles, otros idiomas, codigo, tool calls y matematicas, comparados contra la conversion MLX bf16 del modelo base. Medido en un MacBook Pro M5 Max el 28 de noviembre de 2026. No se han publicado en la informacion disponible resultados de MMLU, HumanEval u otros benchmarks estandar para esta cuantizacion.

## Requisitos de hardware

- VRAM/RAM unificada: 16,1 GB en disco; el autor recomienda un Mac de 32 GB para esta build (24 GB en modo stretch).
- GPU: Apple Silicon exclusivamente (MLX). No es compatible con CUDA.
- Cabe en GPU de consumo Apple: si, en equipos con 32 GB o mas de memoria unificada; con 24 GB requiere cerrar aplicaciones y ajustar `iogpu.wired_limit_mb`.
- Despliegue: mlx-vlm (multimodal), mlx-lm (texto), LM Studio. No compatible con vLLM, TGI ni llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-LayerFit-MLX-3bit | 35B totales / ~3B activos | 262K | 3 bits LayerFit | Apache-2.0 | Apple Silicon (MLX) |
| Qwen3.6-35B-A3B-LayerFit-MLX-4bit | 35B totales / ~3B activos | 262K | 4 bits LayerFit | Apache-2.0 | Apple Silicon (MLX), 21,6 GB |
| Qwen3.6-35B-A3B-LayerFit-MLX-2bit | 35B totales / ~3B activos | 262K | 2 bits LayerFit | Apache-2.0 | Apple Silicon (MLX), 10,3 GB |
| Qwen/Qwen3.6-35B-A3B (bf16) | 35B totales / ~3B activos | 262K | bf16 | Apache-2.0 | GPU con VRAM suficiente |

Las builds de 2, 2.5 y 4 bits del mismo autor permiten ajustar el equilibrio entre calidad y memoria. No se dispone de datos comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion de 3 bits: aunque LayerFit reduce el error frente a la cuantizacion uniforme, la concordancia top-1 con bf16 es del 91,1%, no del 100%; puede haber degradacion en tareas sensibles a la precision.
- Exclusivo de Apple Silicon: no hay soporte CUDA, por lo que no puede desplegarse en servidores con GPU NVIDIA.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base Qwen3.6-35B-A3B.
- Riesgo de alucinacion: no cuantificado en la model card; aplicable el riesgo habitual de los modelos generativos.
- Idiomas: no hay listado oficial de idiomas soportados en esta build.
- Licencia Apache-2.0 permite uso comercial, pero el autor declara no estar afiliado a Alibaba Cloud ni al equipo de Qwen; conviene revisar LICENSE y NOTICE del repositorio.
- LayerFit es una marca registrada de NetProjects; la receta esta publicada en `layerfit-recipe.json`, pero la tecnica en si puede estar sujeta a condiciones adicionales.
- El modelo base y la fecha de creacion (noviembre de 2026) implican que las comparaciones con otros modelos deben hacerse contra la version concreta referenciada.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Build de 2 bits: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-2bit
- Build de 2.5 bits: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-2.5bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-4bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- NetProjects: https://netprojects.com
