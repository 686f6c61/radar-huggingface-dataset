# ytfsic/Qwen3.5-4B-Hindsight-Unified-v1

## Resumen

Qwen3.5-4B-Hindsight-Unified-v1 es un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario ytfsic. Está diseñado específicamente para actuar como motor generativo único dentro del pipeline de memoria de agentes Hindsight (vectorize-io/hindsight), sustituyendo a varios LLM pesados por un solo modelo compacto de 4B parámetros. Cubre tareas de Retain (extracción de hechos y entidades con etiquetas de entidad), consolidación, deduplicación, actualización y retracción de modelos mentales, y enrutamiento/tool calls de Reflect, con salida JSON estricta y soporte bilingüe inglés-portugués.

El modelo emplea una arquitectura híbrida Gated DeltaNet (atención lineal con estado recurrente SSM/DeltaNet combinada con atención), etiquetada como qwen3_5_text en transformers. Con 4.205.751.296 parámetros totales y pesos en BF16 (7,83 GiB), está pensado para despliegue local en GPUs de 16 GB o superiores mediante vLLM o SGLang, o en formatos cuantizados (GGUF, MLX) para hardware más modesto. La licencia Apache-2.0 facilita su uso comercial.

Su relevancia actual radica en la tendencia a la memoria persistente de agentes: en lugar de encadenar varios LLM grandes para tareas de extracción y consolidación de memoria, este modelo unifica todas las llamadas generativas en un único 4B ejecutable en local, reduciendo coste y latencia. La colección incluye variantes GGUF (imatrix, DeltaNet-safe), MLX 8-bit y MLX 6-bit mixto para distintos presupuestos de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet (atención lineal + estado recurrente SSM/DeltaNet), tipo qwen3_5_text |
| Parámetros totales | 4.205.751.296 (4B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 49.152 tokens (configurado en los ejemplos de despliegue con `--max-model-len`/`--context-length`) |
| Tipos de cuantización | BF16 (pesos completos); variantes publicadas: GGUF (UD-Q5_K_XL, UD-Q4_K_XL, Q8_0-H, rango 2,71–4,18 GiB), MLX 8-bit (4,17 GiB), MLX 6-bit mixto (3,60 GiB) |
| Idiomas soportados | Inglés (en), portugués (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX en repositorios separados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer híbrido que combina capas de atención con Gated DeltaNet, un mecanismo de atención lineal con estado recurrente. La model card menciona explícitamente 48 puertas DeltaNet `in_proj_{a,b}` que en la variante MLX se mantienen en BF16 para preservar calidad, lo que confirma la presencia de este componente híbrido. El ajuste fino se orienta a tareas estructuradas de memoria de agentes: extracción de hechos atómicos y entidades, consolidación, deduplicación y actualizaciones de modelos mentales, todas con salida JSON estricta.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card detalla invariantes de servicio relevantes: mantener el estado recurrente SSM/DeltaNet en `float32` (en vLLM con `--mamba-cache-dtype float32`, ya que `auto` usa `bfloat16` por defecto; SGLang lo hace por defecto) y desactivar el modo de razonamiento (`enable_thinking=False`). También recomienda penalizaciones de muestreo neutras (`temperature=0.0`, `repeat_penalty=1.0`, `presence_penalty=0.0`, `frequency_penalty=0.0`) para las tareas de extracción estructurada.

## Capacidades

- Extracción de hechos atómicos y entidades con etiquetas de entidad (`ENTITY LABELS`) en formato JSON estricto.
- Consolidación y deduplicación de memoria de agentes.
- Actualización y retracción de modelos mentales (mental models).
- Enrutamiento de Reflect y emisión de tool calls / function calling.
- Generación de texto estructurado con salida JSON validable.
- Soporte bilingüe inglés-portugués.
- Modo de razonamiento configurable (desactivable mediante `enable_thinking=False`).
- Compatible con servidores OpenAI-compatible (vLLM, SGLang, vllm-mlx).
- Integración directa con el pipeline Hindsight mediante variables de entorno `HINDSIGHT_API_LLM_*`.

## Casos de uso

- Memoria de agentes en producción: el modelo gestiona las llamadas generativas de Retain (extracción de hechos y entidades) dentro de Hindsight, sustituyendo a LLM pesados por un único 4B local con salida JSON estricta.
- Consolidación de memoria a largo plazo: procesa y fusiona recuerdos acumulados, deduplicando entradas y actualizando modelos mentales con contexto de hasta 49.152 tokens.
- Enrutamiento de consultas Reflect: decide qué herramienta o flujo invocar en consultas de reflexión del agente, emitiendo tool calls compatibles con servidores OpenAI.
- Extracción estructurada de entidades en pipelines de datos: convierte texto libre en JSON con entidades etiquetadas, útil para ingesta documental o CRM automatizado.
- Despliegue local con privacidad de datos: al ejecutarse en vLLM/SGLang sobre GPU de 16 GB o en GGUF/MLX en hardware de consumo, permite procesar memoria sensible sin enviar datos a la nube.
- Routing híbrido de coste: la configuración por operación de Hindsight permite ejecutar Retain y consolidación rutinaria en este 4B local y derivar solo las consultas Reflect pesadas a un modelo mayor.
- Experimentación e investigación en memoria de agentes: su licencia Apache-2.0 y su tamaño compacto permiten reajustarlo o cuantizarlo para estudiar pipelines de memoria sin infraestructura grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 7,83 GiB de pesos más estado recurrente y caché KV; se recomienda GPU de 16 GB o superior para vLLM/SGLang con contexto largo.
- GPU recomendadas: A100, H100 y GPUs CUDA de 16+ GB para BF16; RTX 4090 (24 GB) es adecuada para BF16 y para cuantizaciones con contexto amplio.
- En GPU de consumo: la variante GGUF `UD-Q5_K_XL` encaja en 8 GB o más; `UD-Q4_K_XL` en 6 GB o 64K de contexto en 8 GB; `Q8_0-H` requiere 12 GB o más (o Mac con Metal).
- Apple Silicon: MLX 8-bit (4,17 GiB) para Mac de 16–24 GB o más; MLX 6-bit mixto (3,60 GiB) para Mac de 16 GB con menos RAM; requiere `mlx-lm >= 0.32.2` o `vllm-mlx`.
- Opciones de despliegue: vLLM (`--mamba-cache-dtype float32`), SGLang (estado recurrente en float32 por defecto), Transformers, llama.cpp, Ollama, LM Studio, vllm-mlx y mlx-lm.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Hindsight-Unified-v1 | 4B | 49.152 | Apache-2.0 | Memoria de agentes, JSON estricto, EN/PT | HF (BF16, GGUF, MLX) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | no disponible | Modelo generalista | HF |
| Modelos LLM pesados usados en Hindsight | no disponible | no disponible | no disponible | Tareas generativas de memoria | Según proveedor |

La comparativa con alternativas de la misma categoría (modelos especializados en memoria de agentes) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo está ajustado para tareas concretas de memoria de agentes y salida JSON; su rendimiento en generación abierta generalista puede ser inferior al del modelo base.
- Solo soporta inglés y portugués de forma declarada; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación en la extracción de hechos: al generar JSON estructurado puede inventar entidades o relaciones si el texto de entrada es ambiguo.
- Requiere respetar los invariantes de servicio (estado DeltaNet en float32 y penalizaciones neutras); ignorarlos puede degradar la calidad de salida.
- El modo de razonamiento debe desactivarse (`enable_thinking=False`) para las tareas previstas; no se documenta su comportamiento con razonamiento activado.
- Licencia Apache-2.0 permite uso comercial, pero no se detallan garantías ni responsabilidades del autor.
- No se han publicado benchmarks ni evaluaciones independientes en la información disponible, por lo que la calidad real frente a alternativas no está cuantificada.
- El repositorio tiene 0 likes y 1021 descargas, lo que indica adopción temprana y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Colección Hindsight Unified v1: https://huggingface.co/collections/ytfsic/hindsight-unified-v1-local-memory-models-qwen35-4b-6b133eb81bdcb8bbbf1a44cc
- Variante GGUF: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-GGUF
- Variante MLX 8-bit: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-8bit
- Variante MLX 6-bit mixto: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-6bit-mixed
- Repositorio Hindsight: https://github.com/vectorize-io/hindsight
- Modelo de embeddings Hindsight: https://huggingface.co/hindsight-ai/hs-embed-1
- Modelo de reranking Hindsight: https://huggingface.co/hindsight-ai/hs-rerank-1
