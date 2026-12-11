# Xylolabs/Nanbeige4.3-3B-MLX-8bit

## Resumen

Nanbeige4.3-3B-MLX-8bit es una compilación cuantizada a 8 bits para MLX (el framework de Apple para silicio propio) del modelo Nanbeige4.3-3B, desarrollado por Nanbeige y empaquetado por Xylolabs. El modelo base es un transformer compacto de tipo "Looped Transformer" con 3B de parámetros no-embedding (4.169.800.704 parámetros totales según safetensors) orientado a tareas agénticas: uso de herramientas, coding, trabajo de oficina profesional, investigación profunda y razonamiento. Su relevancia radica en que, según el autor, supera a todas las baselines de ≤4B y lidera modelos de 9B–15B en tareas agénticas, manteniendo un modo "Non-Thinking" rápido para flujos locales.

Esta versión concreta es una cuantización afín MLX de 8 bits (8.441 bits por peso de media) construida a partir de un inicializador de 8 bits y refinada con Full-Hessian block OBS y reconstrucción por bloques. El autor reporta una KL media de 0.005864 en tres textos y una pérdida de 0 de las 30 respuestas que el modelo en BF16 acierta, lo que la convierte en una opción de alta fidelidad para ejecución local en Mac con Apple Silicon.

La ficha se centra en esta build MLX 8-bit, pero incluye datos del modelo base cuando resultan relevantes para evaluar su idoneidad en producción. El repo ocupa 4.4 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped Transformer (transformer con capas recorridas dos veces por token) |
| Parámetros totales | 4.169.800.704 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8-bit afín MLX (8.441 bits/peso); existen builds 6-bit y 4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), un único `model.safetensors` de 4.399.463.360 bytes; también hay GGUF |
| Modelo base | Nanbeige/Nanbeige4.3-3B (revisión 3c941ac5) |
| Librería | mlx-lm |
| Tamaño del repo | 4.4 GB |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Looped Transformer: las 22 capas se ejecutan dos veces por token, de modo que la profundidad efectiva de cómputo es mayor que la de un transformer de 3B convencional. Esta particularidad condiciona la cuantización: el autor de la build MLX indica que las Hessianas cubren ambas pasadas por las 22 capas. El modelo se entrenó con On-Policy Distillation (OPD) desde Nanbeige4.3-33B, situada entre las fases de SFT y RL, combinando alineamiento denso a nivel de token con ponderación de recompensa a nivel de respuesta y centrando la curación de datos en turnos críticos y propensos a error donde el profesor destaca y el alumno aún falla.

La build MLX 8-bit usa cuantización afín con distintos tamaños de grupo según la parte: atención en 8-bit g32 y g64, MLP mayoritariamente en 8-bit g128 (con 4 tensores en g32), embedding en 8-bit g128 y LM head en 8-bit g32. El refinamiento se hizo con Full-Hessian block OBS y reconstrucción por bloques. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni detalles de RLHF/DPO más allá de la mención a OPD y RL.

## Capacidades

