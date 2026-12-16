# sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r6

## Resumen

`gsm8k-en-s01c_language_medium-qwen35-2b-sft-r6` es un checkpoint de ajuste fino (SFT con LoRA) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste por preferencias nativo denominado `s01c_language_medium`, cuyo objetivo es medir cómo un ajuste fino en inglés sobre un conjunto de razonamiento matemático (GSM8K) afecta al rendimiento en otros idiomas de bajos recursos (indonesio, javanés, minangkabau, sundanés y banjar).

El modelo se entrenó con el método RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) usando LoRA de rango 16 sobre todos los módulos lineales, con 914 filas del dataset `sanggusti/gsm8k-en-rft` durante 3 épocas. El resultado es un artefacto de investigación con una ventana de evaluación de 1319 ejemplos por idioma y condición, y mejoras marginales sobre el modelo base en la mayoría de las métricas.

Su relevancia es académica: sirve para estudiar transferencia cross-lingual de capacidades matemáticas en modelos pequeños (2B) y para reproducir experimentos de ajuste fino con LoRA. No está pensado como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | 2B (según el nombre del checkpoint; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors, 3.9 GB) |
| Idiomas soportados | inglés (entrenamiento); evaluación en bjn, id, jv, min, su y en |
| Licencia | MIT (según la model card); el campo de licencia del repo figura como no disponible |
| Formato de pesos | safetensors |
| Librería | transformers |
| Dataset de entrenamiento | `sanggusti/gsm8k-en-rft` (914 filas, revisión `5c8d0bac`) |
| Modelo base | `Qwen/Qwen3.5-2B` |
| Método | RFT-SFT con LoRA (r=16, alpha=32, dropout=0.05, all-linear) |
| Semilla | 66 |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA fusionado o aplicado sobre `Qwen/Qwen3.5-2B`, un transformer de 2B parámetros de la familia Qwen3.5. Los módulos objetivo del LoRA incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y módulos de proyección de estado (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`), lo que sugiere que el base podría incorporar componentes de atención lineal o híbrida, aunque la model card no lo detalla.

El entrenamiento usó 3 épocas, batch size 4, learning rate 2e-4 con scheduler coseno, warmup ratio 0.03, weight decay 0.0, max_grad_norm 1.0 y `train_on_inputs=True`. El dataset es una versión RFT (Rejection Fine-Tuning) de GSM8K en inglés con 914 filas y cobertura 0.914. No se menciona RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento matemático de problemas de primaria (GSM8K) en inglés.
- Evaluación cross-lingual en banjar (bjn), indonesio (id), javanés (jv), minangkabau (min) y sundanés (su), tanto en condición nativa como round-trip.
- Scorer principal: `numeric_match_locale` con temperatura 0.0 y máximo 2048 tokens.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Soporte multilingüe limitado al conjunto de evaluación del estudio; no hay declaración de idiomas soportados en producción.

## Casos de uso

- Reproducción de experimentos de ajuste fino con LoRA: el checkpoint permite verificar los resultados del estudio `s01c_language_medium` con la misma configuración de decodificación (temperatura 0, 2048 tokens) y el scorer `numeric_match_locale`.
- Investigación en transferencia cross-lingual: comparar el delta frente al base en bjn (+1.97), id (+3.34), jv (+5.91), min (+1.74) y su (+3.64) para estudiar cómo el ajuste en inglés afecta a idiomas de bajos recursos.
- Línea base para estudios de RFT: usar el checkpoint como referencia de SFT tras RFT en GSM8K y contrastar con variantes de la serie `s01c_language_medium`.
- Evaluación de robustez numérica: el scorer `numeric_match_locale` con intervalos Wilson 95% permite medir precisión con incertidumbre estadística en 1319 ejemplos por condición.
- Análisis de round-trip: comparar la condición nativa frente a la round-trip (por ejemplo, en id 0.6952 nativo frente a 0.7271 round-trip) para estudiar efectos de traducción en la evaluación.
- Docencia y formación: ejemplo práctico de pipeline completo (dataset RFT, LoRA all-linear, scheduler coseno, evaluación con intervalos de confianza) para cursos de ajuste fino.

## Benchmarks y rendimiento

Resultados publicados en la model card (scorer `numeric_match_locale`, temperatura 0.0, max tokens 2048, intervalos Wilson 95%, n=1319 por condición):

| Eval | Condición | Accuracy | Base | Delta |
|---|---|---|---|---|
| bjn | English anchor | 0.3647 [0.339, 0.391] | 0.3450 | +1.97 |
| bjn (rt) | round-trip | 0.6338 [0.607, 0.659] | ? | ? |
| en | nativo | 0.7953 [0.773, 0.816] | 0.7908 | +0.45 |
| en (pro1) | nativo pro1 | 0.7400 [0.716, 0.763] | 0.7460 | -0.61 |
| id | English anchor | 0.6952 [0.670, 0.719] | 0.6619 | +3.34 |
| id (rt) | round-trip | 0.7271 [0.702, 0.750] | ? | ? |
| jv | English anchor | 0.2942 [0.270, 0.319] | 0.2350 | +5.91 |
| jv (rt) | round-trip | 0.6717 [0.646, 0.697] | ? | ? |
| min | English anchor | 0.2949 [0.271, 0.320] | 0.2775 | +1.74 |
| min (rt) | round-trip | 0.6543 [0.628, 0.679] | ? | ? |
| su | English anchor | 0.2805 [0.257, 0.305] | 0.2441 | +3.64 |
| su (rt) | round-trip | 0.6634 [0.637, 0.688] | ? | ? |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repo ocupa 3.9 GB en safetensors; el tamaño real de pesos no debe inferirse del recuento de parámetros sin verificar.
- GPU recomendadas: no disponible. Para un modelo de 2B, cabría esperar ejecución en GPUs consumer (RTX 3060, RTX 4090) y en A100/H100, pero la información no lo confirma.
- Cabe en consumer GPU: no confirmado en la información disponible.
- Opciones de despliegue: `transformers` (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + LoRA RFT-SFT) | 2B | no disponible | 0.7953 (nativo) | MIT (model card) | Hugging Face, 51 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | 0.7908 (nativo) | no disponible | Hugging Face |
| Otros ajustes de la serie `s01c_language_medium` | 2B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope". No está validado para producción.
- Mejoras marginales: en `en` nativo el delta es +0.45 y en `en (pro1)` es -0.61, dentro o cerca del intervalo de confianza; no hay evidencia clara de mejora en inglés.
- Rendimiento bajo en idiomas de bajos recursos: accuracy nativa de 0.28–0.36 en bjn, jv, min y su, frente a 0.79 en inglés.
- Riesgo de alucinación: no evaluado en la información disponible; el scorer `numeric_match_locale` solo mide coincidencia numérica, no corrección del razonamiento.
- Contexto e idiomas: longitud de contexto no disponible; el entrenamiento es solo en inglés y la evaluación multilingüe es limitada a cinco idiomas indonesios.
- Licencia: la model card declara MIT, pero el campo de licencia del repo figura como no disponible; conviene verificar antes de uso comercial.
- Recuento de parámetros sin verificar: el tamaño de 2B proviene del nombre del checkpoint; no debe usarse para estimar VRAM sin comprobación.
- Dataset pequeño: 914 filas de entrenamiento, lo que limita la generalización.
- Sin datos de sesgos, seguridad ni evaluación de toxicidad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Datasets de evaluación: `sanggusti/gsm8k-bjn`, `sanggusti/gsm8k-bjn-rt`, `sanggusti/gsm8k-en`, `sanggusti/gsm8k-en-pro1`, `sanggusti/gsm8k-id`, `sanggusti/gsm8k-id-rt`, `sanggusti/gsm8k-jv`, `sanggusti/gsm8k-jv-rt`, `sanggusti/gsm8k-min`, `sanggusti/gsm8k-min-rt`, `sanggusti/gsm8k-su`, `sanggusti/gsm8k-su-rt` (referenciados en la model card con revisiones fijadas)
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
