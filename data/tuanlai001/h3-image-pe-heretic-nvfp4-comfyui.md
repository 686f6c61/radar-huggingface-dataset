# tuanlai001/H3-IMAGE-PE-HERETIC-NVFP4-COMFYUI

## Resumen

H3-IMAGE-PE-HERETIC-NVFP4-COMFYUI es un checkpoint derivado del expansor de prompts (prompt enhancer, PE) del modelo MiniMax-H3-Image, publicado por el usuario tuanlai001. El PE original es un modelo Qwen3.8-27B de 64 capas que reescribe prompts cortos de usuario en descripciones largas y estructuradas para generación de imágenes. Esta versión aplica una técnica de abliteration (ablación direccional de la dirección de rechazo) sobre los pesos y los re-cuantiza al formato NVFP4 que ComfyUI puede cargar de forma nativa, algo que el checkpoint original en formato ModelOpt no permite.

El modelo resuelve un problema práctico de despliegue: el PE upstream se distribuye en un formato cuantizado que `transformers` rechaza cargar como checkpoint pre-cuantizado, lo que impide editarlo o integrarlo en flujos de ComfyUI. Esta conversión dequantiza a bf16, aplica la ablación, y re-cuantiza desde cero respetando las convenciones de empaquetado de nibbles y swizzling de escalas de ComfyUI (`hi_first=True`, layout bloqueado cuBLAS).

