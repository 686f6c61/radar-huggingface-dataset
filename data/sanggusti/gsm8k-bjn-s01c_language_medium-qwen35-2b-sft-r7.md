# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r7

## Resumen

`sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r7` es un checkpoint de ajuste fino (LoRA, método RFT-SFT) derivado del modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de ajuste fino con preferencias nativas sobre lenguas de bajos recursos de Indonesia. El modelo está especializado en la lengua banjar (`bjn`) y en la resolución de problemas aritméticos del conjunto GSM8K traducido a ese idioma.

El objetivo del checkpoint es medir cuánto mejora el rendimiento en una lengua de bajos recursos tras un ajuste fino supervisado con datos de preferencia, y cuantificar el olvido catastrófico en inglés como comprobación de regresión. Sobre el conjunto de evaluación `bjn`, la precisión pasa de 0,3450 en el modelo base a 0,4450 en este checkpoint (+10,01 puntos), mientras que en inglés se observa una caída de -1,67 puntos (0,7908 → 0,7741).

Se trata de un artefacto de investigación con 77 descargas y 0 likes, sin resultados de benchmarks generales publicados. Su interés es metodológico (evaluación controlada de ajuste fino en lenguas de bajos recursos) más que de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`), con módulos lineales de atención y MLP; el detalle exacto de la arquitectura base no está disponible |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; el modelo base se denomina `Qwen/Qwen3.5-2B`, pero no se infiere tamaño de pesos a partir de la etiqueta) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Banjar (`bjn`) como idioma de entrenamiento; inglés evaluado como comprobación de regresión. La model card declara `language: [bjn]` |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`); tamaño del repo 3,9 GB |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA sobre `Qwen/Qwen3.5-2B`, entrenado con el método RFT-SFT (supervised fine-tuning sobre datos de preferencia) en la configuración de serie `s01c_language_medium`, semilla 77. Los hiperparámetros documentados son: `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, módulos objetivo lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`), `learning_rate=0.0002`, `batch_size=4`, 3 épocas, scheduler coseno con `warmup_ratio=0.03`, `max_grad_norm=1.0` y `weight_decay=0.0`. Se entrenó con `train_on_inputs=True`.

Los datos de entrenamiento provienen del conjunto `sanggusti/gsm8k-bjn-rft` (revisión `790e44303f8a5037b866f7778e9dc1cc19cb59fa`), con 529 filas y una cobertura de 0,529. La evaluación se realizó con el scorer `numeric_match_locale`, decodificación con temperatura 0,0 y un máximo de 2048 tokens, con intervalos de confianza de Wilson al 95 %. No se documenta el número total de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de texto conversacional en banjar (`bjn`), con ajuste específico para tareas de razonamiento aritmético del estilo GSM8K.
- Resolución de problemas matemáticos de varios pasos con respuesta numérica verificable (scorer `numeric_match_locale`).
- Capacidad de conversación multi-turno heredada del modelo base (etiqueta `conversational`).
- Evaluación de regresión en inglés: el modelo conserva capacidad de resolución de problemas aritméticos en inglés (0,7741 de precisión), aunque con una ligera caída respecto al base.
- No hay evidencia documentada de soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información proporcionada.

## Casos de uso

- Investigación en lenguas de bajos recursos: el checkpoint sirve como punto de comparación controlado para medir el efecto de SFT con datos de preferencia en banjar frente al modelo base, usando el mismo split de evaluación (`sanggusti/gsm8k-bjn@87328ed9`).
- Evaluación de olvido catastrófico: permite cuantificar la degradación en inglés (-1,67 puntos) tras el ajuste, útil para diseñar estrategias de regularización o mezcla de datos en futuros experimentos.
- Reproducción de experimentos: los hiperparámetros, revisiones de dataset y configuración de serie están documentados, lo que permite replicar el entrenamiento y comparar semillas.
- Generación de respuestas aritméticas en banjar para conjuntos de evaluación: el modelo puede usarse para producir predicciones numéricas sobre GSM8K-bjn y medir precisión con el scorer documentado.
- Estudio de transferencia entre idiomas: comparar el rendimiento en `bjn` nativo (0,4450) frente a la re-instanciación `pro1` (0,4132) para analizar la sensibilidad del ajuste a variaciones del conjunto de datos.
- Punto de partida para ajustes posteriores: al ser un adaptador LoRA sobre un modelo de 2B con licencia MIT, puede servir como base para experimentos adicionales en otras lenguas de Indonesia o en tareas relacionadas.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| bjn | nativo (idioma de entrenamiento y evaluación coinciden) | 0,4450 [0,418, 0,472] | 1319 | 0,3450 | +10,01 | `sanggusti/gsm8k-bjn@87328ed9` |
| bjn (pro1) | nativo sobre la re-instanciación pro1 | 0,4132 [0,387, 0,440] | 1319 | 0,3161 | +9,70 | `sanggusti/gsm8k-bjn-pro1@7133d325` |
| en | regresión en inglés (comprobación de olvido) | 0,7741 [0,751, 0,796] | 1319 | 0,7908 | -1,67 | `sanggusti/gsm8k-en@675872dd` |

Los intervalos son de Wilson al 95 %. Scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. No se documenta el tamaño real de pesos ni variantes cuantizadas; el tamaño del repo es de 3,9 GB, pero el recuento de parámetros no está verificado y no debe inferirse VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo usa la librería `transformers` y el pipeline `text-generation`; está marcado como `endpoints_compatible`. No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r7` | No disponible (base etiquetado como 2B) | No disponible | GSM8K-bjn: 0,4450; GSM8K-en: 0,7741 | MIT | Hugging Face (77 descargas) |
| `Qwen/Qwen3.5-2B` (modelo base) | Etiquetado como 2B | No disponible | GSM8K-bjn: 0,3450; GSM8K-en: 0,7908 | No disponible | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | MIT (según este checkpoint) | No disponible |

No se dispone de información sobre modelos comparables adicionales de la misma categoría (ajuste fino en lenguas de bajos recursos de Indonesia) en la información proporcionada.

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica `pool_exclude` y que el LID (language identification) está por debajo del umbral de 0,90, lo que implica posible ruido en la etiqueta de idioma de los datos.
- Riesgo de olvido catastrófico: la precisión en inglés cae -1,67 puntos respecto al modelo base (0,7908 → 0,7741), lo que debe tenerse en cuenta si se usa el modelo en contextos multilingües.
- La precisión absoluta en banjar es moderada (0,4450) y con un intervalo de confianza amplio ([0,418, 0,472]); no es adecuado para aplicaciones donde se requiera alta fiabilidad numérica.
- La cobertura del dataset de entrenamiento es de 0,529 (529 filas), lo que limita la generalización a dominios fuera de GSM8K.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM necesaria a partir de la etiqueta del modelo base.
- Es un artefacto de investigación con 77 descargas y 0 likes; no hay evidencia de validación en producción.
- La licencia MIT permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia, que debe verificarse por separado.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento; no deben asumirse.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft (revisión `790e44303f8a5037b866f7778e9dc1cc19cb59fa`)
- Dataset de evaluación bjn: https://huggingface.co/datasets/sanggusti/gsm8k-bjn (revisión `87328ed9`)
- Dataset de evaluación bjn pro1: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-pro1 (revisión `7133d325`)
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en (revisión `675872dd`)
