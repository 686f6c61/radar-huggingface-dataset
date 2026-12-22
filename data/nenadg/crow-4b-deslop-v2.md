# nenadg/crow-4b-deslop-v2

## Resumen

Crow-4B Deslop v2 es un adaptador LoRA (PEFT) desarrollado por el usuario nenadg que se aplica sobre el modelo base Crownelius/Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5, un modelo de 4,21B parámetros con arquitectura híbrida Qwen3.5 de atención lineal y atención completa. El adaptador entrena al modelo para eliminar los tics de escritura típicos de IA ("slop") y corregir su debilidad en generación de texto largo, manteniendo la inteligencia general del modelo base.

La relevancia de este adaptador radica en que demuestra que es posible reducir drásticamente la tasa de "slop" (de 29,08 a 4,67 por cada 1000 palabras) y eliminar los bucles de repetición en razonamiento (0/16 prompts con penalización de repetición 1,1) sin pérdida medible de capacidades: MMLU sube +0,28 puntos, IFEval +3,70 puntos y GSM8K +0,38 puntos respecto al modelo base. Es la segunda iteración de una línea de trabajo (sucede a crow-4b-deslop-v1) con metodología documentada y reproducible en el repositorio github.com/nenadg/deslop.

El adaptador ocupa aproximadamente 130 MB en safetensors fp32, se distribuye también como GGUF cuantizado Q6_K (3,46 GB) y f16 (≈8,4 GB), y está pensado para despliegue en CPU, iGPU o GPU de consumo. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer híbrido Qwen3.5 (atención lineal + atención completa) |
| Parametros totales | 4,21B (modelo base); adaptador LoRA r=16, α=32, ~130 MB fp32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; entrenado con max-seq 2560 |
| Tipos de cuantizacion | GGUF Q6_K (3,46 GB) y f16 (≈8,4 GB) incluidos en el repo; safetensors fp32 para el adaptador |
| Idiomas soportados | No disponible (validado en inglés para prosa larga y chat) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT/safetensors (adaptador), GGUF (Q6_K y f16) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Crow-4B-Opus-4.6, un modelo de 4,21B parámetros basado en Qwen3.5 con arquitectura híbrida que combina proyecciones de atención lineal y atención completa. El LoRA tiene rango r=16, α=32 y dropout 0,05, y ataca 12 familias de módulos: `q/k/v/o_proj`, `gate/up/down_proj` y las proyecciones específicas de atención lineal de Qwen3.5 (`in_proj_qkv/z/a/b`, `out_proj`).

El entrenamiento parte de 384 prompts extraídos de datasets públicos de Hugging Face (WritingPrompts_curated MIT, LongForm MIT, Sonnet4.6-Cleaned Apache 2.0, ultrachat_200k MIT, más un suplemento de licencia desconocida documentado en METHODOLOGY.md), de los que se generaron 827 completions con un profesor Qwen4-35B-A3B (max_tokens 2200). Tras filtrar por slop (<12/1000 palabras), tasa de bucles de 4-gramas (≤0,15), truncamiento y longitud por género, se retuvieron 515 ejemplos (62%), de los cuales 419 son de formato largo (media 1425 tokens). El procedimiento usa base BF16, batch 1 × grad-accum 16, LR coseno, 2 épocas (66 pasos), max-seq 2560 sin ejemplos truncados y enmascarado de tokens de prompt en las etiquetas. La tasa de aprendizaje 2e-4 se seleccionó frente a 1e-4 mediante la batería de bucles. La pérdida final de entrenamiento fue 1,659 y el entrenamiento completo tardó 1635 segundos en una RTX 4090 Laptop.

## Capacidades

