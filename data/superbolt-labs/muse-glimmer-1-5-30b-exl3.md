# superbolt-labs/Muse-Glimmer-1.5-30B-EXL3

## Resumen

Muse-Glimmer-1.5-30B-EXL3 es una cuantización de precisión mixta EXL3-SC del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B` (Meta, licencia Apache 2.0), publicada por SuperBolt Labs. El modelo original es un transformer de arquitectura híbrida con atención global y ventana deslizante (39 capas con ventana de 2048 y 13 capas de atención global completa), con pipeline `image-text-to-text`, es decir, acepta texto e imágenes como entrada y genera texto.

La cuantización usa el formato EXL3 de ExLlamaV3 con asignación de bits guiada por sensibilidad KL por tensor (traza de sensibilidad, medición en modo `--shaped` y optimización con `--alpha 2.0`), manteniendo embeddings, `lm_head` y torre de visión en 6 bits. El repositorio ofrece cinco ramas de precisión (de 5.00 a 2.50 bits por peso), con pesos de 15,60 GiB a 8,28 GiB y una pérdida de calidad medida frente a la referencia BF16 (PPL 1,4879) que va de 0,00359 a 0,07559 nats de KLD medio.

Su relevancia práctica es que permite ejecutar un modelo de 30B con visión y contexto nativo de 1M tokens en GPU de consumo (desde 12 GiB de VRAM en la rama 2.50bpw hasta 16 GiB en la rama principal), con velocidades de decodificación medidas en RTX 5090 de 73,7 a 97,1 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención global y ventana deslizante (13 capas globales, 39 capas con ventana w=2048) |
| Parametros totales | 30B en el modelo base; 8.038.018.048 parámetros de pesos completos según metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1M tokens nativos por petición; capacidad total de KV agregada de 1,04M a 3,37M tokens según rama y GPU |
| Tipos de cuantizacion | EXL3-SC de precisión mixta: ramas 5.00bpw, 4.00bpw (main), 3.50bpw, 3.00bpw y 2.50bpw; embeddings, lm_head y torre de visión en 6 bits; KV cache en Q8_0, BF16 o Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con un esquema de atención mixto: 13 capas de atención global completa y 39 capas de atención con ventana deslizante limitada a 2048 tokens. Este diseño reduce el coste de la caché KV en contextos largos: con KV en Q8_0 el consumo es de 6,91 KiB por token (13,00 KiB/token en BF16 y 3,66 KiB/token en Q4_0), lo que permite alcanzar el millón de tokens de contexto nativo con una huella de memoria manejable.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre si hubo fases de RLHF o DPO en el modelo base. La innovación destacable de esta publicación es la cuantización: EXL3-SC asigna bits por tensor según su sensibilidad KL mediante un trazado de sensibilidad (`sc_trace`), una medición en modo `--shaped` y una optimización con `--alpha 2.0`, produciendo una frontera de calidad medida (KLD medio y coincidencia Top-1% frente a BF16) para cada nivel de bits. La rama principal (4.00bpw_sc) obtiene 0,01058 nats de KLD medio y 96,42% de coincidencia Top-1% con PPL 1,4990 frente a 1,4879 en BF16.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Comprensión de imágenes (pipeline `image-text-to-text`): descripción, razonamiento visual y respuesta a preguntas sobre imágenes.
- Razonamiento de múltiples pasos y conversaciones largas gracias a la ventana de contexto extendida.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible explícitamente en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens nativos) y adjuntar imágenes de tickets, capturas o productos, gracias a su pipeline image-text-to-text y a la caché KV reducida por la ventana deslizante.
- Análisis de documentos extensos con imágenes: informes, contratos o manuales de cientos de miles de tokens combinados con figuras y diagramas, aprovechando el contexto de 1M tokens y el bajo consumo de KV (6,91 KiB/token en Q8_0).
- Asistentes de accesibilidad visual: descripción y resumen de imágenes en tiempo real en entornos con GPU de consumo, usando la rama 2.50bpw (8,28 GiB) o 3.00bpw (9,74 GiB) en tarjetas de 12 GiB.
- Despliegue en estaciones de trabajo con una sola RTX 4090 o RTX 5090: la rama principal (12,67 GiB de pesos) cabe en 16 GiB y ofrece 83,8 tok/s de decodificación medidos en RTX 5090 a 4K de contexto.
- Procesamiento por lotes de alto rendimiento: con la rama 3.00bpw se alcanzan 93,3 tok/s en RTX 5090 y se pueden mantener hasta 3,14M tokens de KV agregados en 24 GiB, adecuado para pipelines de clasificación o extracción sobre grandes volúmenes de texto e imagen.
- Servido con vLLM o SGLang en producción: el modelo es compatible con vLLM mediante el plugin `yeasah/vllm-exl3-plugin` (NVIDIA sm_80+) y con SGLang mediante `sglang-exl3`, con KV cache en fp8, lo que facilita su integración en infraestructuras existentes.
- Investigación sobre cuantización: la publicación incluye métricas de KLD y coincidencia Top-1% por rama, útil para estudiar el compromiso calidad/memoria en cuantización de precisión mixta guiada por sensibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de calidad son métricas de fidelidad frente al modelo BF16 de referencia (PPL 1,4879, ruido de base KLD 0,00021, Top-1 99,57%):

| Rama | VRAM de pesos | PPL | KLD medio (nats) | Coincidencia Top-1% | Decodificación RTX 5090 (4K / 32K) | GPU mínima |
|---|---:|---:|---:|---:|---:|---|
| 5.00bpw | 15,60 GiB | 1,4931 | 0,00359 | 97,75% | 73,7 / 72,6 tok/s | 24-32 GiB |
| main (4.00bpw_sc) | 12,67 GiB | 1,4990 | 0,01058 | 96,42% | 83,8 / 81,0 tok/s | 16 GiB |
| 3.50bpw | 11,20 GiB | 1,5120 | 0,01925 | 95,22% | 85,2 / 83,0 tok/s | 16 GiB |
| 3.00bpw | 9,74 GiB | 1,5395 | 0,03630 | 93,61% | 93,3 / 91,4 tok/s | 12 GiB |
| 2.50bpw | 8,28 GiB | 1,6046 | 0,07559 | 90,59% | 97,1 / 93,0 tok/s | 12 GiB |

## Requisitos de hardware

- VRAM de pesos: entre 8,28 GiB (2.50bpw) y 15,60 GiB (5.00bpw); la rama principal ocupa 12,67 GiB.
- VRAM total recomendada: 12 GiB mínimo para las ramas 2.50bpw y 3.00bpw; 16 GiB para la rama principal y 3.50bpw; 24-32 GiB para 5.00bpw.
- GPU recomendadas: RTX 5090 (velocidades medidas de 73,7 a 97,1 tok/s), RTX 4090, y GPUs de datacenter como A100 y H100 (no se proporcionan medidas específicas para estas últimas).
- Cabe en GPU de consumo: sí, desde una tarjeta de 12 GiB (ramas 2.50bpw y 3.00bpw) y en 16 GiB (rama principal).
- Capacidad de KV: en Q8_0, 1,48M tokens en una RTX 5090 con la rama principal y 2,70M tokens de capacidad agregada; con 3090 (24 GiB) la rama principal ofrece 9,8G de KV (1,48M tokens).
- Opciones de despliegue: ExLlamaV3/TabbyAPI (nativo), vLLM con `yeasah/vllm-exl3-plugin` (NVIDIA sm_80+), SGLang con `sybil-solutions/trellis-serve` (`sglang-exl3`).
- Latencia y throughput: 73,7-97,1 tok/s de decodificación en RTX 5090 a 4K de contexto, y 72,6-93,0 tok/s a 32K, según la rama.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas que permitan comparar el modelo con alternativas de la misma categoría. La comparación interna entre ramas de cuantización se muestra en la tabla de benchmarks. Como referencia estructural, el modelo base es `meta-models/Muse-Glimmer-1.5-30B` (Meta, Apache 2.0), del que esta publicación es una cuantización EXL3; no se conocen otros modelos comparables con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser una cuantización, hereda los sesgos del modelo base.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación; las métricas KLD y Top-1% miden fidelidad frente a BF16, no veracidad.
- Limitaciones de contexto: el contexto nativo por petición es de 1M tokens; los totales superiores (hasta 3,37M) corresponden a capacidad agregada de KV entre flujos concurrentes, no a una única petición.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución a Meta por el modelo base y a SuperBolt Labs por la cuantización.
- Caveats para producción: el formato EXL3 requiere ExLlamaV3 o plugins específicos (vLLM con `vllm-exl3-plugin`, SGLang con `sglang-exl3`); no es compatible con llama.cpp ni Ollama. La rama 2.50bpw tiene una pérdida de calidad notable (KLD 0,07559, Top-1 90,59%) y no se recomienda para tareas sensibles.
- El repositorio ocupa 74,1 GB porque incluye todas las ramas de precisión; conviene descargar solo la revisión necesaria.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano sin evaluación propia.
- La torre de visión se mantiene en 6 bits, pero no se han publicado métricas específicas de calidad visual por rama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superbolt-labs/Muse-Glimmer-1.5-30B-EXL3
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección SuperBolt Labs Muse Glimmer 1.5 30B: https://huggingface.co/collections/superbolt-labs/muse-glimmer-15-30b-6b26c85c95e8b631cc36c6eb
- Recetas y lanzadores: https://github.com/superbolt-labs/recipes/tree/main/models/meta/muse-glimmer-1.5-30b
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
