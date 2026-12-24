# sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r2

## Resumen

`sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r2` es un checkpoint de ajuste fino (SFT con adaptadores LoRA) derivado del modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti como parte de un estudio de investigación sobre *native-preference-tuning* (serie `s01b_language_medium`, semilla 22). El modelo se entrena sobre el submúltiplo `sanggusti/gsm8k-en-rft` (914 filas) para resolver problemas aritméticos verbalizados de tipo GSM8K en inglés, evaluándose después tanto en inglés como en lenguas de Indonesia (indonesio, javanés, minang y sundanés) para medir transferencia *cross-lingual*.

Técnicamente, el checkpoint conserva la arquitectura text-only `qwen3_5_text` del base, con adaptadores LoRA de rango 16 (`lora_alpha=32`, dropout 0.05) aplicados a todos los módulos lineales, incluidos los específicos de atención no-estándar (`in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`) que apuntan a una mezcla de atención/SSM en el bloque `qwen3_5` (tipo híbrido, aunque la model card no lo documenta explícitamente). La ventana de contexto no se declara en la información disponible.

Su relevancia es limitada y de carácter estrictamente experimental: aporta +0.30 puntos sobre el base en GSM8K-en (0.7938 vs 0.7908, n=1319) y ligeras ganancias en inglés-aplicado-a-indonesio (+3.11 pp en `id`, +4.17 pp en `jv`), lo que sugiere un efecto modesto de transferencia positiva entre lenguas bajo un dataset muy pequeño. Se distribuye con licencia MIT y pesos en `safetensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (tags: `transformers`, `qwen3_5_text`); bloque híbrido con proyecciones `in_proj_{a,b,qkv,z}` — detalles internos no disponibles |
| Parametros totales | No disponible (tag `base_model:Qwen/Qwen3.5-2B`; el recuento no está verificado en la ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (el repo solo contiene `safetensors`; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | `en` declarado en la model card y en la cabecera `language: [en]`; evaluación *zero-shot* en `id`, `jv`, `min`, `su` (no listados como idiomas oficiales del modelo) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (repo `transformers`, 3.9 GB) |
| Metodo de ajuste | LoRA (`r=16`, `alpha=32`, `dropout=0.05`, `all-linear`), SFT sobre RFT, 3 épocas, `lr=2e-4`, `cosine` con `0.5` ciclos, `warmup_ratio=0.03`, `batch_size=4`, semilla 22 |
| Dataset | `sanggusti/gsm8k-en-rft@5c8d0bac` — 914 filas, cobertura 0.914 |
| Descargas / likes | 93 descargas / 0 likes (a fecha de consulta) |
| Creado / actualizado | 2026-12-07 / 2026-12-21 |

## Arquitectura y entrenamiento

El modelo es un checkpoint de texto derivado de `Qwen/Qwen3.5-2B` mediante SFT con adaptadores LoRA. Los módulos objetivo listados (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`) corresponden al stack Transformer estándar, mientras que los módulos `in_proj_a`, `in_proj_b`, `in_proj_qkv` e `in_proj_z` apuntan a proyecciones de un bloque de atención/SSM híbrido — su naturaleza exacta no se documenta en la model card. No se declara la longitud de contexto, la composición del preentrenamiento ni si hubo fases de RLHF/DPO posteriores.

El entrenamiento consiste en un SFT (3 épocas) sobre 914 ejemplos de `sanggusti/gsm8k-en-rft` (revisión fijada, cobertura 0.914), con `train_on_inputs=True`, `max_grad_norm=1.0` y `weight_decay=0.0`. La evaluación se hace con decodificación `temperature=0.0`, `max_tokens=2048` y puntuación mediante `numeric_match_locale`, con intervalos de confianza de Wilson al 95 %. Los datos de entrenamiento provienen del estudio de *native preference tuning* de la serie `s01b_language_medium` y se combinan con evaluaciones *round-trip* (rt) para medir la transferencia entre lenguas.

## Capacidades

- Generación de texto conversacional en inglés (`pipeline: text-generation`).
- Razonamiento aritmético verbalizado (GSM8K: problemas de varias operaciones con solución numérica final).
- Evaluación *zero-shot* en lenguas de Indonesia (indonesio, javanés, minang, sundanés) hasta cierto grado: el modelo mantiene puntuaciones ~0.65–0.74 en los splits *round-trip*, aunque no se ha entrenado explícitamente para ellas.
- Capacidad de seguimiento de formato numérico estricto para evaluación automática (`numeric_match_locale`).
- No dispone de *tool calling*, *function calling* ni soporte de agentes documentado.
- Sin capacidades multimodales (visión, audio) ni *thinking mode* explícito en la información disponible.
- **No disponible**: capacidades de código, matemáticas simbólicas avanzadas, o cualquier habilidad específica más allá del dominio GSM8K.

## Casos de uso

- **Evaluación de transferencia cross-lingual**: usar el modelo como *baseline* en un banco de pruebas para medir el efecto del SFT en inglés sobre el rendimiento en lenguas de Indonesia (indonesio, javanés, minang, sundanés). Adecuado porque el estudio publica *round-trip* y anclajes base frente a checkpoint.
- **Investigación sobre *native-preference-tuning***: reproducir experimentos de ajuste con LoRA en dominios aritméticos usando la configuración exacta del repo (`r=16`, `alpha=32`, 3 épocas).
- **Evaluación comparativa de checkpoints por semilla**: integrar el checkpoint en pipelines que comparen variantes (misma serie `s01b_language_medium`, distintas semillas) bajo métrica `numeric_match_locale`.
- **Prototipado de razonamiento aritmético en inglés**: uso en juguete para problemas similares a GSM8K, como apoyo a un tutor o generador de explicaciones paso a paso, dado que el modelo alcanza ~0.79 en la tarea objetivo.
- **Sanity check de modelos pequeños**: incluir el modelo como punto de comparación de modelos de 2B en estudios *in-house* sobre razonamiento verbalizado en lenguas de Indonesia.
- **Benchmark de entrenamiento con datos reducidos**: usar el repo como plantilla (configuración LoRA, `train_on_inputs=True`, revisión fijada) para entrenar y evaluar modelos con menos de 1.000 ejemplos.

