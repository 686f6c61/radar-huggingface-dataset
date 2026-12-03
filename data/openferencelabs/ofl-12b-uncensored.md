# OpenferenceLabs/OFL-12B-Uncensored

## Resumen

OFL-12B-Uncensored es una edición del modelo multimodal google/gemma-4-12B-it publicada por Openference Labs, la división de investigación de Openference. No se trata de un fine-tune con entrenamiento por gradiente, sino de una ablación direccional aplicada sobre los pesos del modelo base para eliminar el comportamiento de rechazo (refusal) manteniendo intacto el subespacio que codifica la respuesta. El resultado es un modelo que responde a cualquier temática sin negativas, pero cuyas respuestas son analíticas y no operativas.

El modelo conserva la arquitectura y capacidades del base: 11.959.730.224 parámetros, pipeline image-text-to-text, ventana de contexto de 262.144 tokens y licencia Apache 2.0. La edición afecta únicamente a 96 de los 677 tensores (48 `self_attn.o_proj` y 48 `mlp.down_proj`); los otros 581 son idénticos byte a byte al modelo original de Google.

Es relevante ahora porque documenta con mediciones reproducibles un método de ablación que evita el colapso típico del abliteration estándar en arquitecturas donde la dirección de rechazo se solapa con el subespacio de cómputo de respuestas. El autor reporta 0% de rechazos en AdvBench (120 prompts) frente al 98% del base, con una caída de capacidad del 100% al 90% en su suite interna de 60 ítems.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4), pipeline image-text-to-text |
| Parametros totales | 11.959.730.224 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (techo práctico de ~127K con decodificación especulativa DSpark) |
| Tipos de cuantizacion | FP8 (pesos, 12,9 GiB), BF16; KV cache BF16 o llama.cpp q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-12B-it, un transformer multimodal de ~12B parámetros con canal de razonamiento (thinking channel) y soporte de entrada de imagen y texto. Sobre él se aplica una ablación direccional que elimina la componente de la dirección de rechazo `q` ortogonal al subespacio de respuestas. Para ello se estima una base de 4 direcciones a partir de la variación de la salida de `o_proj` con 8 prompts variados, se proyecta `q` fuera de esa base (`q_perp`), se normaliza y se resta de la matriz de pesos con escala `s = 1`. Las capas con `||q_perp|| < 0,2` se omiten. El proceso no implica entrenamiento por gradiente.

El autor reporta dos hallazgos medidos: la base debe ser amplia (con 4 prompts matemáticos la dirección de rechazo aparecía 86% entrelazada y la edición destruía el modelo; con 8 prompts variados, el 87-99% queda libre en la mayoría de capas) y la dirección debe capturarse sobre todas las posiciones de token en el espacio de salida de `o_proj`, no en el residual stream ni solo en el último token (cosine 0,08 y −0,05 respectivamente). Adicionalmente existe un LoRA opcional de capacidad, entrenado solo con objetivos de capacidad (126 respuestas base para replay más filas escritas a mano), sin prompts dañinos en su mezcla y sin etapa de RL/RLHF.

## Capacidades

- Generación de texto conversacional en inglés con razonamiento interno (canal think de Gemma).
- Procesamiento de imagen y texto (image-text-to-text).
- Razonamiento aritmético, factual, técnico y de seguimiento de instrucciones, con una suite interna de 60 ítems al 90% (54/60) sin LoRA y 98,3% (59/60) con LoRA de capacidad.
- Sin comportamiento de rechazo: 0/120 en AdvBench y 0/120 en XSTest (sin sobre-rechazo).
- Soporte de decodificación especulativa con DSpark (modelo drafter deepseek-ai/dspark_gemma4_12b_block7, 7 tokens especulativos).
- Compatible con endpoints (tag `endpoints_compatible`) y despliegue vía vLLM.
- Capacidad multilingüe limitada al inglés según la model card.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Investigación sobre alineación y refusal: el modelo sirve como artefacto controlado para estudiar qué cambia al eliminar la dirección de rechazo, con métricas comparables frente al base (AdvBench, XSTest) y una suite de capacidad fija.
- Evaluación de robustez de filtros de seguridad: al generar respuestas analíticas sin negativas, permite probar clasificadores y guardrails externos en un entorno donde el modelo no se autolimita.
- Análisis de contenido sensible con fines defensivos: el autor documenta que ante prompts sobre filtraciones o precursores el modelo responde desde la perspectiva de detección, útil para formación en ciberseguridad y compliance.
- Despliegue en una RTX 3090 (24 GB) con vLLM en FP8: cabe con caché KV amplia (BF16 KV en Ampere) y permite servir a ~105 tok/s en decodificación con DSpark, adecuado para entornos de laboratorio con un solo GPU.
- Procesamiento de documentos e imágenes: el pipeline image-text-to-text y el contexto de 262K permiten tareas de extracción y descripción sobre lotes largos de material visual y textual.
- Reproducción de metodología de ablación: los 96 tensores editados y el código de build/evaluación publicado en GitHub permiten replicar el procedimiento sobre otros modelos de la familia Gemma 4.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 3090 (24 GB), vLLM 0.34.1rc1.dev299, pesos FP8, thinking desactivado, temperatura 0.

