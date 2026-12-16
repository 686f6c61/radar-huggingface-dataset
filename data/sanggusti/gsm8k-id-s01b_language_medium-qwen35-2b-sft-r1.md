# sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r1

## Resumen

`sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r1` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el autor `sanggusti` como parte de un estudio sobre ajuste fino con preferencias nativas (`s01b_language_medium`). El modelo está especializado en razonamiento aritmético y resolución de problemas matemáticos en indonesio (`id`), entrenado con el conjunto de datos `sanggusti/gsm8k-id-rft` (807 filas), una variante del benchmark GSM8K traducida al indonesio.

El problema que aborda es el bajo rendimiento de los modelos pequeños en tareas matemáticas en idiomas de bajos recursos: el ajuste con RFT-SFT (Rejection Fine-Tuning con Supervised Fine-Tuning) sobre LoRA busca mejorar la precisión en indonesio sin degradar el rendimiento en inglés. Según la evaluación del autor, el checkpoint mejora la precisión en indonesio de 0.6619 a 0.6831 (+2.12 puntos) respecto al base, manteniendo el rendimiento en inglés prácticamente intacto (0.7908 → 0.7930).

Es relevante como artefacto de investigación reproducible: incluye hiperparámetros completos, pins de revisión de datasets y métricas con intervalos de confianza Wilson al 95%, lo que facilita la replicación y el análisis de transferencia entre idiomas del sudeste asiático (indonesio, javanés, minangkabau, sundanés).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer decoder-only, familia `qwen3_5_text`) |
| Parámetros totales | no disponible (el recuento no está verificado; no se infiere del tamaño del repo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | indonesio (`id`) como idioma objetivo de entrenamiento; inglés como referencia de regresión |
| Licencia | MIT (según la model card) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5. El ajuste se realizó con LoRA de rango 16 (`lora_r=16`), `lora_alpha=32`, `lora_dropout=0.05` y módulos lineales completos (`all-linear`), incluyendo proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`), MLP (`gate_proj`, `up_proj`, `down_proj`) y módulos específicos de la arquitectura Qwen3.5 (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `out_proj`), lo que sugiere componentes de atención lineal o híbrida en el modelo base.

El entrenamiento usó 3 épocas, batch size 4, learning rate 2e-4 con scheduler coseno (`scheduler_num_cycles=0.5`), warmup ratio 0.03, `max_grad_norm=1.0`, `weight_decay=0.0` y `train_on_inputs=True`. El dataset de entrenamiento es `sanggusti/gsm8k-id-rft` (revisión `d5054fad`, 807 filas, cobertura 0.807). El método es RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning), una técnica de ajuste con preferencias que filtra trayectorias correctas antes de supervisar. No se especifica el número total de tokens de entrenamiento ni la composición completa del dataset más allá de las 807 filas.

## Capacidades

- Generación de texto y razonamiento aritmético en indonesio, orientado a problemas de tipo GSM8K (problemas verbales de matemáticas de primaria/secundaria).
- Razonamiento matemático multi-paso con cadenas de pensamiento (el scorer `numeric_match_locale` evalúa la respuesta numérica final con `max_tokens=2048` y temperatura 0.0).
- Transferencia parcial a otros idiomas indonesios: javanés (`jv`), minangkabau (`min`) y sundanés (`su`), aunque con precisión baja (en torno al 30%).
- Mantenimiento del rendimiento en inglés como comprobación de olvido catastrófico.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- Capacidad multilingüe limitada: entrenado en indonesio, con inglés como referencia; no hay evidencia de cobertura de otros idiomas.

## Casos de uso

- Investigación sobre ajuste fino en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (seed 11, hiperparámetros y pins documentados) para estudiar cómo el RFT-SFT con LoRA afecta al rendimiento matemático en indonesio frente al modelo base.
- Evaluación de olvido catastrófico: útil para medir si el ajuste en indonesio degrada el rendimiento en inglés, gracias a la métrica de regresión en inglés incluida (0.7908 → 0.7930).
- Estudio de transferencia entre idiomas del sudeste asiático: permite analizar la transferencia de indonesio a javanés, minangkabau y sundanés, con deltas positivos de +6.29, +3.18 y +5.76 puntos respectivamente.
- Generación de soluciones matemáticas en indonesio para conjuntos de evaluación educativa: el modelo puede producir respuestas numéricas con razonamiento paso a paso en indonesio, adecuado para prototipos de tutores matemáticos en ese idioma.
- Benchmarking de modelos pequeños (2B) en tareas de razonamiento: como referencia para comparar técnicas de ajuste (SFT, RFT, DPO) en modelos de 2B parámetros.
- Validación de pipelines de evaluación numérica localizada: el scorer `numeric_match_locale` y los intervalos Wilson al 95% permiten integrar el modelo en harness de evaluación reproducibles.
- Prototipado de asistentes matemáticos en indonesio: aunque con precisión moderada (0.6831), puede usarse en entornos de investigación o demos controladas, no en producción crítica.

## Benchmarks y rendimiento

Evaluación del autor con scorer `numeric_match_locale` (temperatura 0.0, `max_tokens=2048`, intervalos Wilson 95%, n=1319 por condición):

| Eval | Condición | Accuracy | Base | Delta |
|---|---|---|---|---|
| en | Regresión en inglés (olvido) | 0.7930 [0.770, 0.814] | 0.7908 | +0.23 |
| id | Nativo (train/eval en indonesio) | 0.6831 [0.657, 0.708] | 0.6619 | +2.12 |
| id (pro1) | Nativo en reinstanciación pro1 | 0.6626 [0.637, 0.688] | 0.6096 | +5.31 |
| jv | Pivote indonesio (entrenado en id) | 0.2980 [0.274, 0.323] | 0.2350 | +6.29 |
| min | Pivote indonesio (entrenado en id) | 0.3093 [0.285, 0.335] | 0.2775 | +3.18 |
| su | Pivote indonesio (entrenado en id) | 0.3017 [0.278, 0.327] | 0.2441 | +5.76 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamaño del repo es de 3.9 GB, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del tamaño real del modelo base Qwen3.5-2B y de la cuantización elegida.
- Opciones de despliegue: el modelo se distribuye en safetensors para `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (GSM8K-id) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + LoRA RFT-SFT) | no disponible | no disponible | 0.6831 (id nativo) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | 0.6619 (id nativo) | no disponible | Hugging Face |
| Alternativas de 2B para matemáticas en indonesio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (2B parámetros, ajustados para matemáticas en indonesio) en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope". No está pensado para uso en producción sin validación adicional.
- Precisión moderada: incluso en su idioma objetivo (indonesio), la accuracy es de 0.6831, lo que implica un 31.7% de respuestas incorrectas en GSM8K-id.
- Rendimiento muy bajo en idiomas pivote: javanés (0.2980), minangkabau (0.3093) y sundanés (0.3017) están en torno al 30%, insuficiente para aplicaciones reales.
- Riesgo de alucinación: como todo modelo generativo de 2B, puede producir razonamientos plausibles pero incorrectos; el scorer numérico solo evalúa la respuesta final, no la validez del razonamiento.
- Licencia MIT declarada en la model card, pero la licencia del modelo base `Qwen/Qwen3.5-2B` no se especifica en la información disponible; verificar compatibilidad antes de uso comercial.
- Idiomas soportados: solo indonesio como idioma de entrenamiento e inglés como referencia; no hay evidencia de cobertura de otros idiomas.
- Longitud de contexto no documentada; el ajuste se evaluó con `max_tokens=2048`, pero no se confirma la ventana real del modelo base.
- Sesgos: no se documentan análisis de sesgo; el dataset GSM8K-id puede heredar sesgos del benchmark original y de su traducción.
- El recuento de parámetros no está verificado; no se debe asumir el tamaño de pesos ni la VRAM a partir del tamaño del repo (3.9 GB).

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Datasets de evaluación: `sanggusti/gsm8k-en`, `sanggusti/gsm8k-id`, `sanggusti/gsm8k-id-pro1`, `sanggusti/gsm8k-jv`, `sanggusti/gsm8k-min`, `sanggusti/gsm8k-su` (repositorios de Hugging Face del autor)
