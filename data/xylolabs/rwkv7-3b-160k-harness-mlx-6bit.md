# Xylolabs/RWKV7-3B-160k-harness-MLX-6bit

## Resumen

RWKV7-3B-160k-harness-MLX-6bit es una cuantizacion en 6 bits de los pesos de `rwkv-org/RWKV7-3B-160k-harness` en formato MLX, publicada por Xylolabs para su uso con `mlx-lm` en hardware Apple Silicon. El modelo base es RWKV-7 2.9B Agentic, un modelo de chat, razonamiento, codigo y uso de herramientas construido sobre `rwkv7-g1m-2.9b` que emplea una arquitectura RNN lineal (RWKV7ForCausalLM) en lugar de transformers clasicos.

La relevancia de este artefacto es doble: por un lado, RWKV-7 mantiene una huella de memoria constante O(1) sin KV cache, lo que permite inferencia de contexto largo con coste de memoria fijo; por otro, la cuantizacion permite ejecutar un modelo de 2.9B parametros en un Mac con 2.7 GB de pesos, manteniendo una fidelidad del 98.4% en top-1 frente a los pesos BF16.

El modelo soporta control de esfuerzo de razonamiento en cuatro niveles (`off`, `low`, `medium`, `high`) mediante etiquetas think, asi como tool calling multi-turno con formatos `<tool_call>` y `<tool_response>`, en ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (RNN lineal, `RWKV7ForCausalLM`) con atencion libre de KV |
| Parametros totales | 2.9B (32 capas, `hidden_size=2560`, `num_heads=40`, `vocab_size=65536`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 160k tokens (segun nombre del modelo base; el modelo card indica que la fidelidad se mantiene hasta 64k) |
| Tipos de cuantizacion | 6 bits (variantes 4-bit y 8-bit disponibles en repositorios hermanos) |
| Idiomas soportados | Ingles (`en`), chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), `library_name: mlx` |

## Arquitectura y entrenamiento

RWKV-7 es una RNN lineal que sustituye el mecanismo de atencion cuadratico por una recurrencia con estado constante. En esta implementacion (Clase `RWKV7ForCausalLM`, 32 capas, dimension oculta 2560, 40 cabezas y vocabulario de 65536 tokens) el modelo mantiene una huella de memoria O(1) independiente de la longitud de la secuencia, lo que elimina la necesidad de KV cache y reduce el consumo de memoria en inferencia de contexto largo. El modelo base es `rwkv7-g1m-2.9b`, del cual deriva la variante "harness" orientada a uso agentico.

El modelo ha sido entrenado para soportar razonamiento controlable en cuatro niveles (`off`, `low`, `medium`, `high`) mediante etiquetas think en la plantilla de chat (`chat_template.jinja`), y para compatibilidad con harnesses multi-turno tipo OpenAI (`dsh`, `pi`), incluyendo fusion automatica de mensajes `user` consecutivos y bloques `<tool_call>`/`<tool_response>`. No se ha publicado informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion a 6 bits se ha realizado sobre los pesos BF16 mediante el flujo MLX de Xylolabs, midiendo divergencia KL frente a BF16 en generacion propia, WikiText-2 y un conjunto held-out.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Control de esfuerzo de razonamiento en cuatro niveles (`off`, `low`, `medium`, `high`) mediante etiquetas think.
- Generacion de codigo, incluyendo tareas de reparacion y edicion segun los harnesses agenticos evaluados.
- Resolucion de problemas matematicos (GSM8K, MATH-500).
- Tool calling y function calling multi-turno con formato `<tool_call>`/`<tool_response>`, compatible con harnesses `pi`, `dsh` y OpenAI-like.
- Soporte de agentes con preservacion de razonamiento entre turnos y fusion automatica de mensajes `user` consecutivos.
- Multilingue: ingles y chino.
- Inferencia de contexto largo con memoria constante O(1) sin KV cache.

## Casos de uso