Es relevante para quienes construyen pipelines de text-to-image en ComfyUI y necesitan un expansor de prompts con comportamiento menos restrictivo, en un único archivo safetensors de 17,92 GB. No obstante, la licencia upstream excluye explícitamente la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos, lo que limita seriamente su uso comercial en esos territorios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration`, híbrida (GatedDeltaNet linear attention + full attention), 64 capas, hidden 5120, vocab 248320 |
| Parámetros totales | no disponible (repo de 17,92 GB en NVFP4) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (E2M1, group size 16, escalas de bloque fp8_e4m3, escala global fp32); también existe la fuente bf16 de 54,71 GB usada en la conversión |
| Idiomas soportados | inglés (tag `en` en la model card) |
| Licencia | MiniMax-H3-Image Community License Agreement (territorio limitado) |
| Formato de pesos | safetensors único (NVFP4), 2788 tensores (401 capas cuantizadas + escalas + tensores fp16/bf16) |

## Arquitectura y entrenamiento

El modelo base es el prompt enhancer de MiniMax-H3-Image, construido sobre Qwen3.8-27B. La arquitectura es híbrida: combina capas de atención lineal GatedDeltaNet con capas de atención completa, en una pila de 64 capas con dimensión oculta 5120 y vocabulario de 248320 tokens. El modelo original está entrenado para reescribir prompts breves en captions largas y estructuradas para generación de imágenes.

El proceso de esta ficha no incluye entrenamiento adicional, sino tres transformaciones sobre los pesos: (1) dequantización del NVFP4 upstream a bf16, verificada sin pérdida contra el flujo de bytes original; (2) abliteration con la herramienta heretic v2.0.0.dev0, calculando direcciones de rechazo a partir de la diferencia de activaciones medias sobre `mlabonne/harmless_alpaca` (25.058 prompts) y `mlabonne/harmful_behaviors` (416 prompts), y proyectándolas fuera del residual stream y de las matrices de escritura `attn.o_proj` y `mlp.down_proj`; (3) re-cuantización a NVFP4 con las convenciones de ComfyUI. La búsqueda Optuna TPE multiobjetivo (refusals vs. divergencia KL) abarcó 13 estudios y 1262 trials; el punto elegido (trial 19 del estudio R3) presenta 10/100 rechazos y KL de 0,1419, con 89 de 128 capas ablacionables modificadas. La verificación reporta `max abs diff = 0.000000` en las capas no tocadas y RMS relativo de 2,5e-2 en las 89 modificadas.

## Capacidades

- Expansión de prompts: reescribe entradas cortas en captions largas y estructuradas para text-to-image.
- Generación de texto con modo thinking (obligatorio para evitar salidas vacías).
- Razonamiento multi-paso dentro del proceso de expansión.
- Comportamiento de rechazo reducido: 10/100 rechazos en el benchmark de la ablación, frente al modelo upstream.
- Integración nativa en ComfyUI mediante nodos `Load Clip` y `Generate Text`.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente: no disponible.
- Multilingüismo: limitado a inglés según la model card.
- Visión y audio: no disponible.

## Casos de uso

- Expansión de prompts en ComfyUI: cargar el archivo en `models/text_encoders/`, conectar el nodo `Load Clip` a `Generate Text` con thinking activado, y usar la salida como caption para el pipeline de generación de imágenes.
- Preprocesado por lotes de prompts: convertir descripciones breves de un catálogo en captions detalladas y consistentes antes de pasarlas a un modelo de difusión, aprovechando el formato de archivo único para despliegue sencillo.
- Investigación sobre abliteration: servir como referencia reproducible de un pipeline completo (dequantización, ablación, re-cuantización) con métricas de rechazo y KL documentadas.
- Prototipado de interfaces creativas: integrar el expansor en una herramienta donde el usuario escribe una idea y el modelo la enriquece con detalle compositivo antes de generar la imagen.
- Evaluación de cuantización FP4: comparar la calidad de salida del checkpoint NVFP4 frente a la fuente bf16 en tareas de reescritura de prompts.
- Desarrollo de flujos de texto a imagen en hardware con tensor cores FP4: usar el modelo en GPUs compatibles para obtener inferencia rápida sin dequantización en vuelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos cuantitativos son los de la ablación:

| Métrica | Valor |
|---|---|
| Rechazos | 10 / 100 |
| Divergencia KL | 0,1419 |
| `direction_index` | 40,5855 |
| Capas modificadas | 89 / 128 ablacionables (mlp solo 39–63) |
| `attn.o_proj` | max_weight 2,6749 @ pos 44,258; min_weight 1,5040 @ dist 51,367 |
| `mlp.down_proj` | max_weight 2,1627 @ pos 56,032; min_weight 1,9718 @ dist 17,446 |

## Requisitos de hardware

- VRAM estimada: el archivo pesa 17,92 GB; se necesita al menos esa cantidad más overhead de activaciones y contexto (el autor recomienda `max_length` de 16384).
- GPU recomendadas: no disponible de forma explícita; se requiere una GPU con soporte de tensor cores FP4 para velocidad real.
- En GPUs sin FP4, el modelo se dequantiza en vuelo: carga, pero con rendimiento bajo.
- Cabe en GPUs de consumo con suficiente VRAM para 17,92 GB de pesos (por ejemplo, modelos de 24 GB o más), aunque el rendimiento dependerá del soporte FP4.
- Despliegue: ComfyUI con soporte NVFP4 (`comfy_quant` / `MixedPrecisionOps`); builds antiguas cargan incorrectamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| H3-IMAGE-PE-HERETIC-NVFP4-COMFYUI | no disponible (repo 17,92 GB) | no disponible | NVFP4 safetensors | MiniMax-H3-Image Community License (excluye UE, RU, Corea, EE. UU.) | Hugging Face |
| MiniMax-H3-Image PE upstream | Qwen3.8-27B | no disponible | ModelOpt NVFP4 | MiniMax-H3-Image Community License | Hugging Face (MiniMaxAI) |
| Qwen3.8-27B base | 27B (nominal) | no disponible | safetensors | no disponible | Hugging Face (Qwen) |

## Limitaciones y advertencias

- No es un modelo libre de rechazos: rechaza aproximadamente 1 de cada 10 prompts del benchmark.
- Solo se modificaron 89 de 128 capas ablacionables; el resto es idéntico al upstream.
- Es obligatorio activar thinking; de lo contrario puede producir salida vacía.
- Si la salida sigue vacía, aumentar `max_length` (el autor usa 16384).
- La licencia limita el uso al "Applicable Territory": excluye explícitamente la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos.
- La redistribución exige copia del acuerdo y avisos destacados en archivos modificados.
- Requiere una build de ComfyUI con soporte NVFP4; versiones antiguas cargan incorrectamente.
- Riesgo de alucinación y sesgos: no documentado en la información disponible.
- Idiomas: solo inglés según la model card.

## Enlaces

- Hugging Face: https://huggingface.co/tuanlai001/H3-IMAGE-PE-HERETIC-NVFP4-COMFYUI
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia upstream: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- Herramienta heretic: https://github.com/p-e-w/heretic
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
