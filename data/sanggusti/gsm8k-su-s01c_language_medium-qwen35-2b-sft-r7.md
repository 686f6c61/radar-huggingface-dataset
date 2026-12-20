# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r7

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-sft-r7` es un checkpoint de ajuste fino LoRA publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de "native preference tuning" (configuración de serie `s01c_language_medium`, semilla 77) orientado a mejorar el razonamiento matemático en idioma sundanés (`su`), una lengua de bajos recursos de Indonesia. El método empleado es RFT-SFT (rejection fine-tuning seguido de supervisión fine-tuning) con LoRA sobre un conjunto de 390 filas del dataset `sanggusti/gsm8k-su-rft`.

El modelo resuelve un problema concreto: la degradación del rendimiento aritmético de modelos multilingües pequeños cuando se evalúan en idiomas de bajos recursos. Con solo 2B parámetros de base, el checkpoint reporta una mejora de +3,26 puntos de precisión en sundanés nativo (de 0,2441 a 0,2767) y de +5,61 puntos en la re-instanciación `pro1`, a costa de una pérdida de -2,50 puntos en inglés (de 0,7908 a 0,7657), lo que evidencia el compromiso de olvido catastrófico típico de este tipo de ajustes.

Es relevante ahora porque documenta de forma reproducible y con intervalos de confianza Wilson un experimento de ajuste en un idioma de bajos recursos sobre un modelo de 2B, con hiperparámetros, revisiones de dataset y condiciones de evaluación explícitas. El tamaño del repositorio es de 3,9 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`), con adaptadores LoRA sobre módulos lineales |
| Parametros totales | No disponible (alcance del recuento sin verificar; no inferir del tamaño de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `su` (sundanés) como idioma de entrenamiento; evaluación también en inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con tipo de modelo `qwen3_5_text`. El ajuste se realiza mediante LoRA con rango `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y `lora_trainable_modules=all-linear`, aplicado sobre los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a` y `out_proj`. La presencia de módulos `in_proj_*` sugiere componentes de atención lineal o híbrida en el modelo base, aunque no se detalla en la información disponible.

El entrenamiento usa 390 filas del dataset `sanggusti/gsm8k-su-rft` (revisión `aea949aa550a4a515552406caf98c40807848b02`), con `batch_size=4`, `learning_rate=0.0002`, 3 épocas, scheduler coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0` y `train_on_inputs=True`. El método se denomina RFT-SFT (rejection fine-tuning seguido de SFT) y se enmarca en un estudio de preference tuning nativo. No se especifica el número total de tokens de entrenamiento ni la composición completa del dataset más allá del recuento de filas.

## Capacidades

- Generación de texto conversacional en sundanés e inglés, con pipeline `text-generation`.
- Razonamiento matemático de tipo GSM8K (problemas aritméticos de varios pasos), evaluado con el scorer `numeric_match_locale` a temperatura 0.0 y máximo de 2048 tokens.
- Ajuste específico para idioma de bajos recursos (`su`), con mejora medida frente al modelo base en la misma partición de evaluación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada (solo se documenta razonamiento matemático de varios pasos).
- Capacidades multilingües: limitadas a `su` como idioma de entrenamiento y `en` como comprobación de regresión; no se documentan otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Evaluación de investigación en ajuste de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 77, revisión de dataset fijada) para medir el efecto de RFT-SFT con LoRA en un idioma de bajos recursos frente al modelo base.
- Tutoría matemática en sundanés: el modelo puede resolver problemas aritméticos de varios pasos en `su` con una precisión reportada del 27,67 % en GSM8K-su, adecuado para prototipos de asistencia educativa en escuelas locales.
- Análisis de olvido catastrófico: la caída de -2,50 puntos en inglés permite estudiar el compromiso entre especialización lingüística y retención de capacidades generales en modelos de 2B.
- Generación de datos sintéticos en sundanés: el modelo puede producir soluciones paso a paso en `su` para ampliar datasets de entrenamiento, dado que fue ajustado con RFT sobre ese formato.
- Punto de partida para ajustes posteriores: al ser un adaptador LoRA sobre Qwen3.5-2B con licencia MIT, puede servir como base para experimentos de DPO o RLHF en otros idiomas de Indonesia.
- Benchmarking de cuantización: con 2B parámetros de base, es un candidato para medir la degradación de precisión aritmética bajo cuantizaciones de 4 y 8 bits en idiomas de bajos recursos.
- Validación de pipelines de evaluación multilingüe: el scorer `numeric_match_locale` y los intervalos Wilson documentados permiten reutilizar el checkpoint como caso de prueba en infraestructura de evaluación.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresión en inglés (comprobación de olvido) | 0,7657 [0,742; 0,788] | 1319 | 0,7908 | -2,50 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Nativo (idioma de entrenamiento y evaluación coinciden) | 0,2767 [0,253; 0,301] | 1319 | 0,2441 | +3,26 | `sanggusti/gsm8k-su@f1708e79` |
| su (pro1) | Nativo sobre la re-instanciación pro1 | 0,2661 [0,243; 0,291] | 1319 | 0,2100 | +5,61 | `sanggusti/gsm8k-su-pro1@3dfc5940` |

Los intervalos son Wilson al 95 %. La decodificación es greedy (temperatura 0.0) con máximo de 2048 tokens y scorer `numeric_match_locale`. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo base tiene 2B parámetros y el repositorio ocupa 3,9 GB; en fp16 el peso del modelo base rondaría los 4 GB, pero el dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; por el tamaño del repositorio (3,9 GB) es plausible en GPUs de consumo con 8 GB o más, pero no se documenta.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles (`endpoints_compatible` en los tags). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K-su | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-su-s01c_language_medium-qwen35-2b-sft-r7 | Base 2B (LoRA) | No disponible | 0,2767 (su nativo) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0,2441 (su nativo) | No disponible | Hugging Face |
| Alternativas de ajuste en idiomas de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es frente al propio modelo base, que es la referencia natural. No se dispone de datos de otros modelos ajustados en sundanés para una comparativa externa.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "research artifact" y remite a los informes del estudio para el alcance; no está validado para producción.
- Olvido catastrófico: la precisión en inglés cae 2,50 puntos respecto al base, lo que indica pérdida de capacidades generales tras el ajuste.
- Precisión absoluta baja: 27,67 % en GSM8K-su nativo, lejos de ser fiable para uso directo en producción sin verificación humana.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información proporcionada; en tareas aritméticas de varios pasos el riesgo es relevante dado el bajo porcentaje de acierto.
- Limitaciones de contexto e idioma: solo se documenta `su` como idioma de entrenamiento y `en` como regresión; no hay datos de longitud de contexto ni de otros idiomas.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia que debe verificarse por separado antes de uso comercial.
- Caveat de producción: el checkpoint es un adaptador LoRA; su despliegue requiere cargar el modelo base y aplicar los adaptadores, y no se documentan instrucciones de fusión ni de cuantización.
- Datos de entrenamiento limitados: solo 390 filas, lo que limita la generalización más allá de la distribución de GSM8K-su.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluación (su): https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación (su pro1): https://huggingface.co/datasets/sanggusti/gsm8k-su-pro1
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