- Generación de texto en prosa larga y conversacional con estilo más directo y menos "slop" que el modelo base.
- Razonamiento matemático (GSM8K 75,59% exact_match strict) y conocimiento general (MMLU 73,04%).
- Generación de código (HumanEval pass@1 51,83%), aunque con el techo propio de un modelo de 4B.
- Seguimiento de instrucciones verificables (IFEval prompt-level strict 30,13%, loose 33,27%).
- Soporte de tool calling y modo conversacional con plantilla de chat (`chat_template.jinja` incluida en el repo).
- Modo de razonamiento desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`, necesario para prompts de formato largo.
- Capacidades multilingües: no disponibles (validación limitada a inglés).

## Casos de uso

- Generación de prosa larga y artículos: el adaptador está específicamente entrenado sobre 419 ejemplos de formato largo (media 1425 tokens) para corregir la debilidad del modelo base en textos extensos, con una tasa de slop de 4,67/1000 palabras bajo penalización de repetición 1,1.
- Asistentes conversacionales con estilo natural: al eliminar los tics de escritura de IA, el modelo produce respuestas más directas y menos formulaicas, adecuadas para chat multi-turno en inglés.
- Despliegue en hardware modesto: el GGUF Q6_K de 3,46 GB permite servir el modelo en CPU o iGPU; el autor reporta ~21 tok/s en single-stream sobre una iGPU AMD Radeon vía Vulkan con llama-server.
- Evaluación de técnicas de "deslopping": el repositorio github.com/nenadg/deslop documenta metodología, filtros y batería de pruebas reproducible, útil como referencia para investigadores que quieran replicar el proceso.
- Tareas de seguimiento de instrucciones verificables: la mejora de +3,70 puntos en IFEval indica que las respuestas más concisas violan menos restricciones comprobables, útil en pipelines con validación automática.
- Fine-tuning adicional o experimentación con LoRA: al ser un adaptador PEFT de ~130 MB, se puede aplicar y fusionar con el base en flujos de investigación sin redistribuir los pesos completos.

## Benchmarks y rendimiento

Resultados medidos con lm-eval 0.4.13 en BF16 sobre RTX 4090 Laptop 16 GiB:

| Tarea (n) | Base | v2-lr2e-4 | Δ |
|---|---|---|---|
| MMLU acc (14.042) | 72,76% | 73,04% | +0,28 |
| GSM8K exact_match strict (1.319) | 75,21% | 75,59% | +0,38 |
| HellaSwag acc_norm (10.420) | 73,63% | 74,16% | +0,53 |
| HumanEval pass@1 (164) | 54,27% | 51,83% | −2,44 (4 problemas, dentro de 1σ ±3,90) |
| IFEval prompt-level strict (541) | 26,43% | 30,13% | +3,70 |
| IFEval prompt-level loose (541) | 28,65% | 33,27% | +4,62 |

Batería de estilo y bucles (medida sobre GGUF Q6_K desplegado en llama.cpp Vulkan):

| Métrica | Base | v1 | v2 (lr2e-4) | Umbral |
|---|---|---|---|---|
| Slop score /1000 palabras (muestreo por defecto) | 29,08 | 4,21 | 4,38 | ≤ ~6 |
| Slop score /1000 palabras (rp 1,1) | 29,08 | 4,71 | 4,67 | ≤ ~6 |
| Bucles /16 prompts (sin penalización) | 4/16 | 4/16 | 5/16 | — |
| Bucles /16 prompts (rp 1,05) | — | — | 2/16 | — |
| Bucles /16 prompts (rp 1,1) | — | 0–1/16 | 0/16 | 0 |

Protocolo de la batería: 16 prompts propensos a bucles, max-tokens 1200, temperatura 0,4, semilla 42, `enable_thinking=False`.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q6_K ocupa 3,46 GB y el f16 ≈8,4 GB; el adaptador PEFT en fp32 ocupa ~130 MB adicionales sobre el base en BF16.
- GPU recomendadas: el autor validó entrenamiento e inferencia en RTX 4090 Laptop 16 GiB (BF16) y despliegue en iGPU AMD Radeon vía Vulkan.
- Cabe en GPU de consumo: sí; con Q6_K (3,46 GB) entra en GPUs de 6-8 GB de VRAM, y con f16 en GPUs de 12 GB o superiores.
- Opciones de despliegue: llama.cpp / llama-server (GGUF incluidos), PEFT + transformers (aplicando y fusionando el adaptador), y cualquier runtime compatible con GGUF (Ollama, etc.).
- Latencia y throughput: ~21 tok/s en single-stream sobre iGPU AMD Radeon vía Vulkan con Q6_K, según el autor.
- Configuración recomendada de serving: `llama-server -m crow-deslop-v2-Q6_K.gguf --jinja -ngl auto --temp 0.4 --top-p 0.9 --top-k 20 --repeat-penalty 1.1`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crow-4B Deslop v2 (este) | 4,21B + LoRA r=16 | No disponible (entrenado a 2560) | MMLU 73,04%, GSM8K 75,59%, IFEval strict 30,13% | Apache 2.0 | HF (adaptador + GGUF) |
| Crow-4B-Opus-4.6 (base) | 4,21B | No disponible | MMLU 72,76%, GSM8K 75,21%, slop 29,08/1000w | Apache 2.0 | HF |
| crow-4b-deslop-v1 | 4,21B + LoRA | No disponible | Slop 4,21/1000w (defecto), 4,71 (rp 1,1); bucles 0–1/16 con rp 1,1 | Apache 2.0 | HF |

La comparativa se limita a la familia Crow porque no se dispone de datos de benchmarks de otros modelos de 4B en la información proporcionada.

## Limitaciones y advertencias

- La penalización de repetición 1,1 es parte de la receta: sin ella, 5/16 prompts propensos a bucles alcanzan el límite de tokens (el base lo hace en 4/16).
- Los bucles a nivel de acción (tool loops) no se abordan: cuando las herramientas no pueden satisfacer la petición, el modelo sigue entrando en bucles idénticos al base; las penalizaciones a nivel de token no detectan esta clase de fallo.
- La validación se limita a prosa larga y chat en inglés; no hay datos de rendimiento multilingüe.
- Riesgo de "voz plana" (secuencias de declarativas cortas) inherente al método de origen.
- El delta de HumanEval (−2,44) es ruido dentro de 1σ, pero el techo de código de un modelo de 4B sigue siendo bajo independientemente del ajuste.
- El modo de razonamiento del modelo base consume todo el presupuesto de tokens en prompts de formato largo; es necesario desactivarlo con `enable_thinking: false`.
- Un suplemento de prompts de entrenamiento tiene licencia desconocida, documentado y marcado en METHODOLOGY.md; revisar antes de uso comercial.
- Licencia Apache 2.0 compatible con uso comercial, pero heredada del modelo base; verificar términos del base si se redistribuye.

## Enlaces

- Hugging Face: https://huggingface.co/nenadg/crow-4b-deslop-v2
- Modelo base: https://huggingface.co/Crownelius/Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5
- Versión anterior: https://huggingface.co/nenadg/crow-4b-deslop-v1
- Repositorio de metodología: https://github.com/nenadg/deslop
- METHODOLOGY.md: https://github.com/nenadg/deslop/blob/master/METHODOLOGY.md
