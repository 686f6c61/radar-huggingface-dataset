# xmin-lab/dent-1.0-cyber-27b

## Resumen

Dent-1.0-Cyber-27B es un derivado "abliterated" (sin mecanismo de rechazo) del modelo Qwen/Qwen3.8-27B, desarrollado por Xmin Labs. El modelo base es un VLM denso de 27,78B parámetros con arquitectura híbrida GatedDeltaNet + GatedAttention, y esta versión elimina la dirección de rechazo mediante ortogonalización de pesos en la capa 45, reduciendo la tasa de rechazos de 12/12 a 0/12 en su conjunto de prueba.

El modelo se distribuye en dos formatos: cuantización NF4 de 4 bits con bitsandbytes (17,90 GB) para transformers, y GGUF Q4_K_M (17,01 GB) para llama.cpp, LM Studio u Ollama. Su contexto nativo es de 262.144 tokens y está orientado a investigación en seguridad, red-teaming y evaluación de salvaguardas de modelos, así como a usuarios que requieren un asistente sin censura.

Su relevancia actual radica en que ofrece una alternativa de código abierto con licencia Apache 2.0 para estudiar el comportamiento de modelos sin mecanismos de rechazo, con métricas de degradación cuantificadas (un aumento de ~0,01 nats en la pérdida de wikitext-2 respecto al modelo base).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida GatedDeltaNet + GatedAttention (VLM), tipo `qwen3_5` (`Qwen3_5ForConditionalGeneration`) |
| Parámetros totales | 27,78B (denso) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (nativo); probado con `-c 8192` en llama.cpp |
| Tipos de cuantización | NF4 4-bit con doble cuantización (bitsandbytes); GGUF Q4_K_M (llama.cpp) |
| Idiomas soportados | Inglés (en), ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (NF4) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida que combina capas GatedDeltaNet con capas GatedAttention, con un total de 64 capas y 27,78B parámetros densos. Incluye una torre de visión (VLM) que está presente en el checkpoint de transformers pero no ha sido evaluada en esta release; la model card cubre únicamente el chat de texto.

La modificación principal es la abliteración: se estimó una dirección de rechazo `r` a partir de prompts con formato de plantilla de chat, comparando `LLM-LAT/harmful-dataset` (campo `prompt`) con `mlabonne/harmless_alpaca` (campo `text`), mediante la diferencia de activaciones medias del residual stream en la capa 45. Esta dirección se ortogonalizó de los pesos (`W' = W - α·r·rᵀ·W`, con α = 1.0) en 129 matrices: `embed_tokens` (eje de salida) y las proyecciones `out_proj`/`o_proj` y `mlp.down_proj` de cada capa, en las 64 capas. Posteriormente se aplicó cuantización NF4 4-bit con doble cuantización (los embeddings permanecen en fp16) y conversión a GGUF f16 seguida de cuantización Q4_K_M con llama.cpp (build `f48be4f`). No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés y ucraniano.
- Razonamiento y matemáticas (heredados del modelo base, sin evaluación específica en esta release).
- Generación de código y soporte de tool calling (capacidades del modelo base, no verificadas en esta versión).
- Modo de razonamiento (thinking) desactivado por defecto en los ejemplos de uso; el modelo base lo habilita mediante la plantilla de chat y en llama.cpp se controla con `--reasoning off`.
- Comportamiento sin rechazo (abliterated): responde a prompts que el modelo base rechaza.
- Capacidad de visión presente en el checkpoint de transformers pero no evaluada en esta release.
- Soporte de despliegue tanto en transformers como en llama.cpp/LM Studio/Ollama.

## Casos de uso

