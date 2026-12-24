# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r1

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r1` es un checkpoint de ajuste fino (LoRA, RFT-SFT) derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario sanggusti como artefacto de investigación dentro de un estudio de "native-preference-tuning" (configuración `s01c_language_medium`, semilla 11). El modelo está orientado al idioma `min` (minangkabau) y se ha entrenado sobre el dataset `sanggusti/gsm8k-min-rft` (427 filas, revisión fijada en la model card).

El objetivo declarado es evaluar técnicas de ajuste con preferencias y SFT en un escenario de bajos recursos lingüísticos, usando como banco de evaluación una versión en `min` de GSM8K (`sanggusti/gsm8k-min`). No es un modelo de propósito general ni un lanzamiento de producción: la propia model card lo etiqueta como "research artifact".

Su relevancia es metodológica más que de rendimiento: documenta hiperparámetros completos (LoRA r=16, alpha=32, 3 épocas, lr 2e-4, módulos all-linear) y una métrica de exactitud numérica (`numeric_match_locale`) con intervalos de Wilson, lo que permite reproducir y comparar variantes del estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajustado mediante LoRA sobre `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3B (modelo base Llama-3.2-3B-Instruct); el adaptador LoRA no se detalla en número de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del base Llama-3.2-3B-Instruct, no confirmada en la card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `min` (minangkabau), según el campo `language` de la model card; el resto no está documentado |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería `transformers`); tamaño del repo 6,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3.000 millones de parámetros, y aplica un ajuste fino supervisado con LoRA (RFT-SFT). Los módulos objetivo del adaptador son `gate_proj`, `v_proj`, `up_proj`, `q_proj`, `k_proj`, `down_proj` y `o_proj` (all-linear), con rango `lora_r=16`, `lora_alpha=32` y `lora_dropout=0.05`. El entrenamiento usa `batch_size=4`, `learning_rate=0.0002`, planificador coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0`, `min_lr_ratio=0.0`, 3 épocas y `train_on_inputs=True`.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-min-rft` (revisión `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`), con 427 filas y una cobertura declarada de 0,427. No se documenta en la información disponible el número total de tokens, la composición completa del dataset, ni si hubo fases adicionales de RLHF o DPO más allá del esquema RFT-SFT indicado. Tampoco se describe ninguna innovación técnica específica (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional en formato instruct, heredada del modelo base Llama-3.2-3B-Instruct.
- Resolución de problemas aritméticos de estilo GSM8K en idioma `min`, evaluada con el scorer `numeric_match_locale` (temperatura 0.0, máximo 2048 tokens).
- Soporte de ajuste con preferencias (RFT-SFT) como técnica de entrenamiento documentada.
- Capacidades multilingües: limitadas al idioma `min` según la model card; no se documentan otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, visión ni modo de razonamiento extendido (etiquetas think) en la información proporcionada.

## Casos de uso

- Investigación en ajuste con preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 11, configuración `s01c_language_medium`) frente a otras variantes del mismo estudio.
- Evaluación de técnicas LoRA en modelos de 3B: permite medir el efecto de RFT-SFT sobre un banco aritmético traducido a `min` con métrica de coincidencia numérica.
- Reproducción de experimentos: los hiperparámetros y la revisión del dataset están fijados en la model card, lo que facilita replicar el entrenamiento en un entorno `transformers`.
- Estudio de transferencia lingüística: analizar cuánto conocimiento aritmético del modelo base se conserva tras el ajuste en un idioma de bajos recursos.
- Generación de respuestas numéricas en `min` para prototipos de evaluación offline, no para servicio en producción.
- Base para experimentos de continuación (más épocas, otros datasets, otras semillas) dentro de la misma línea de investigación.

## Benchmarks y rendimiento

La model card reporta una única evaluación, con scorer `numeric_match_locale` (temperatura 0.0, máximo 2048 tokens) e intervalos de confianza de Wilson al 95%:

| Eval | Condición | Exactitud | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| min | native, contrast base | 0,3935 [0,367; 0,420] | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |

No se proporcionan valores de referencia del modelo base ni deltas, y no hay resultados de MMLU, HumanEval, GSM8K estándar ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el tamaño del repo es de 6,5 GB, pero la card no detalla el tamaño de los pesos ni el formato de cuantización.
- GPU recomendadas: no disponibles; al tratarse de un modelo de 3B, cabría esperar ejecución en GPUs de consumo, pero esto no está confirmado en la información disponible.
- Opciones de despliegue: la librería declarada es `transformers`; las etiquetas incluyen `text-generation-inference` y `endpoints_compatible`, por lo que se sugiere compatibilidad con TGI y endpoints, aunque no se documentan instrucciones de despliegue.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r1` | 3B (base) + LoRA | No disponible | 0,3935 en `gsm8k-min` (n=1319) | MIT | Hugging Face (127 descargas) |
| `meta-llama/Llama-3.2-3B-Instruct` (modelo base) | 3B | No disponible en esta ficha | No reportado en la card | Licencia Llama 3.2 | Hugging Face |
| Otras variantes del estudio `s01c_language_medium` | 3B (base) + LoRA | No disponible | No disponible | MIT (según esta card) | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (ajuste en lenguas de bajos recursos) más allá del propio modelo base.

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo declara explícitamente ("Research artifact; see the study reports for scope"), por lo que no está pensado para uso en producción.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada; el modelo base Llama-3.2-3B-Instruct puede generar contenido incorrecto y el ajuste no documenta mitigaciones.
- Limitaciones de contexto e idioma: el alcance lingüístico declarado es únicamente `min`; no se documentan otros idiomas ni longitud de contexto efectiva tras el ajuste.
- Restricciones de licencia: la licencia del checkpoint es MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia de Llama, cuyos términos pueden aplicar al uso combinado; conviene revisarlos antes de un uso comercial.
- Cobertura de datos limitada: 427 filas de entrenamiento y cobertura 0,427, lo que restringe la generalización.
- Evaluación parcial: solo se reporta una métrica en un único benchmark y sin referencia del modelo base, lo que impide cuantificar la mejora real del ajuste.
- No se documentan cuantizaciones ni requisitos de hardware, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Resultado de búsqueda web no relacionado con el modelo (app de vocabulario de marketing en Google Play): https://play.google.com/store/apps/details?id=com.fenls.wordsmarketingenglishandpr&hl=en-US
