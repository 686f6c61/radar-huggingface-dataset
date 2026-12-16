# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r7

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-kto-r7` es un checkpoint de ajuste fino publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Se trata de un artefacto de investigación derivado de un estudio de *native preference tuning* (configuración `s01c_language_medium`) en el que se aplica KTO (Kahneman-Tversky Optimization) con LoRA sobre un conjunto de pares de preferencia en idioma sundanés (`su`), construido a partir de GSM8K.

El objetivo declarado es mejorar el rendimiento aritmético en sundanés (un idioma de bajos recursos) sin degradar el rendimiento en inglés. Según la evaluación del autor, el checkpoint sube la precisión en `su` de 0,2441 a 0,3290 (+8,49 puntos) manteniendo e incluso mejorando ligeramente el inglés (0,8014 frente a 0,7908). Es relevante para quienes investigan alineación de preferencias y ajuste multilingüe en modelos pequeños, aunque se trata de un artefacto de investigación con alcance limitado.

El repositorio ocupa 3,9 GB e incluye pesos en formato `safetensors` bajo la arquitectura `qwen3_5_text`. No se publican parámetros totales verificados ni longitud de contexto específica del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformer, según tag de la librería `transformers`); detalles internos no disponibles |
| Parametros totales | no disponible (el recuento no está verificado; el nombre del repo indica base de 2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento usó `max_length` de 3072) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sundanés (`su`) como idioma de ajuste; inglés evaluado como referencia; lista completa no disponible |
| Licencia | MIT (según frontmatter de la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y se ajusta mediante LoRA con KTO. Los módulos entrenables LoRA son `all-linear` sobre las proyecciones `o_proj`, `k_proj`, `out_proj`, `in_proj_qkv`, `in_proj_a`, `q_proj`, `v_proj`, `in_proj_b`, `gate_proj`, `up_proj`, `down_proj` e `in_proj_z`, con rango `lora_r=16`, `lora_alpha=32` y `lora_dropout=0.05`. La presencia de módulos como `in_proj_qkv`, `in_proj_a`, `in_proj_b` e `in_proj_z` es coherente con una arquitectura híbrida con componentes de atención lineal o SSM, aunque la model card no detalla la arquitectura interna.

El conjunto de datos de entrenamiento es `sanggusti/gsm8k-su-rft-pairs` (revisión `3dd765e0105497c49c4352713cac1dffc24f576e`), con 345 filas y una cobertura de 0,345. Los hiperparámetros principales son: `batch_size=4`, `per_device_batch_size=2`, `gradient_accumulation_steps=2`, `learning_rate=5e-6`, `beta=0.1`, `n_epochs=3`, `lr_scheduler_type=cosine`, `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0`, `loss_type=kto`, `train_on_inputs=True`. La semilla es 77.

## Capacidades

- Generación de texto y resolución de problemas aritméticos de tipo GSM8K, con mejora específica en sundanés.
- Razonamiento numérico con evaluador `numeric_match_locale` a temperatura 0,0 y hasta 2048 tokens de salida.
- Capacidad multilingüe limitada: ajuste en `su` y evaluación de regresión en inglés.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Las capacidades heredadas del modelo base `Qwen/Qwen3.5-2B` no están descritas en la model card del checkpoint.

## Casos de uso

- Investigación en ajuste de preferencias KTO: permite reproducir y comparar configuraciones del estudio `s01c_language_medium` con semilla 77 y dataset fijado por revisión.
- Evaluación de regresión multilingüe: útil para medir cuánto degrada o mejora un ajuste en idioma de bajos recursos el rendimiento en inglés sobre el mismo split.
- Educación matemática en sundanés: generación de soluciones paso a paso a problemas aritméticos de primaria, aprovechando la mejora de +8,49 puntos en `su`.
- Punto de partida para ajustes adicionales: el checkpoint puede servir como base para experimentos de destilación o RLHF sobre otros conjuntos en `su`.
- Análisis de artefactos de investigación: los metadatos de linaje (configs, revisiones de datos, exports de evaluación) permiten auditar el pipeline completo.
- Prototipado de asistentes en idiomas de bajos recursos: aunque con precisión limitada (0,3290 en `su`), puede integrarse en demos controladas para medir viabilidad antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Evaluación del autor con scorer `numeric_match_locale`, temperatura 0,0, `max_tokens=2048`, intervalos de Wilson al 95 %, `n=1319` en ambos casos:

| Eval | Condicion | Accuracy | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,8014 [0,779, 0,822] | 1319 | 0,7908 | +1,06 | `sanggusti/gsm8k-en@7b1298ef` |
| su | KTO nativo | 0,3290 [0,304, 0,355] | 1319 | 0,2441 | +8,49 | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El nombre del repo indica una base de 2B, pero el recuento de parámetros no está verificado y no se debe inferir VRAM a partir de él.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: compatible con `transformers` (tag de librería). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`sanggusti/gsm8k-su-...-qwen35-2b-kto-r7`) | no disponible (base 2B según nombre) | no disponible | GSM8K `su`: 0,3290; `en`: 0,8014 | MIT | Hugging Face, 63 descargas |
| `Qwen/Qwen3.5-2B` (base) | no disponible | no disponible | GSM8K `su`: 0,2441; `en`: 0,7908 | no disponible | Hugging Face |
| Otros checkpoints del estudio `s01c_language_medium` | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas externas de la misma categoría.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope".
- Precisión baja en sundanés (0,3290): no apto para producción sin validación adicional.
- Riesgo de alucinación no cuantificado; el dominio evaluado es aritmético (GSM8K), no general.
- Cobertura de datos de entrenamiento del 0,345 sobre 345 filas: conjunto pequeño, posible sobreajuste.
- Licencia MIT declarada en el frontmatter, aunque la información de Hugging Face indica "no disponible"; conviene verificar antes de uso comercial.
- Idiomas y contexto completos no documentados; el ajuste se limita a `su` con regresión en inglés.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r7
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluación `su`: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación `en`: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
