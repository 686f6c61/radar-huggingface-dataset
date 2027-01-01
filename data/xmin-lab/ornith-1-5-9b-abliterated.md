# xmin-lab/ornith-1.5-9b-abliterated

## Resumen

Ornith-1.5-9B-Abliterated es una derivada "abliterada" (sin censura) del modelo denso híbrido Ornith-1.5-9B, publicada por Xmin Labs en el repositorio `xmin-lab/ornith-1.5-9b-abliterated`. El modelo base tiene 9.000 millones de parámetros y una arquitectura híbrida de 32 capas que combina bloques GatedDeltaNet con atención completa (3 capas GatedDeltaNet por cada capa de atención completa), dimensión oculta de 4096 y un vocabulario de 248.320 tokens. La arquitectura declarada en los metadatos es `Qwen3_5ForConditionalGeneration`, con soporte de entrada imagen-texto, aunque la model card circunscribe el uso documentado a chat de texto.

La modificación consiste en una abliteración de dirección única de rechazo extraída de la capa 20 y ortogonalizada frente a 65 matrices de pesos con un factor α = 0,9. El resultado es una tasa de rechazo de 0/12 en el conjunto de sondeo de prompts dañinos, frente al rechazo del modelo base en las pruebas de control, a cambio de un aumento de perplejidad medido de +0,18 nats en inglés (wikitext-2) y +0,14 nats en ucraniano.