- Ejecucion local en Apple Silicon: el formato MLX permite cargar los pesos en 2.7 GB con `mlx-lm`, siendo adecuado para inferencia personal en Mac con GPU integrada sin GPU dedicada.
- Agentes de codigo en tareas de lectura y edicion de ficheros: los harnesses `pi` y `dsh` alcanzan un `avg@32` del 84.77% en tareas de lectura de bugs, escritura de tests y edicion, lo que hace viable su integracion en flujos locales de asistencia a la programacion.
- Atencion al cliente en ingles o chino con contexto largo: la ventana de 160k tokens (fidelidad mantenida hasta 64k) y la memoria O(1) permiten gestionar conversaciones extendidas o documentacion extensa sin crecimiento del coste de memoria.
- Asistentes con niveles de razonamiento ajustables: usar `reasoning_effort=off` para respuestas directas de baja latencia en produccion, y `medium`/`high` para problemas matematicos o de razonamiento complejo.
- Clasificacion y extraccion de informacion en documentos largos: la combinacion de contexto largo y cuantizacion 6-bit permite procesar informes largos en un unico pase con huella de memoria fija.
- Despliegue en pipelines de prueba offline: la fidelidad del 98.4% top-1 frente a BF16 permite usar la cuantizacion 6-bit como sustituto en evaluaciones de regresion sin necesidad de GPUs de datacenter.
- Chat multi-turno con herramientas en idioma chino o ingles: el modelo suporta tool calling multi-turno con formatos compatibles, apropiado para automatizacion interna de tareas.

## Benchmarks y rendimiento

El modelo card reporta evaluaciones del modelo base bajo `temperature=0.8, top_p=0.95`. Los suites estaticos usan `avg@3` (media ± desviacion tipica); los harnesses agenticos `pi` y `dsh` usan `avg@32` (8 tareas × 32 ejecuciones):

| Benchmark | `low` | `medium` |
|---|---:|---:|
| GSM8K | 76.27% ± 0.72% | 78.06% ± 1.07% |
| MATH-500 | 62.20% ± 1.31% | 63.20% ± 1.11% |
| HumanEval (`pass@1`) | 55.89% ± 2.54% | 64.02% ± 0.61% |
| BFCL-13 (Static) | 70.92% ± 0.50% | 69.72% ± 0.80% |
| BFCL Agentic (Memory) | 20.43% | — |
| BFCL Multi-Turn | 6.75% | — |
| `pi + dsh` Overall (`avg@32`) | 84.77% (217/256) | 84.38% (216/256) |
| `pi` (4 tareas) | 91.41% | 91.41% |
| `dsh` (4 tareas) | 78.12% | 77.34% |

Desglose por tarea de los harnesses agenticos (`avg@32`):

| Harness | Tarea | `low` | `medium` |
|---|---|---:|---:|
| `pi` | `t1_read_bug` | 100.0% (32/32) | 100.0% (32/32) |
| `pi` | `t2_write_test` | 84.4% (27/32) | 90.6% (29/32) |
| `pi` | `t3_edit_fix` | 81.2% (26/32) | 75.0% (24/32) |
| `pi` | `t4_no_tool` | 100.0% (32/32) | 100.0% (32/32) |
| `dsh` | `t1_read_bug` | 96.9% (31/32) | 96.9% (31/32) |
| `dsh` | `t2_write_test` | 56.2% (18/32) | 53.1% (17/32) |
| `dsh` | `t3_edit_fix` | 59.4% (19/32) | 62.5% (20/32) |
| `dsh` | `t4_no_tool` | 100.0% (32/32) | 96.9% (31/32) |

Metricas de cuantizacion reportadas por Xylolabs (medidas en H200 con `mlx-lm`, frente a BF16):

