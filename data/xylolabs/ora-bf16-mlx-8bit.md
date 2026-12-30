# Xylolabs/Ora-BF16-MLX-8bit

## Resumen

Ora-BF16-MLX-8bit es una cuantizacion en 8 bits (afina, `group_size=64`) del modelo Amazon-FAR/Ora-BF16, realizada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria MLX. El modelo subyacente, Ora, es un vision-language-action (VLA) de 9B parametros basado en Qwen3.5-9B que combina razonamiento en lenguaje natural con el control de dos brazos roboticos a 30 Hz. Resuelve el problema de unificar percepcion visual, razonamiento textual y generacion de acciones motoras en un unico modelo, algo relevante para investigacion en robotica y despliegue en hardware de consumo.

La cuantizacion reduce el peso de los tensores del modelo a 10.460 GB (frente a los aproximadamente 18 GB del BF16 de referencia), manteniendo sin modificar los 333 tensores del codificador visual y los ficheros del tokenizador de acciones. Segun la model card, la fidelidad respecto al modelo BF16 es alta: KL media de 0.000518 y 98.64% de acuerdo Top-1, lo que permite ejecutar un VLA de 9B en portatiles y equipos Apple Silicon con memoria unificada moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en transformer Qwen3.5-9B |
| Parametros totales | 9B (segun model card del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (afina, group_size=64); el autor ofrece tambien 6-bit, 4-bit, 3-bit y GGUF, NVFP4 del mismo base |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 10.6 GB de repositorio |

## Arquitectura y entrenamiento

Ora es un modelo de 9B parametros que sigue el paradigma vision-language-action: recibe imagenes de camara y texto, razona en palabras y emite tokens de accion que controlan dos brazos roboticos a 30 Hz. Incluye un codificador visual (333 tensores, mantenidos sin cuantizar en esta version), un procesador de camara y tokenizadores especificos para texto y acciones. El modelo base es Qwen3.5-9B, exportado en BF16 sin cuantizacion por el equipo de Amazon FAR.

Esta ficha corresponde a la cuantizacion realizada por Xylolabs: cuantizacion afina de 8 bits con `group_size=64` aplicada a los pesos del transformer en formulacion MLX, preservando el codificador visual y los ficheros del tokenizador de acciones. No se han publicado datos sobre el dataset de entrenamiento, numero de tokens, composicion o tecnicas de alineacion (RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Razonamiento en lenguaje natural y generacion de acciones motoras para dos brazos roboticos a 30 Hz.
- Procesamiento de entrada visual mediante procesador de camara y codificador visual.
- Tokenizacion especifica de acciones para el control de robots.
- Uso conversacional (etiqueta `conversational`).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Control de brazos roboticos en laboratorio: el modelo recibe imagenes de camara y emite acciones a 30 Hz, integrandose en bucles de control de robots de investigacion.
- Evaluacion de politicas VLA en Apple Silicon: desarrolladores que quieran probar Ora en Mac con MLX sin acceso a GPU NVIDIA pueden cargar esta variante de 8 bits con 10.460 GB de pesos.
- Prototipado de aplicaciones de robotica domestica: el modelo combina descripcion de escena y generacion de acciones, adecuado para demos en las que se pide al robot actuar tras una instruccion en lenguaje natural.
- Investigacion academica en vision-language-action: el bajo nivel de distorsion de la cuantizacion (KL media 0.000518, Top-1 98.64%) permite usar la variante 8-bit como aproximacion practica del BF16 en estudios comparativos.
- Despliegue embebido con memoria unificada: en portatiles Apple Silicon permite ejecutar un VLA de 9B, algo inviable en BF16 en hardware de consumo de 16 GB.
- Generacion de codigo para integracion con `mlx-vlm`: el quickstart del modelo facilita pipelines automatizados con agentes de codigo para levantar demos de inferencia image-text-to-text.

## Benchmarks y rendimiento

Resultados de la cuantizacion frente al modelo BF16 de referencia (KL medida sobre WikiText-2, chat y conjunto held-out; Ventanas de 512 tokens):

| Variante | Bits | Grupo | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8 | 64 | 10.460 GB | 0.000582 | 0.000499 | 0.000474 | 0.000518 | 98.64% |
| Xylolabs MLX 6-bit | 6 | 64 | 8.214 GB | 0.003531 | 0.003115 | 0.003082 | 0.003243 | 97.06% |
| Xylolabs MLX 4-bit | 4 | 64 | 5.968 GB | 0.044688 | 0.040213 | 0.035504 | 0.040135 | 89.75% |
| Xylolabs MLX 3-bit | 3 | 64 | 4.845 GB | 0.173720 | 0.162653 | 0.151198 | 0.162524 | 80.76% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, tareas de robotica) en la informacion disponible.

## Requisitos de hardware

- Pesos del modelo en 8-bit MLX: 10.460 GB (repositorio de 10.6 GB). VRAM/memoria unificada adicional para el codificador visual, tokenizadores y activaciones de inferencia: no disponible.
- Plataforma objetivo: Apple Silicon (etiqueta `apple-silicon`, libreria MLX). No es ejecutable con cuantizacion MLX en GPU NVIDIA sin conversiones adicionales.
- Cabe en equipos Apple Silicon con memoria unificada de 16 GB o superior, siempre que se reserve margen para el sistema y el codificador visual.
- Opciones de despliegue: `mlx-vlm` (recomendado en la model card) mediante `python -m mlx_vlm.generate`. Otras variantes del autor: GGUF (para llama.cpp/Ollama) y NVFP4 (para NVIDIA con aceleracion FP4).
- Latencia y throughput: no disponibles en la informacion proporcionada; solo se indica una frecuencia de control de 30 Hz para la politica de robotica del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento frente a BF16 | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Xylolabs MLX 8-bit (esta ficha) | 9B | no disponible | Mean KL 0.000518, Top-1 98.64% | Apache 2.0 | MLX, Apple Silicon |
| Xylolabs MLX 6-bit | 9B | no disponible | Mean KL 0.003243, Top-1 97.06% | Apache 2.0 | MLX, Apple Silicon |
| Xylolabs MLX 4-bit | 9B | no disponible | Mean KL 0.040135, Top-1 89.75% | Apache 2.0 | MLX, Apple Silicon |
| Xylolabs MLX 3-bit | 9B | no disponible | Mean KL 0.162524, Top-1 80.76% | Apache 2.0 | MLX, Apple Silicon |
| GGUF (mismo base) | 9B | no disponible | no disponible | Apache 2.0 | llama.cpp / Ollama |
| NVFP4 (mismo base) | 9B | no disponible | no disponible | Apache 2.0 | GPU NVIDIA |

La variante 8-bit ofrece la mayor fidelidad de la familia MLX a costa de un tamano de 10.460 GB; la 4-bit reduce a 5.968 GB con degradacion notable (Top-1 89.75%).

## Limitaciones y advertencias

- Destinado a Apple Silicon: la cuantizacion MLX no es directamente portable a runtimes CUDA sin usar las variantes GGUF o NVFP4 del mismo autor.
- El modelo base es de robotica (VLA); su uso fuera de tareas de vision-accion robótica puede degradar el rendimiento respecto a un LLM generalista.
- Sesgos conocidos: no disponibles en la informacion.
- Riesgo de alucinacion: no cuantificado; al tratarse de un modelo basado en Qwen3.5-9B, aplica el riesgo habitual de los LLM, amplificado en tareas de accion motora por la necesidad de fidelidad espacial.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero NOTICE y los terminos del modelo base (Amazon-FAR/Ora-BF16) por si hubiera restricciones adicionales.
- El changelog indica un arreglo el 2026-12-22 en los nombres de los tensores de vision de los shards 2 y 3; si se descargo antes de esa fecha, hay que volver a descargar los pesos.
- No se han publicado datos sobre el dataset de entrenamiento ni sobre el rendimiento en tareas roboticas especificas.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/Ora-BF16-MLX-8bit
- Modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16
- Repositorio upstream: https://github.com/amazon-far/Ora
- Web del proyecto: https://ora-omni.github.io
- Coleccion de checkpoints: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Variantes MLX: 6-bit https://huggingface.co/Xylolabs/Ora-BF16-MLX-6bit · 4-bit https://huggingface.co/Xylolabs/Ora-BF16-MLX-4bit · 3-bit https://huggingface.co/Xylolabs/Ora-BF16-MLX-3bit
- Otros formatos: GGUF https://huggingface.co/Xylolabs/Ora-BF16-GGUF · NVFP4 https://huggingface.co/Xylolabs/Ora-BF16-NVFP4
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/ora-bf16-mlx-8bit/
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo de referencia Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