## Benchmarks y rendimiento

Evaluaciones declaradas en la model card (scorer `numeric_match_locale`, `temperature=0.0`, `max_tokens=2048`, n=1319, intervalos Wilson 95 %):

| Eval | Condicion | Accuracy | Base | Delta (pp) |
|---|---|---|---|---|
| `en` | native (train y eval en inglés) | 0.7938 [0.771, 0.815] | 0.7908 | +0.30 |
| `en (pro1)` | native, re-instantiation `pro1` | 0.7498 [0.726, 0.772] | 0.7460 | +0.38 |
| `id` | English anchor | 0.6929 [0.668, 0.717] | 0.6619 | +3.11 |
| `id (rt)` | round-trip | 0.7430 [0.719, 0.766] | no disponible | no disponible |
| `jv` | English anchor | 0.2767 [0.253, 0.301] | 0.2350 | +4.17 |
| `jv (rt)` | round-trip | 0.6717 [0.646, 0.697] | no disponible | no disponible |
| `min` | English anchor | 0.2957 [0.272, 0.321] | 0.2775 | +1.82 |
| `min (rt)` | round-trip | 0.6482 [0.622, 0.674] | no disponible | no disponible |
| `su` | English anchor | 0.2608 [0.238, 0.285] | 0.2441 | +1.67 |
| `su (rt)` | round-trip | 0.6785 [0.653, 0.703] | no disponible | no disponible |

Los deltas sobre el base en `en` (+0.30 pp) caen dentro del intervalo de confianza de la propia métrica; las ganancias más grandes se observan en `jv` en formato *English anchor* (+4.17 pp), aunque la precisión absoluta es baja (0.2767). No se publican resultados de benchmarks generalistas (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no calculable con los datos de la ficha (tamaño declarado del repo 3.9 GB en `safetensors`; el número de parámetros no está verificado). Como referencia, un modelo 2B en fp16 consume ~4 GB de VRAM antes de KV cache; en int8 ~2 GB; en int4 ~1 GB. **No verificado en la ficha**.
- **GPU recomendadas**: no especificadas en la model card.
- **Consumer GPU**: no confirmable sin contar parámetros verificados. En base a los 3.9 GB del repo *safetensors*, una RTX 3060 12 GB o RTX 4060 8 GB deberían ser suficientes en la práctica, pero no es un dato declarado por el autor.
- **Opciones de despliegue**: `transformers` (declarado en la cabecera). No se publican cuantizaciones GGUF, AWQ ni GPTQ, por lo que `llama.cpp`/`Ollama` requieren cuantizar a partir de `safetensors`. vLLM y TGI no están confirmados en la ficha.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r2` | No disponible (base 2B) | No disponible | MIT | HF (93 descargas) | Checkpoint experimental SFT-LoRA |
| `Qwen/Qwen3.5-2B` (base) | 2B (según nombre) | No disponible | MIT (según modelo base) | HF oficial | Modelo base; el checkpoint del estudio parte de él |
| Alternativa de 2B ajustada a razonamiento (e.g. Qwen2.5-Math small, Gemma 2 2B) | 2B | 8k–32k | Variable | HF | Comparativa directa no disponible en la información proporcionada |

No se dispone en la información proporcionada de resultados de benchmarks generales para establecer una comparativa de rendimiento frente a modelos de tamaño similar.

## Limitaciones y advertencias

- **Artefacto de investigación**: la propia model card lo marca como *Research artifact* y remite a los informes del estudio para el alcance válido.
- **Mejora marginal en la tarea objetivo**: el delta de +0.30 pp en `en` está dentro del intervalo de confianza; no debe interpretarse como una mejora significativa de capacidad.
- **Sesgos**: no se documentan análisis de sesgo. El entrenamiento sobre GSM8K en inglés sesga el modelo hacia problemas aritméticos de estilo anglosajón y no se ha medido en dominios generales.
- **Riesgo de alucinación**: sin evaluación. Los modelos de ~2B ajustados con datos sintéticos suelen producir razonamientos plausibles pero incorrectos. La puntuación de evaluación se basa en coincidencia numérica exacta (`numeric_match_locale`), no en validez del proceso.
- **Limitaciones de idioma**: solo `en` está declarado; el rendimiento en `min` (0.2957) y `su` (0.2608) en formato *anchor* es muy bajo y no apto para producción.
- **Restricciones de licencia**: MIT, sin restricciones específicas de uso comercial declaradas en la ficha, pero al ser artefacto de investigación sin garantías, su uso productivo no está recomendado por el autor.
- **Caveat de producción**: el repo tiene 3.9 GB y `base_model` con `adapter:Qwen/Qwen3.5-2B`; conviene verificar si los pesos publicados son el base fusionado o solo adaptadores LoRA antes de intentar cargar el modelo directamente.
- **Datos no disponibles**: número exacto de parámetros, contexto, cuantizaciones, benchmarks generales, latencia y throughput.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Paper / blog / repositorio del estudio: no disponible en la información proporcionada.
