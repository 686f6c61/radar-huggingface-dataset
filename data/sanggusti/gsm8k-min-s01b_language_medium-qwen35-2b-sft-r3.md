# sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r3

## Resumen

`sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r3` es un checkpoint de ajuste fino (LoRA, método RFT-SFT) derivado del modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como artefacto de investigación. El objetivo del entrenamiento es mejorar el rendimiento en aritmética escolar (GSM8K) en idioma `min` (tag de idioma declarado en la model card, dentro de la categoría `indonesian-languages` y `low-resource`), partiendo de un conjunto de datos de 427 filas (`sanggusti/gsm8k-min-rft`, revisión `96d00c7c`).

El checkpoint se presenta como parte de un estudio de "native-preference-tuning" con configuración de serie `s01b_language_medium`, semilla 33. La evaluación publicada muestra una mejora de +8,72 puntos de precisión en `min` respecto al modelo base (0,3647 frente a 0,2775) y una degradación de -3,71 puntos en inglés (0,7536 frente a 0,7908), lo que documenta el compromiso típico de ajuste fino en un idioma de bajos recursos.

Es relevante ahora porque ejemplifica una práctica creciente: publicar checkpoints LoRA con trazabilidad completa de datos, hiperparámetros y métricas con intervalos de confianza de Wilson, lo que facilita la reproducibilidad en investigación de modelos multilingües de bajos recursos. No obstante, se declara explícitamente como artefacto de investigación, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, campo `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (el modelo base es Qwen3.5-2B; el repo ocupa 3,9 GB e incluye adaptadores LoRA) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se listan cuantizaciones publicadas) |
| Idiomas soportados | `min` declarado en la model card (categoría `indonesian-languages`); resto no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre `Qwen/Qwen3.5-2B`. La model card describe el método como RFT-SFT (LoRA) con semilla 33, dentro de la serie `s01b_language_medium`. Los hiperparámetros documentados son: `batch_size` 4, `learning_rate` 2e-4, `lora_r` 16, `lora_alpha` 32, `lora_dropout` 0,05, `n_epochs` 3, `lr_scheduler_type` cosine con `scheduler_num_cycles` 0,5, `warmup_ratio` 0,03, `weight_decay` 0,0, `max_grad_norm` 1,0 y `train_on_inputs` activado.

Los módulos objetivo del adaptador LoRA son `o_proj`, `in_proj_a`, `in_proj_qkv`, `in_proj_z`, `q_proj`, `v_proj`, `out_proj`, `down_proj`, `k_proj`, `up_proj`, `in_proj_b` y `gate_proj`, lo que cubre las proyecciones de atención y de las capas MLP. La presencia de `in_proj_a`, `in_proj_b`, `in_proj_qkv` y `in_proj_z` sugiere componentes de atención con proyecciones de estado (posiblemente atención lineal o híbrida), aunque la model card no detalla la arquitectura interna del modelo base.

El conjunto de entrenamiento es `sanggusti/gsm8k-min-rft` (revisión `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`), con 427 filas y una cobertura declarada de 0,427. No se documenta el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo fases adicionales de RLHF o DPO más allá del esquema RFT-SFT.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento aritmético y resolución de problemas matemáticos de tipo GSM8K, con mejora medida en el idioma `min`.
- Ajuste orientado a preferencias mediante RFT-SFT, según la model card.
- Soporte multilingüe limitado: el entrenamiento se centra en `min`; el rendimiento en inglés se degrada respecto al base.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Investigación en ajuste fino multilingüe de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla, datos y métricas fijados) para estudiar el compromiso entre rendimiento en el idioma objetivo y olvido catastrófico en inglés.
- Evaluación de métodos de preferencia (RFT-SFT, LoRA): el modelo permite replicar el experimento `s01b_language_medium` y comparar variantes de hiperparámetros o conjuntos de datos.
- Experimentos de aritmética escolar en `min`: útil para medir la ganancia de precisión (+8,72 puntos sobre el base) en tareas GSM8K dentro de ese idioma.
- Estudio de olvido catastrófico: la caída de -3,71 puntos en inglés documentada en la model card lo convierte en un caso de análisis para técnicas de mitigación (replay de datos, regularización).
- Base para ajustes posteriores: al ser un adaptador LoRA sobre Qwen3.5-2B con licencia MIT, puede servir como punto de partida para experimentos adicionales de la misma serie.
- Docencia y formación en ingeniería de modelos: ejemplo completo de model card con trazabilidad de revisiones de dataset, hiperparámetros y métricas con intervalos de confianza.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale` (métrica primaria), decodificación con temperatura 0,0 y máximo de 2048 tokens. Intervalos de confianza de Wilson al 95 %. La referencia base es el modelo base fijado, evaluado en el mismo split.

| Evaluación | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés (comprobación de olvido) | 0,7536 [0,730, 0,776] | 1319 | 0,7908 | -3,71 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Nativo (idioma de entrenamiento y evaluación coinciden) | 0,3647 [0,339, 0,391] | 1319 | 0,2775 | +8,72 | `sanggusti/gsm8k-min@d468efb6` |
| min (pro1) | Nativo sobre la reinstanciación pro1 | 0,3298 [0,305, 0,356] | 1319 | 0,2418 | +8,79 | `sanggusti/gsm8k-min-pro1@8734bdeb` |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa del modelo base Qwen3.5-2B (no verificada en la información proporcionada), un modelo de 2B parámetros en fp16 suele requerir del orden de 4-6 GB de VRAM, y en cuantizaciones de 4 bits aproximadamente 1,5-2,5 GB; estos valores son estimaciones generales y no datos del autor.
- GPU recomendadas: no disponible. El tamaño del modelo base (2B) sugiere que cabría en GPU de consumo, pero la model card no lo confirma.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: la librería declarada es `transformers`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la información proporcionada. Como referencia estructural, el propio modelo base `Qwen/Qwen3.5-2B` actúa como línea base en las tres evaluaciones de la model card (precisión 0,7908 en inglés, 0,2775 en `min` y 0,2418 en `min pro1`). No se conocen otros checkpoints comparables de la misma serie en la información disponible.

| Modelo | Parámetros | Contexto | Precisión `min` | Precisión `en` | Licencia |
|---|---|---|---|---|---|
| Este checkpoint (LoRA sobre Qwen3.5-2B) | No disponible (base 2B) | No disponible | 0,3647 | 0,7536 | MIT |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre del modelo) | No disponible | 0,2775 | 0,7908 | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo declara explícitamente ("Research artifact; see the study reports for scope"); no está validado para uso en producción.
- Olvido catastrófico en inglés: la precisión en inglés cae 3,71 puntos respecto al base (0,7536 frente a 0,7908), con intervalos de Wilson que no se solapan, lo que indica una degradación estadísticamente apreciable.
- Rendimiento absoluto bajo en `min`: 0,3647 de precisión, insuficiente para aplicaciones que requieran fiabilidad alta en aritmética.
- Cobertura de datos limitada: el conjunto de entrenamiento tiene 427 filas y cobertura declarada de 0,427; el riesgo de sobreajuste y de generalización pobre es relevante.
- Idiomas: solo se declara `min`; el comportamiento en otros idiomas distintos del inglés no está documentado.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado en la información disponible; en tareas aritméticas, la precisión del 36,5 % implica una tasa de error elevada.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` puede tener condiciones propias que no se detallan en la información proporcionada; conviene verificar la licencia del base antes de uso comercial.
- Contexto máximo y comportamiento con entradas largas: no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación (min pro1): https://huggingface.co/datasets/sanggusti/gsm8k-min-pro1
