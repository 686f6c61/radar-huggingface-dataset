# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r6

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-kto-r6` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio denominado *native-preference-tuning* (configuración de serie `s01c_language_medium`, semilla 66) orientado a mejorar el razonamiento matemático en una lengua de bajos recursos, identificada en la model card con el código ISO `su` (sundanés).

El problema que aborda es la brecha de rendimiento entre el inglés y las lenguas de bajos recursos en tareas de aritmética de varios pasos: el checkpoint eleva la precisión en `su` de 0,2441 a 0,3313 (+8,72 puntos) mientras mantiene, e incluso mejora ligeramente, el rendimiento en inglés (de 0,7908 a 0,7991, +0,83 puntos) sobre el mismo conjunto de evaluación. Es relevante ahora porque documenta de forma reproducible —con revisión fijada del dataset, hiperparámetros completos y evaluación con intervalos de confianza de Wilson— una receta barata (LoRA de rango 16 sobre todas las capas lineales) para adaptar modelos multilingües pequeños a lenguas poco representadas sin degradar el inglés.

Se trata de un artefacto de investigación de aproximadamente 2B parámetros derivados del base, con adaptador LoRA entrenado con `max_length` de 3072 tokens, licencia MIT y pesos en formato `safetensors` consumibles con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (`qwen3_5_text`), transformer con adaptador LoRA (no fusionado en la metainformación publicada) |
| Parametros totales | No disponible en la información proporcionada (el modelo base se identifica como Qwen/Qwen3.5-2B; el recuento no está verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 3072 tokens (`max_length` de entrenamiento); no se especifica la ventana nativa del modelo base |
| Tipos de cuantizacion | No disponible (el repo solo publica `safetensors`; no se ofrecen GGUF, AWQ ni GPTQ) |
| Idiomas soportados | `su` (sundanés) según la model card; evaluación adicional en inglés (`en`). El campo `language` de metadatos aparece como "no disponible" en la ficha de HF, pero la model card declara `language: [su]` |
| Licencia | MIT |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y se ajusta mediante LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y `lora_trainable_modules=all-linear`. Los módulos objetivo listados incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y los módulos de proyección recurrentes `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z` y `out_proj`, lo que indica que el bloque del modelo base incorpora mecanismos de estado recurrente (SSM/híbrido) además de proyecciones de atención convencionales. No se detalla en la información disponible la proporción exacta de capas de atención y de estado, ni el número de capas o dimensiones del base.

El entrenamiento usa optimización KTO (`loss_type: kto`, `beta: 0.1`) sobre el conjunto `sanggusti/gsm8k-su-rft-pairs` (revisión `3dd765e0105497c49c4352713cac1dffc24f576e`), con 345 filas y una cobertura indicada de 0,345. Hiperparámetros: 3 épocas, `learning_rate` 5e-6, `batch_size` 4 con `per_device_batch_size` 2 y `gradient_accumulation_steps` 2, scheduler coseno con `scheduler_num_cycles` 0.5, `warmup_ratio` 0.03, `weight_decay` 0.0, `max_grad_norm` 1.0, `min_lr_ratio` 0.0 y `train_on_inputs: True`. No se indica en la información disponible si el adaptador está fusionado en los pesos publicados, ni si hubo etapas previas de SFT o RFT más allá de lo que sugiere el nombre del dataset (`rft-pairs`).

## Capacidades

- Generación de texto conversacional en sundanés (`su`) e inglés, orientada a resolución de problemas aritméticos de varios pasos (formato GSM8K).
- Razonamiento matemático de tipo escuela primaria con verificación por coincidencia numérica (`numeric_match_locale`).
- Ajuste por preferencias con KTO: el checkpoint está optimizado para preferir respuestas correctas frente a incorrectas en el conjunto de pares del estudio.
- Capacidad multilingüe heredada del base Qwen3.5-2B, con regresión medida únicamente en inglés.
- Tareas de razonamiento general en la medida en que las conserva el modelo base; no hay evaluación específica publicada de otras capacidades.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información proporcionada.

## Casos de uso

- Evaluación académica de ajuste por preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 66, dataset y revisión fijados) en estudios sobre KTO frente a otros métodos como DPO o SFT en `su`.
- Tutoría de matemáticas en sundanés: el modelo puede responder problemas aritméticos de primaria en `su`, con una precisión medida de 0,3313 en el benchmark `sanggusti/gsm8k-su`, lo que lo hace útil como línea base antes de desplegar sistemas de ayuda educativa en esa lengua.
- Investigación de mitigación de olvido catastrófico: proporciona un dato cuantificado de regresión en inglés (+0,83 puntos) que permite validar métodos de entrenamiento que preserven capacidades multilingües al adaptar a una lengua minoritaria.
- Generación de datos sintéticos en sundanés: dado su carácter de checkpoint de investigación, puede usarse para producir borradores de soluciones matemáticas que después se filtran con el scorer `numeric_match_locale`, alimentando conjuntos de entrenamiento posteriores.
- Prototipado de asistentes conversacionales en `su`: con `pipeline: text-generation`, `transformers` y el tag `endpoints_compatible`, puede desplegarse como endpoint de texto para pruebas iniciales de interacción en sundanés.
- Ablación de hiperparámetros de LoRA: los parámetros publicados (rango 16, alpha 32, módulos `all-linear`, lr 5e-6) permiten reproducir y variar la receta para medir el efecto del rango o del dropout en la curva de precisión en `su`.

## Benchmarks y rendimiento

Scorer `numeric_match_locale` (primario), `temperature: 0.0`, `max_tokens: 2048`, intervalos de Wilson al 95 %. La referencia base es el modelo fijado evaluado sobre el mismo split; delta en puntos de precisión.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,7991 [0,777; 0,820] | 1319 | 0,7908 | +0,83 | `sanggusti/gsm8k-en@675872dd` |
| su | Checkpoint KTO nativo | 0,3313 [0,306; 0,357] | 1319 | 0,2441 | +8,72 | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K estándar en inglés con otro scorer, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El tamaño del repositorio es de 3,9 GB, pero el recuento de parámetros no está verificado y no se debe inferir VRAM a partir de ese dato.
- GPU recomendadas: no disponible. No se han publicado mediciones de despliegue.
- Viabilidad en GPU de consumo: no disponible; no se han publicado pruebas en RTX 4090, RTX 3090 ni similares.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles con la API de Hugging Face (`endpoints_compatible`). No hay archivos GGUF, por lo que no hay evidencia de soporte directo en `llama.cpp` u Ollama; no se menciona vLLM ni TGI.
- Latencia y throughput: no disponibles; no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión GSM8K `su` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r6` | Base identificado como 2B (recuento no verificado) | 3072 (entrenamiento) | 0,3313 (n=1319) | MIT | Hugging Face, 143 descargas |
| `Qwen/Qwen3.5-2B` (base, misma evaluación) | Base identificado como 2B (recuento no verificado) | No disponible | 0,2441 (n=1319) | No disponible en la información proporcionada | Hugging Face |
| Otras variantes de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | MIT (presumible, mismo autor) | No disponible |

