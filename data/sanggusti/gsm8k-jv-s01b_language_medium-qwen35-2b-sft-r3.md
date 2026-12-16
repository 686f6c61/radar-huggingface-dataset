# sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r3

## Resumen

`sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r3` es un checkpoint de ajuste fino con LoRA sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como artefacto de investigación dentro de un estudio de "native-preference-tuning" (configuración de serie `s01b_language_medium`, semilla 33). El objetivo concreto es mejorar el rendimiento en razonamiento matemático de escuela primaria en javanés (`jv`), un idioma de bajos recursos, mediante RFT-SFT (rejection fine-tuning seguido de supervisión) sobre un conjunto de 395 filas de `sanggusti/gsm8k-jv-rft`.

El modelo es relevante porque documenta de forma explícita el compromiso típico del ajuste fino multilingüe en modelos pequeños: gana 5,38 puntos de precisión en javanés respecto al base (0,2889 frente a 0,2350 sobre 1319 ejemplos) a costa de una pérdida de 2,50 puntos en inglés (0,7657 frente a 0,7908), un "olvido" medido de forma controlada. Es, por tanto, un caso de estudio útil sobre cómo se degrada el rendimiento multilingüe al especializar un modelo de 2B en una lengua de bajos recursos.

El repositorio ocupa 3,9 GB y se distribuye en formato safetensors con arquitectura `qwen3_5_text` y librería `transformers`. La model card declara licencia MIT y el tag de pipeline `text-generation`, pero no detalla la longitud de contexto, los tipos de cuantización ni el número exacto de parámetros del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen3_5_text` (familia Qwen3.5), ajustado con LoRA sobre `Qwen/Qwen3.5-2B` |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; el nombre del base indica 2B) |
| Parametros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanés (`jv`) como idioma de entrenamiento declarado; el base Qwen3.5-2B es multilingüe, pero el checkpoint no declara lista de idiomas |
| Licencia | MIT (según la model card) |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 con arquitectura de transformer de texto (`qwen3_5_text`). Sobre él se aplicó un ajuste fino con LoRA de rango 16 (`lora_r: 16`), `lora_alpha: 32`, `lora_dropout: 0.05` y módulos lineales completos (`all-linear`), incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones `in_proj_*` y `out_proj` propias de la arquitectura. El entrenamiento usó `batch_size: 4`, tasa de aprendizaje 0,0002 con scheduler coseno (`scheduler_num_cycles: 0.5`), `warmup_ratio: 0.03`, 3 épocas, `max_grad_norm: 1.0`, `weight_decay: 0.0` y `train_on_inputs: True`.

Los datos de entrenamiento son el dataset `sanggusti/gsm8k-jv-rft` (revisión `a3b0e16186670095c6ac4dccea555bd194ee2491`), con 395 filas y una cobertura declarada de 0,395. El método se etiqueta como RFT-SFT (rejection fine-tuning más supervisión). La evaluación se realizó con el scorer `numeric_match_locale`, decodificación determinista (temperatura 0,0), máximo de 2048 tokens e intervalos de confianza de Wilson al 95 %. No se documentan en la información disponible innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento matemático de nivel GSM8K en javanés, con mejora medida de +5,38 puntos sobre el base.
- Razonamiento aritmético de varios pasos orientado a problemas de primaria (el dataset de entrenamiento deriva de GSM8K).
- Capacidad multilingüe heredada del base Qwen3.5-2B, aunque el ajuste se centra en javanés y provoca olvido parcial en inglés.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la información disponible.
- No se documenta modo de razonamiento explícito (etiquetas think), visión, audio ni otras modalidades.
- Decodificación determinista validada a temperatura 0,0 con hasta 2048 tokens de salida.

## Casos de uso

- Investigación sobre ajuste fino en lenguas de bajos recursos: sirve como checkpoint de referencia para medir cuánto gana el javanés y cuánto pierde el inglés al especializar un modelo de 2B con LoRA sobre 395 ejemplos.
- Evaluación de compromiso multilingüe (catastrophic forgetting): el par de métricas en inglés y javanés permite cuantificar el olvido de forma reproducible con el scorer `numeric_match_locale`.
- Tutoría matemática en javanés para problemas de primaria: el modelo puede resolver problemas aritméticos de varios pasos del estilo GSM8K en ese idioma, aunque con precisión limitada (≈29 %).
- Generación de datos sintéticos en javanés: puede usarse para producir borradores de soluciones matemáticas que luego se filtran por coincidencia numérica y se incorporan a pipelines de RFT.
- Línea base para experimentos de preferencia y RFT: al estar documentados los hiperparámetros, la semilla y las revisiones de datos, es replicable como punto de partida en estudios comparativos.
- Despliegue ligero en entornos con recursos limitados: al derivar de un base de 2B, el checkpoint es viable en GPUs de consumo para tareas de generación de texto en javanés, siempre que se acepte la precisión reducida.

## Benchmarks y rendimiento

Resultados publicados en la model card (scorer `numeric_match_locale`, temperatura 0,0, máx. 2048 tokens, intervalos Wilson al 95 %):

| Evaluación | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0,7657 [0,742; 0,788] | 1319 | 0,7908 | -2,50 |
| jv | Nativo (entrenamiento y evaluación en el mismo idioma) | 0,2889 [0,265; 0,314] | 1319 | 0,2350 | +5,38 |
| jv (pro1) | Nativo sobre la reinstanciación pro1 | 0,2646 [0,241; 0,289] | 1319 | 0,2085 | +5,61 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia cualitativa, el base es de 2B parámetros y el repositorio ocupa 3,9 GB en safetensors, lo que sugiere que en fp16 rondaría los 4-5 GB de VRAM; no se debe inferir un valor exacto a partir del recuento de parámetros no verificado.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño del base, cabría esperar viabilidad en GPUs de consumo (por ejemplo, RTX 3060/4060/4090) y en GPUs de datacenter (A100, H100) para mayor throughput, pero esto no está confirmado por el autor.
- Cabe en GPU de consumo: probable por el tamaño del base (2B), pero no confirmado en la información disponible.
- Opciones de despliegue: `transformers` (librería declarada). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + LoRA RFT-SFT) | Base 2B (no verificado) | No disponible | 0,2889 (nativo) | MIT | Hugging Face, 71 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B | No disponible | 0,2350 (nativo) | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie `s01b_language_medium` | Base 2B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de otros autores en la misma tarea (GSM8K en javanés).

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo etiqueta como "Research artifact" y remite a los informes del estudio para conocer su alcance; no está pensado para producción.
- Precisión baja en la tarea objetivo: 0,2889 en javanés nativo, lejos de ser fiable para uso real en tutoría o evaluación automática.
- Olvido en inglés: pierde 2,50 puntos respecto al base (0,7657 frente a 0,7908), lo que indica degradación de capacidades multilingües tras el ajuste.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; en tareas matemáticas la coincidencia numérica estricta del scorer sugiere que las respuestas incorrectas se penalizan, pero no se reporta tasa de alucinación.
- Limitaciones de contexto e idioma: la longitud de contexto no está declarada y el ajuste se centra en javanés; el rendimiento en otros idiomas distintos del inglés y el javanés no se evalúa.
- Restricciones de licencia: la model card declara MIT, pero la información de Hugging Face indica "licencia no disponible"; conviene verificar la licencia efectiva antes de uso comercial.
- Caveat de producción: el recuento de parámetros no está verificado y no se documentan requisitos de hardware, cuantizaciones ni opciones de despliegue optimizadas.
- Datos de entrenamiento pequeños (395 filas, cobertura 0,395), lo que limita la generalización más allá de la distribución de GSM8K en javanés.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación javanés pro1: https://huggingface.co/datasets/sanggusti/gsm8k-jv-pro1