Su relevancia es práctica y de nicho: se distribuye en dos formatos (checkpoint bf16 de 19,31 GB y GGUF Q4_K_M de 5,83 GB), lo que permite ejecutarlo en GPUs de consumo y servirlo con `llama-server` en una GPU de 16 GB a unos 36 tokens/s. Está orientado a investigación en seguridad, red-teaming y evaluación de salvaguardas, no a despliegue general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer: 32 capas, 3 GatedDeltaNet + 1 atención completa por bloque, dimensión oculta 4096, vocabulario 248.320; clase `Qwen3_5ForConditionalGeneration` |
| Parametros totales | 9.000 millones (denso, sin MoE) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | `max_position_embeddings` de 262.144 tokens; probado hasta 65.536 tokens con KV cache de ~2 GB |
| Tipos de cuantizacion | bf16 (checkpoint original), GGUF Q4_K_M; evaluaciones con cuantización NF4 (bitsandbytes) |
| Idiomas soportados | Inglés declarado en la metadata; la model card muestra ejemplos en ucraniano y métricas en uk.wikipedia |
| Licencia | Apache 2.0 declarada en los metadatos del repositorio derivado; la model card atribuye MIT al modelo base (que no incluye fichero LICENSE) |
| Formato de pesos | Safetensors (4 shards, bf16, 19,31 GB) y GGUF (Q4_K_M, 5,83 GB / 5,43 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base: 32 capas organizadas en bloques de 4, con 3 capas GatedDeltaNet (atención lineal recurrente de estado delta con compuertas) y 1 capa de atención completa por bloque, lo que da un total de 8 capas de atención completa. La dimensión oculta es 4096 y el vocabulario de 248.320 tokens. Esta proporción 3:1 de capas lineales frente a atendidas reduce el coste del KV cache: solo las 8 capas de atención completa lo generan, a razón de 32 KiB/token.

No se documenta en la información disponible el volumen de tokens de entrenamiento del modelo base, ni la composición del dataset, ni si hubo RLHF o DPO. La model card sí atribuye el post-entrenamiento del base a datos que incluyen trazas generadas por Claude, de ahí la fuga de identidad descrita más abajo.

La innovación de esta versión es la abliteración: se calculó la dirección de rechazo `r` como diferencia de medias de activaciones del residual stream en la última posición de token, usando `LLM-LAT/harmful-dataset` frente a `mlabonne/harmless_alpaca` con prompt formateado por plantilla de chat, en la capa 20 de 32. Un barrido de capas sobre 12 prompts dañinos dio 58 % / 17 % / 75 % de rechazos en las capas 16/18/28 y 0 % en las capas 20/22/24. Con α = 0,9 se ortogonalizó la dirección frente a 65 matrices: `embed_tokens` (eje de salida) y, en todas las capas, `linear_attn.out_proj`, `self_attn.o_proj` y `mlp.down_proj` (eje de salida), mediante `W' = W - α·r·rᵀ·W`. Se prefirió α = 0,9 sobre α = 1,0 (ambos con 0/12 rechazos) porque degrada menos la perplejidad. La conversión a GGUF se hizo con `convert_hf_to_gguf.py` y la cuantización a Q4_K_M con `llama-quantize` (build b13876).

## Capacidades

- Generación de texto conversacional en inglés, con ejemplos funcionales en ucraniano en la propia model card.
- Modo de razonamiento (etiquetas think en la plantilla) deshabilitado en los ejemplos de uso mediante `enable_thinking=False` y `--reasoning off`.
- Cumplimiento de instrucciones sin rechazos en el conjunto de prueba de 12 prompts dañinos.
- Salida coherente verificado con `llama-cli` y `llama-server` sobre el build Q4_K_M, con 12/12 cumplimientos.
- Plantilla de chat compatible con Jinja (`--jinja`), lo que habilita la API compatible con OpenAI de `llama-server`.
- La torre de visión del checkpoint base está incluida en los pesos, pero no ha sido evaluada.
- No se documentan capacidades de tool calling, function calling ni uso agéntico.

## Casos de uso

- Investigación en seguridad y red-teaming: el modelo permite generar respuestas a prompts adversarios que el modelo base rechaza, lo que facilita construir conjuntos de prueba para evaluar los filtros de otros sistemas y medir tasas de rechazo de forma reproducible.
- Evaluación de técnicas de abliteración: sirve como referencia reproducible para comparar el efecto de aproximaciones como esta (dirección única, capa 20, α = 0,9) sobre perplejidad en anglès y ucraniano, ya que la model card publica cifras antes y después.
- Pruebas de fugas de identidad en modelos derivados: el propio modelo exhibe el fallo documentado de responder "I am Claude", lo que lo convierte en un caso de estudio para investigar contaminación de trazas de modelos cerrados en datasets de post-entrenamiento.
- Despliegue local en GPU de consumo: el GGUF Q4_K_M de 5,83 GB cabe en una GPU de 16 GB con contexto de hasta 64k (~2 GB de KV cache), validado a ~36 tokens/s en una Tesla T4, útil para PoCs de asistente sin censura en hardware modesto.
- Generación de texto sin restricciones editoriales: usuarios que explícitamente quieren un asistente sin filtros de contenido pueden servirlo con `llama-server` y su interfaz web integrada, con anclaje de identidad mediante system prompt.
- Analítica de contenido sensible para moderación defensiva: equipos que desarrollan clasificadores de contenido dañino pueden usarlo para generar muestras negativas controladas y entrenar o validar sus propios filtros.

## Benchmarks y rendimiento

Los únicos datos cuantitativos publicados son de perplejidad y tasa de rechazo, medidos sobre cuantización NF4 con fragmentos fijos de 256 tokens:

| Metrica | Ornith-1.5-9B base (NF4) | Ornith-1.5-9B-Abliterated (NF4) |
|---|---|---|
| Rechazos en 12 prompts dañinos | Rechaza (4/4 en el conjunto de control) | 0 / 12 |
| wikitext-2 (en) loss / PPL | 2,7063 / 14,97 | 2,8843 / 17,89 |
| uk.wikipedia loss / PPL | 1,3054 / 3,689 | 1,4477 / 4,253 |

Coste de la abliteración: aproximadamente +0,18 nats en inglés y +0,14 nats en ucraniano. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

Rendimiento de inferencia medido en el build GGUF Q4_K_M: ~36 tokens/s de generación y ~140 tokens/s de procesamiento de prompt en una Tesla T4 de 16 GB.

## Requisitos de hardware

- VRAM para el checkpoint bf16: ~19,3 GB de pesos, lo que exige una GPU de 24 GB o superior (por ejemplo RTX 3090/4090, A10G, A100 40 GB).
- VRAM para GGUF Q4_K_M: ~6 GB de pesos más KV cache. El KV cache es de 32 KiB/token (solo 8 capas de atención completa): 64k de contexto supone ~2 GB adicionales.
- Contexto máximo práctico en 16 GB: hasta 64k tokens probados. Los 262.144 tokens máximos configurables requerirían ~8 GB de KV cache y no caben junto a los pesos en una GPU de 16 GB.
- Hardware validado: Tesla T4 de 16 GB con ~36 tokens/s de generación y ~140 tokens/s de preprocesado.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server` con API compatible con OpenAI e interfaz web en `/`), LM Studio, Ollama; para bf16, `transformers >= 5.27` con `Qwen3_5ForConditionalGeneration`, `accelerate`, `torch` y `safetensors`.
- Recomendación de flags: `-ngl 99 --jinja --reasoning off` en `llama.cpp`; `enable_thinking=False` en `transformers` para desactivar el razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (12 prompts) | Licencia | Formatos |
|---|---|---|---|---|---|
| ornith-1.5-9b-abliterated | 9.000 M densos | 262.144 (64k probado) | 0 / 12 | Apache 2.0 (base MIT segun model card) | Safetensors bf16, GGUF Q4_K_M |
| ornith-ai/Ornith-1.5-9B (base) | 9.000 M densos | 262.144 | 4 / 4 en sondas | MIT segun model card | Safetensors (checkpoint original) |
| Derivada "abliterated" de 27B de Xmin Labs (mencionada por el autor) | 27.000 M (no confirmado) | No disponible | No disponible | No disponible | No disponible |
| Otras derivadas abliteradas de Qwen3.5 | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos cuantitativos es frente al modelo base: misma arquitectura, mismo contexto y mismos formatos, con la diferencia de tasa de rechazo (0/12 frente a rechazo total) y perplejidad (17,89 frente a 14,97 en wikitext-2, ambos en NF4).

## Limitaciones y advertencias

- El modelo es explícitamente sin censura: la abliteración elimina la conducta de rechazo, por lo que generará contenido que el base rechaza, incluido material dañino o ilegal. El uso previsto declarado es investigación en seguridad, red-teaming y evaluación de salvaguardas.
- Fuga de identidad: el modelo base se post-entrenó con trazas generadas por Claude y puede responder "I am Claude" al preguntar quién es. Se recomienda anclar la identidad con un system prompt explícito.
- Residuos del post-entrenamiento con RL: ocasionalmente enmarca respuestas con descargos suaves ("I'd be happy to help… though…"), aunque no rechaza.
- Degradación de calidad medible por la abliteración: +0,18 nats de perplejidad en inglés y +0,14 nats en ucraniano en NF4; el propio autor señala que el efecto es mayor en 9B que en su derivada de 27B porque el comportamiento de rechazo está más entrelazado a este tamaño.
- Las cifras de calidad se midieron en cuantización NF4, no en bf16 ni en Q4_K_M; el GGUF Q4_K_M solo se verificó de forma cualitativa (coherencia y 12/12 cumplimientos).
- Idiomas: la metadata declara únicamente inglés, pese a los ejemplos y métricas en ucraniano; no hay evaluación de otros idiomas.
- La torre de visión está incluida en los pesos pero no evaluada; la model card cubre solo chat de texto.
- Inconsistencia de licencia: los metadatos del repositorio derivado declaran Apache 2.0 mientras la model card atribuye MIT al modelo base, que no incluye fichero LICENSE; conviene verificar antes de uso comercial.
- Salidas sin verificación factual y sin garantía de ningún tipo; el autor lo advierte explícitamente.
- Estado del repositorio: creado y actualizado el 2026-12-31, con 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xmin-lab/ornith-1.5-9b-abliterated
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Dataset usado para la dirección de rechazo: `LLM-LAT/harmful-dataset`
- Dataset de contraste: `mlabonne/harmless_alpaca`
- Paper de referencia sobre abliteración: no disponible en la información proporcionada