- Generación de texto y razonamiento, con modo "Thinking" (etiquetas think) y modo "Non-Thinking" rápido para flujos locales.
- Coding: el modelo base está orientado a tareas de programación y se evalúa en ese dominio.
- Uso de herramientas (tool use / function calling) como capacidad central del modelo.
- Trabajo de oficina profesional (documentos, hojas de cálculo, tareas administrativas).
- Investigación profunda (deep research) y razonamiento multi-paso.
- Comportamiento agéntico generalizable a distintos "agent harnesses" según el autor.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de coding en local: el modelo soporta tool use y está orientado a programación, por lo que puede integrarse en editores o CLIs que ejecuten funciones y consulten repositorios en un Mac con Apple Silicon.
- Automatización de tareas de oficina: generación y edición de documentos, resúmenes de correos y hojas de cálculo, aprovechando el modo Non-Thinking para respuestas rápidas en flujos interactivos.
- Agentes de investigación profunda: pipelines multi-paso que combinan búsqueda, lectura de fuentes y síntesis, con razonamiento extendido en modo Thinking.
- Atención al cliente automatizada en local: conversaciones multi-turno con tool calling para consultar pedidos o bases de datos, sin enviar datos a la nube (relevante por privacidad).
- Prototipado de agentes en estaciones de trabajo Mac: al ser una build MLX 8-bit de 4.4 GB, permite iterar sobre harnesses agénticos sin GPU dedicada.
- Evaluación de cuantizaciones: útil para comparar fidelidad 8-bit frente a 6-bit y 4-bit del mismo autor en tareas de razonamiento con etiquetas think.
- Despliegue en entornos con requisitos de licencia permisiva: Apache 2.0 facilita su incorporación en productos comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor de la build MLX sí publica métricas de fidelidad de cuantización frente a BF16:

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL media | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 8-bit | 4.40 GB | 0.008645 | 97.07% | 0.002017 | 97.74% | 0.006929 | 97.12% | 0.005864 | 25/33 + 6/7 |
| MLX 6-bit | 3.39 GB | 0.027166 | 94.32% | 0.012319 | 96.18% | 0.030699 | 93.68% | 0.023394 | 24/33 + 5/7 |
| MLX 4-bit | 2.49 GB | 0.178019 | 84.17% | 0.106447 | 87.32% | 0.204412 | 82.04% | 0.162959 | 26/33 + 6/7 |

Medido contra el mismo checkpoint en BF16 bajo CUDA MLX (mlx 0.32.5, mlx-lm 0.32.2), con 33 prompts normales y 7 de razonamiento con thinking activado, decodificación greedy.

## Requisitos de hardware

- VRAM/unified memory estimada: ~4.4 GB de pesos en 8-bit; con overhead de MLX y caché KV, prever al menos 6–8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) por ser build MLX; no está pensada para CUDA ni ROCm.
- Cabe en consumer GPU: sí en Mac con 8 GB o más de memoria unificada; en GPUs NVIDIA habría que usar la build GGUF o los pesos originales.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), con builds alternativas GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-MLX-8bit | 4.17B totales (3B no-embedding) | no disponible | Apache 2.0 | MLX, GGUF | Build cuantizada; foco agéntico |
| Nanbeige4.3-3B (base) | 4.17B totales | no disponible | Apache 2.0 | safetensors BF16 | Referencia de fidelidad |
| Nanbeige4.3-33B | 33B (aprox.) | no disponible | no disponible | safetensors | Modelo profesor de la destilación |
| Nanbeige4.2-3B | 3B (aprox.) | no disponible | no disponible | safetensors | Generación anterior del base |

No se dispone de datos de benchmarks comparativos con modelos de otras familias (p. ej. Qwen o Llama de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- Solo ejecutable en Apple Silicon vía MLX; no es portable a CUDA sin reconvertir o usar la build GGUF.
- La cuantización 8-bit introduce una KL media de 0.005864 frente a BF16; aunque el autor reporta 0 respuestas perdidas en su set, no es matemáticamente idéntica al modelo original.
- Riesgo de alucinación inherente a modelos de 3B, especialmente en tareas de investigación profunda o datos factuales.
- Idiomas soportados no documentados; el rendimiento en castellano no está verificado.
- Longitud de contexto no disponible; conviene validarla empíricamente antes de usarla en conversaciones largas.
- El modelo base se entrenó con OPD desde un profesor de 33B; puede heredar sesgos y errores del profesor.
- Aunque la licencia es Apache 2.0, conviene revisar `LICENSE` y `NOTICE` del repo por las modificaciones de Xylolabs.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: poca validación comunitaria.

## Enlaces

- Hugging Face (build MLX 8-bit): https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Build MLX 6-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Build MLX 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Build GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Generación anterior: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Organización Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organización Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub de Nanbeige: https://github.com/Nanbeige/
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Discord de Nanbeige: https://discord.gg/H6pNjbt8Ad
