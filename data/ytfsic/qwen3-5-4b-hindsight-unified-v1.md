# ytfsic/Qwen3.5-4B-Hindsight-Unified-v1

## Resumen

Qwen3.5-4B-Hindsight-Unified-v1 es un ajuste fino del modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario ytfsic, especializado en tareas de memoria de agentes: extraccion de hechos y entidades, consolidacion de memoria, deduplicacion, actualizacion y retraccion de modelos mentales, y enrutamiento de llamadas a herramientas para el sistema Hindsight (vectorize-io/hindsight). Su proposito es sustituir varias llamadas a LLM de gran tamano dentro de un pipeline de memoria de agentes por un unico modelo compacto de 4B que devuelve JSON estricto.

El modelo parte de una arquitectura hibrida Qwen3.5 con componentes Gated DeltaNet (SSM recurrente) y atencion, con 4.205.751.296 parametros totales en precision BF16 (7,83 GiB de pesos). Esta disenado para servir con vLLM, SGLang y Transformers, y se distribuye tambien en variantes GGUF, MLX 8-bit y MLX 6-bit para distintos presupuestos de hardware.

Es relevante ahora porque propone una via economica para pipelines de agentes con memoria persistente: en lugar de orquestar modelos grandes para cada operacion generativa, un solo 4B bilingue (ingles y portugues) con salida JSON estricta cubre Retain, Consolidation, Deduplication, Mental Models y Reflect. La licencia Apache-2.0 facilita su uso comercial, aunque el propio autor advierte en la model card de que la calidad es limitada y recomienda precaucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5 con Gated DeltaNet (SSM recurrente) y atencion |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 49.152 tokens (segun comandos de servicio recomendados) |
| Tipos de cuantizacion | BF16 (repo principal), GGUF (UD-Q5_K_XL, UD-Q4_K_XL, Q8_0-H), MLX 8-bit, MLX 6-bit mixto |
| Idiomas soportados | Ingles (en) y portugues (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX en repositorios derivados |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B, un transformer hibrido que combina capas de atencion con capas Gated DeltaNet, un mecanismo de espacio de estados recurrente. La model card menciona 48 puertas `in_proj_{a,b}` de DeltaNet que las variantes MLX conservan en BF16 para preservar calidad. El ajuste fino esta orientado a tareas de extraccion estructurada y consolidacion de memoria dentro del pipeline Hindsight, con salida en JSON estricto.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no aparecen en la informacion proporcionada. La model card insiste en dos invariantes de servicio para la parte recurrente: mantener el estado SSM/DeltaNet en float32 (en vLLM con `--mamba-cache-dtype float32`, ya que `auto` usa bfloat16) y desactivar el modo de razonamiento (`enable_thinking=False`) con penalizaciones de muestreo neutras (temperatura 0,0, repeat_penalty 1,0, presence y frequency penalty 0,0).

## Capacidades

- Extraccion de hechos atomicos y entidades con etiquetas de entidad (`ENTITY LABELS`) en formato JSON estricto.
- Consolidacion de memoria y deduplicacion de recuerdos dentro del pipeline Hindsight.
- Actualizacion y retraccion de modelos mentales (mental model updates/retractions).
- Enrutamiento de Reflect y generacion de llamadas a herramientas (tool calls) para el agente.
- Salida estructurada JSON disenada para integracion directa en APIs compatibles con OpenAI.
- Bilinguismo ingles-portugues.
- Modo de razonamiento desactivable mediante plantilla de chat (`enable_thinking=False`).
- Compatibilidad con vLLM, SGLang, Transformers, llama.cpp, Ollama, LM Studio, vllm-mlx y mlx-lm.
- No se documentan capacidades de vision, audio ni matematicas avanzadas.

## Casos de uso

- Pipeline de memoria de agentes con Hindsight: el modelo cubre las llamadas generativas de Retain (hechos, entidades y etiquetas), Consolidation, Mental Models y Reflect, sustituyendo varios LLM grandes por un unico 4B servido en local.
- Extraccion de hechos para bases de conocimiento: a partir de texto conversacional o documentos, genera JSON con hechos atomicos y entidades que se indexan directamente en un almacen de memoria.
- Consolidacion y deduplicacion de recuerdos: procesa lotes de recuerdos existentes para fusionar duplicados y resolver contradicciones antes de persistirlos.
- Enrutamiento de consultas en agentes: decide que herramienta invocar en la fase Reflect y emite la llamada estructurada correspondiente, integrable en un servidor compatible con la API de OpenAI.
- Despliegue en hardware de consumo: con las variantes GGUF (UD-Q5_K_XL para GPU de 8 GB o mas, UD-Q4_K_XL para 6 GB) o MLX en Mac de 16-24 GB, permite ejecutar el pipeline de memoria sin GPU de datacenter.
- Procesamiento bilingue ingles-portugues: util para equipos o productos dirigidos a mercados lusofonos que necesitan extraccion estructurada en ambos idiomas.
- Prototipado y evaluacion de arquitecturas de memoria: al ser Apache-2.0 y de 4B, sirve como base para experimentar con pipelines de memoria antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8 GiB solo para pesos, mas estado recurrente en float32 y cache KV; se recomienda GPU de 16 GB o mas para vLLM y SGLang.
- GPU de datacenter: A100, H100 u otras CUDA con 16 GB o mas para BF16 con vLLM o SGLang.
- GPU de consumo: variante GGUF UD-Q5_K_XL para GPU de 8 GB o mas; UD-Q4_K_XL para GPU de 6 GB o para contexto de 64K en 8 GB; Q8_0-H para GPU de 12 GB o mas o Mac con Metal.
- Apple Silicon: MLX 8-bit (4,17 GiB) para Mac de 16-24 GB o mas; MLX 6-bit mixto (3,60 GiB) para Mac de 16 GB con menos RAM.
- Opciones de despliegue: vLLM, SGLang, Transformers, llama.cpp, Ollama, LM Studio, vllm-mlx y mlx-lm (version 0.32.2 o superior).
- Invariantes de servicio: estado recurrente SSM/DeltaNet en float32, temperatura 0,0 y penalizaciones neutras; el modo de razonamiento debe desactivarse.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Hindsight-Unified-v1 | 4,2B | 49.152 | Memoria de agentes y JSON estricto | Apache-2.0 | Hugging Face (BF16, GGUF, MLX) |
| Qwen/Qwen3.5-4B (base) | 4,2B | no disponible | Proposito general | no disponible | Hugging Face |
| Modelos grandes usados en Hindsight (sustituidos) | no disponible | no disponible | Generacion general | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este ajuste y sus alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte en la model card de que los modelos son de calidad limitada y deben usarse con precaucion.
- Riesgo de alucinacion en la extraccion de hechos y entidades, especialmente con entradas ambiguas o fuera de dominio.
- Cobertura linguistica limitada a ingles y portugues; el castellano no esta declarado como idioma soportado.
- El ajuste esta especializado en tareas de memoria de agentes; su rendimiento en tareas generales de generacion puede degradarse respecto al modelo base.
- Requiere respetar los invariantes de servicio (estado recurrente en float32, modo de razonamiento desactivado, penalizaciones neutras); ignorarlos puede producir salidas incorrectas o inestables.
- La longitud de contexto de 49.152 tokens corresponde a la configuracion de servicio recomendada, no necesariamente al maximo arquitectonico del modelo base.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B.
- Sin benchmarks publicados, la evaluacion en produccion debe hacerse con un conjunto de validacion propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante GGUF: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-GGUF
- Variante MLX 8-bit: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-8bit
- Variante MLX 6-bit mixto: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-6bit-mixed
- Coleccion Hindsight Unified v1: https://huggingface.co/collections/ytfsic/hindsight-unified-v1-local-memory-models-qwen35-4b-6b133eb81bdcb8bbbf1a44cc
- Repositorio Hindsight: https://github.com/vectorize-io/hindsight
- Modelo de embeddings Hindsight: https://huggingface.co/hindsight-ai/hs-embed-1
- Modelo de reranking Hindsight: https://huggingface.co/hindsight-ai/hs-rerank-1