| Cuantizacion | Tamano | KL (respuestas propias) | KL (WikiText-2) | KL (held-out) | Top-1 |
|---|---:|---:|---:|---:|---:|
| 8-bit | 3.25 GB | 0.0001 | 0.0002 | 0.0003 | 99.3% |
| 6-bit (este repo) | 2.72 GB | 0.0008 | 0.0013 | 0.0013 | 98.4% |
| 4-bit | 2.06 GB | 0.0139 | 0.0257 | 0.0237 | 93.6% |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: ~2.72 GB de pesos en 6 bits (mas overhead de runtime MLX). La arquitectura RWKV-7 no requiere KV cache, por lo que la memoria no crece con la longitud del contexto.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con suficiente memoria unificada. Los pesos caben en cualquier Mac con >= 8 GB de RAM unificada, aunque se recomienda >= 16 GB para margen de trabajo.
- GPU de datacenter: la evaluacion de la cuantizacion se realizo en H200 con `mlx-lm`; el modelo esta pensado sobre todo para Apple Silicon, aunque el modelo base BF16 se puede ejecutar en GPUs convencionales con RunKit/RWKV estandar.
- Cabe en consumer GPU: si, en Apple Silicon consumer (Mac con memoria unificada). En GPU NVIDIA consumer no aplica el formato MLX directamente.
- Opciones de despliegue: `mlx-lm` (formato nativo del repo); para otras plataformas, conviene convertir o usar el modelo base BF16 `rwkv-org/RWKV7-3B-160k-harness` con runtimes RWKV (por ejemplo, `rwkv.cpp` o `ai00`), aunque esos runners no estan referenciados en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada. La arquitectura O(1) sin KV cache implica un coste por token fijo independiente de la longitud de secuencia, pero no se publican cifras de tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| `Xylolabs/RWKV7-3B-160k-harness-MLX-6bit` | 2.9B (6-bit) | 160k | Apache 2.0 | Hugging Face, MLX |
| `Xylolabs/RWKV7-3B-160k-harness-MLX-4bit` | 2.9B (4-bit) | 160k | Apache 2.0 | Hugging Face, MLX |
| `Xylolabs/RWKV7-3B-160k-harness-MLX-8bit` | 2.9B (8-bit) | 160k | Apache 2.0 | Hugging Face, MLX |
| `rwkv-org/RWKV7-3B-160k-harness` (BF16) | 2.9B | 160k | Apache 2.0 | Hugging Face |

Dentro de la familia, la 6-bit ofrece un equilibrio entre tamano (2.72 GB) y fidelidad (98.4% top-1): la 4-bit ahorra 0.66 GB a costa de caer al 93.6% top-1 y un KL ~20x mayor; la 8-bit mejora la fidelidad al 99.3% con 0.53 GB extra. Frente a modelos transformers de ~3B con contexto 128k, RWKV-7 destaca por memoria O(1) sin KV cache, aunque no se dispone de comparaciones directas publicadas con esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles y chino; el resto de idiomas no estan soportados oficialmente.
- Sesgos conocidos: no se documentan sesgos especificos en la model card.
- Riesgo de alucinacion: inherente a modelos de 2.9B; el rendimiento en BFCL Multi-Turn (6.75%) y BFCL Agentic Memory (20.43%) es bajo en tareas agenticas con estado, por lo que no se recomienda para flujos que dependan de memoria persistente entre turnos o tool calling con muchos turnos.
- La cuantizacion 6-bit introduce una divergencia media KL de 0.0013; degradaciones notables pueden aparecer en casos borde.
- El repo usa codigo remoto (`--trust-remote-code`) para cargar el tokenizer `hf_rwkv_tokenizer.py` de `rwkv-org`; requiere confiar en ese codigo.
- La evaluacion agentica se apoya en un `avg@32` con `temperature=0.8`, por lo que la varianza entre ejecuciones es significativa (ver std en las tablas).
- El modelo card reporta fidelidad de cuantizacion mantenida hasta 64k tokens; el comportamiento por encima de ese umbral no se documenta en detalle, aunque el modelo base indica 160k.
- Aunque la licencia es Apache 2.0, la disponibilidad de uso comercial dependera del harness y del modelo base; conviene conservar el aviso y la licencia originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-6bit
- Modelo base: https://huggingface.co/rwkv-org/RWKV7-3B-160k-harness
- Variante 8-bit: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-4bit
- Benchmarks detallados: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-6bit/blob/main/BENCHMARKS.md
- Repositorio tensix-bfp-gptq (autor): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-6bit/blob/main/LICENSE