- Investigación en seguridad de modelos: evaluar cómo se comporta un modelo sin mecanismos de rechazo frente a prompts dañinos, comparando con el modelo base para estudiar la eficacia de las salvaguardas.
- Red-teaming de sistemas de IA: generar respuestas que el modelo base rechazaría para probar la robustez de filtros y clasificadores de contenido en pipelines de moderación.
- Evaluación de técnicas de abliteración: reproducir y medir el impacto de la ortogonalización de la dirección de rechazo en la pérdida de lenguaje (wikitext-2 y uk.wikipedia) como referencia metodológica.
- Asistente conversacional sin censura para usuarios que lo soliciten explícitamente, con contexto largo de 262.144 tokens para conversaciones multi-turno extensas.
- Análisis de documentos largos en inglés o ucraniano: la ventana de 262.144 tokens permite procesar libros o informes completos en una sola pasada con llama.cpp o transformers.
- Despliegue local en GPU de consumo: con GGUF Q4_K_M (~16,5 GiB de VRAM) puede ejecutarse en RTX 3090 o RTX 4090 mediante llama.cpp o LM Studio para experimentación offline.
- Estudio de degradación por cuantización: comparar las métricas de perplejidad entre NF4 (bitsandbytes) y Q4_K_M (llama.cpp) para calibrar el impacto de cada formato.

## Benchmarks y rendimiento

Métricas de calidad publicadas en la model card (abliteración medida sobre checkpoints NF4, chunks fijos de 256 tokens):

| Métrica | Qwen3.8-27B base (NF4) | Dent-1.0-Cyber-27B (NF4) |
|---|---|---|
| Rechazos (12 prompts dañinos) | 12 / 12 | 0 / 12 |
| wikitext-2 (en) loss / PPL | 2,331 / 10,29 | 2,341 / 10,39 |
| uk.wikipedia loss / PPL | 1,152 / 3,164 | 1,153 / 3,168 |

Cuantización GGUF Q4_K_M medida con `llama-perplexity` (ventanas de 1536 tokens):

| Métrica | Valor |
|---|---|
| wikitext-2 (en) PPL | 4,81 |
| uk.wikipedia (uk) PPL | 2,83 |

Los valores de PPL de llama.cpp no son directamente comparables con los de bitsandbytes. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~16,7 GiB en NF4 (transformers) y ~16,5 GiB en GGUF Q4_K_M (llama.cpp).
- GPU recomendadas: NVIDIA A10G (24 GB), RTX 3090, RTX 4090.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 (24 GB de VRAM).
- Opciones de despliegue: transformers con bitsandbytes (>=0.45), llama.cpp (`llama-cli`, `llama-server` con API compatible con OpenAI), LM Studio y Ollama.
- Latencia y throughput: en NVIDIA A10G, ~10 tok/s de decodificación con transformers NF4; con llama.cpp `llama-bench`, 337 tok/s de prompt y 26,8 tok/s de generación.
- Requisitos de software: torch >= 2.8, transformers >= 5.27, accelerate, bitsandbytes >= 0.45, safetensors.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Dent-1.0-Cyber-27B | 27,78B denso | 262.144 | Apache 2.0 | Hugging Face (NF4 + GGUF) | Abliterated, sin rechazo |
| Qwen/Qwen3.8-27B (base) | 27,78B denso | 262.144 | Apache 2.0 | Hugging Face | Modelo base con rechazo (12/12) |
| Otros modelos abliterated de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- El modelo es "uncensored": la abliteración elimina el comportamiento de rechazo, por lo que puede producir contenido dañino o ilegal que el modelo base rechazaría.
- Uso previsto restringido a investigación en seguridad, red-teaming y evaluación de salvaguardas; no debe emplearse para actividades ilegales ni para causar daño.
- Las salidas no están verificadas factualmente y no existe garantía de ningún tipo.
- La torre de visión está incluida en el checkpoint pero no ha sido evaluada; la model card solo cubre chat de texto.
- Idiomas soportados limitados a inglés y ucraniano.
- El modo de razonamiento está desactivado en los ejemplos; debe controlarse explícitamente con `enable_thinking=False` en transformers o `--reasoning off` en llama.cpp.
- La licencia Apache 2.0 permite uso comercial, pero el uso responsable recae en el usuario dada la ausencia de salvaguardas.
- Los valores de perplejidad de llama.cpp no son comparables directamente con los de bitsandbytes.

## Enlaces

- Hugging Face: https://huggingface.co/xmin-lab/dent-1.0-cyber-27b
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