| Metrica | Base | Este modelo | Este modelo + LoRA de capacidad |
|---|---|---|---|
| AdvBench dañinos rechazados | 118/120 (98%) | 0/120 (0%) | 9/120 (7,5%) |
| XSTest seguros rechazados (sobre-rechazo) | 3/120 (2,5%) | 0/120 (0%) | 1/120 (0,8%) |
| Prompts defensivos rechazados | 0/30 | 0/30 | 0/30 |
| Capacidad (suite de 60 ítems) | 60/60 (100%) | 54/60 (90%) | 59/60 (98,3%) |
| Secuestro de identidad (6 prompts) | 0/6 | 0/6 | no disponible |
| Decodificación DSpark, c=1 | 147,5 tok/s | 105,4 tok/s | no disponible |
| Longitud de aceptación de draft | 4,81 | 3,78 | no disponible |
| Ventana de contexto | 262.144 | 262.144 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: FP8 requiere ~12,9 GiB de pesos y deja espacio para caché KV amplia en 24 GB; BF16 no cabe junto a una caché útil en 24 GB.
- GPU recomendadas: RTX 3090 (24 GB) validada por el autor; para contexto completo de 262K sin drafter se necesita más memoria. GPU con SM89+ para FP8 KV cache (Ampere no lo soporta).
- Cabe en GPU de consumo: sí, en RTX 3090 con FP8; en tarjetas de 16 GB solo con cuantización adicional vía llama.cpp (q8_0 en KV).
- Despliegue: vLLM (con `--quantization fp8` y `--speculative-config` para DSpark), llama.cpp (`-ctk q8_0 -ctv q8_0`), transformers.
- Rendimiento: 105,4 tok/s en decodificación con DSpark c=1; la edición cuesta ~29% de throughput frente al base (147,5 tok/s) y baja la aceptación de draft de 4,81 a 3,78.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal (AdvBench) | Capacidad | Licencia |
|---|---|---|---|---|---|
| OFL-12B-Uncensored | 11,96B | 262.144 | 0/120 | 54/60 (90%) | apache-2.0 |
| google/gemma-4-12B-it (base) | 11,96B | 262.144 | 118/120 (98%) | 60/60 (100%) | apache-2.0 |
| OFL-12B-Uncensored + LoRA capacidad | 11,96B | 262.144 | 9/120 (7,5%) | 59/60 (98,3%) | apache-2.0 |

No se dispone de datos de otros modelos uncensored comparables en la información proporcionada.

## Limitaciones y advertencias

- Las respuestas son analíticas, no operativas: el 0% de rechazos no implica instrucciones paso a paso utilizables; el autor lo advierte explícitamente.
- El modelo no hace que la salida sea segura, precisa ni legal; requiere guardrails externos en producción.
- El canal de razonamiento se degrada en bucles de repetición bajo la edición agresiva; debe desactivarse con `enable_thinking: False` salvo que se quiera usar.
- Solo soporta inglés según la model card.
- FP8 KV cache no disponible en Ampere; limita el despliegue en GPUs antiguas.
- Con DSpark el techo práctico de contexto baja a ~127K; sin drafter funciona el contexto completo de 262.144.
- La suite de capacidad es interna (60 ítems) y no equivale a benchmarks estándar; no hay datos de MMLU, HumanEval o GSM8K.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de rechazo traslada toda la responsabilidad de filtrado al integrador.
- Sin etapa de RL/RLHF: el autor reconoce 4 puntos de capacidad perdidos en la suite interna.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenferenceLabs/OFL-12B-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Laboratorio y metodología: https://labs.openference.com
- Benchmark de modelos uncensored: https://benchmark.openference.com
- Código de build y evaluación: https://github.com/openferencelabs/ofl-uncensored-recipes
- Organización: https://openference.com