No se dispone en la información proporcionada de datos de modelos comparables externos (por ejemplo, Qwen2.5-1.5B o Llama-3.2-1B ajustados en `su`), por lo que la comparación se limita al modelo base y a la variante base de la misma serie.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para conocer el alcance; no está validado para uso en producción.
- Precisión absoluta baja en sundanés: 0,3313 significa que aproximadamente dos de cada tres problemas evaluados se responden de forma incorrecta; no es adecuado como sistema autónomo de resolución matemática.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad, calibración ni tasas de alucinación; el modelo puede producir razonamientos plausibles con resultados numéricos incorrectos.
- Regresión no medida fuera de inglés: solo se documenta la regresión en `en`; no hay evaluación en otros idiomas del base, por lo que no se puede descartar deterioro en lenguas distintas de `su` e `en`.
- Cobertura de datos limitada: 345 filas con cobertura indicada de 0,345; el ajuste puede sobreajustarse a las particularidades del split de entrenamiento.
- `train_on_inputs: True`: el entrenamiento incluye tokens de entrada en la pérdida, lo que puede afectar al estilo de las respuestas y no está analizado en la información disponible.
- Restricciones de licencia: MIT permite uso comercial y modificación, pero la licencia del modelo base `Qwen/Qwen3.5-2B` no se detalla en la información proporcionada y debe verificarse antes de cualquier despliegue.
- Idiomas: el campo `language` de metadatos de Hugging Face figura como no disponible; el soporte real de `su` se infiere de la model card y de las etiquetas `indonesian-languages`.
- Estado del adaptador: no se indica si los pesos publicados incluyen el LoRA fusionado o requieren cargar por separado el adaptador sobre el base, lo que puede complicar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluación (sundanés): https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación (inglés): https://huggingface.co/datasets/sanggusti/gsm8k-en
