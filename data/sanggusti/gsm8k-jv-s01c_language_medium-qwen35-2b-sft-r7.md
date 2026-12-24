# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r7

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r7` es un checkpoint de ajuste fino mediante LoRA publicado por el usuario sanggusti sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de "native preference tuning" (configuración `s01c_language_medium`, semilla 77) cuyo objetivo es mejorar el razonamiento aritmético en javanés (`jv`), un idioma de bajos recursos, evaluado con el conjunto GSM8K traducido al javanés.

El modelo se entrena con RFT-SFT (rejection fine-tuning seguido de supervisión) sobre el dataset `sanggusti/gsm8k-jv-rft` (395 filas de un total de 1319), con adaptadores LoRA de rango 16 en todas las proyecciones lineales. Su relevancia radica en que documenta de forma reproducible el compromiso entre mejora en el idioma objetivo (hasta +6,22 puntos de precisión en `jv`) y la pérdida de rendimiento en inglés (-1,21 puntos), un patrón típico de olvido catastrófico en ajustes multilingües con datos escasos.

Se trata de un artefacto de investigación de aproximadamente 2B parámetros, con ventana de contexto y licencia MIT, orientado a experimentación sobre razonamiento matemático en idiomas de bajos recursos y no a despliegues de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia `qwen3_5_text`, según la etiqueta de arquitectura), con capas de proyección adicionales de tipo SSM/Mamba (`in_proj_qkv`, `in_proj_b`, `in_proj_z`, `in_proj_a`) en los módulos entrenados |
| Parametros totales | No disponible de forma verificada. El recuento de parámetros del hub está sin verificar; no se infiere a partir de él. El modelo base se identifica como Qwen3.5-2B |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la información proporcionada (los pesos se distribuyen en `safetensors`) |
| Idiomas soportados | Javanés (`jv`) como idioma objetivo de ajuste; inglés (`en`) evaluado como control de olvido. La model card declara únicamente `jv` |
| Licencia | MIT |
| Formato de pesos | `safetensors` (tamaño del repo: 3,9 GB; incluye adaptador LoRA y peso base) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y aplica un ajuste LoRA sobre todas las proyecciones lineales de atención, MLP y de las capas de estado (`up_proj`, `k_proj`, `v_proj`, `q_proj`, `o_proj`, `gate_proj`, `down_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`). Los hiperparámetros declarados son: `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, `batch_size=4`, LR inicial 0,0002 con scheduler coseno y `warmup_ratio=0.03`, 3 épocas, `max_grad_norm=1.0`, `weight_decay=0.0` y `train_on_inputs=True`.

El entrenamiento usa el dataset `sanggusti/gsm8k-jv-rft` (revisión `a3b0e16186670095c6ac4dccea555bd194ee2491`), de 395 filas, lo que cubre el 39,5 % de las 1319 muestras de evaluación. El método RFT-SFT combina generación de soluciones y filtrado por recompensa con supervisión posterior, sin RLHF ni DPO explícitos. No se documentan detalles del corpus de preentrenamiento ni innovaciones técnicas adicionales más allá del procedimiento de ajuste.

## Capacidades

- Generación de texto y razonamiento aritmético en cadena (cadenas de pensamiento evaluadas con `max_tokens=2048` y decodificación a temperatura 0,0).
- Resolución de problemas de palabra de tipo GSM8K en javanés: 0,2949 de precisión en su partición nativa frente a 0,2350 del base.
- Capacidad avanzada de razonamiento en dorado: no disponible. La model card no detalla capacidades de codigo, uso de herramientas, agentes ni visión.
- Soporte de *tool calling* y *function calling*: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado (existe capacidad de cadena de pensamiento implícita en las respuestas).
- Multilingüismo: heredado del base, con ajuste específico en javanés; evaluación en inglés con caída de 1,21 puntos.
- Conserva el rendimiento de inglés razonable (0,7786 de precisión en GSM8K-en) tras el ajuste.

## Casos de uso

- Investigación sobre olvido catastrófico: comparar la precisión en `jv` (+5,99 puntos) y en `en` (-1,21 puntos) frente al base para medir el compromiso del ajuste en un idioma de bajos recursos.
- Reproducción experimental: usar el checkpoint como semilla 77 de la configuración `s01c_language_medium` para replicar el estudio con los datos, revisiones y scripts documentados.
- Evaluación comparativa de métodos de preferencia: repetir la evaluación con distintos métodos (SFT vs. RFT-SFT vs. DPO) sobre el mismo dataset de 395 filas para aislar el efecto del método.
- Educación o asistencia matemática en javanés: ayudar a estudiantes a resolver problemas aritméticos de nivel escolar y de pregrado, con la salvedad de que la precisión es del 29,5 %.
- Generación de datos sintéticos para transferencia de bajo recurso: usar las soluciones generadas como prompts para revisión humana o para construir datasets más amplios en javanés.
- Verificación de cuantización: convertir el modelo a GGUF/PEFT para probar pipelines de despliegue con adaptador (aunque no hay cuantizaciones oficiales).
- Control de regresión lingüística: como base para estudios de transferencia entre idiomas con evaluaciones locales (`numeric_match_locale`) como métrica primaria.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0,7786 [0,755; 0,800] | 1319 | 0,7908 | -1,21 |
| jv | Nativo (idioma de entrenamiento y evaluación coincide) | 0,2949 [0,271; 0,320] | 1319 | 0,2350 | +5,99 |
| jv (pro1) | Nativo en reinstanciación `pro1` | 0,2707 [0,247; 0,295] | 1319 | 0,2085 | +6,22 |

Metodología: scorer `numeric_match_locale`, temperatura 0,0, `max_tokens=2048`; intervalos de confianza Wilson al 95 %. La referencia base es el modelo pinneado evaluado sobre el mismo split.

No hay resultados de MMLU, HumanEval u otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. Con un base de 2B parámetros, en `bf16` se situaría en torno a 4 GB (sin verificación en la documentación; no debe usarse como dato confirmado).
- GPU recomendadas: no especificadas por el autor. Para el tamaño base se necesario GPU con al menos 8 GB; el modelo incluye adapter LoRA que puede reducir los requisitos de almacenamiento.
- ¿Cabe en GPU de consumo? Muy probablemente sí, dada la familia 2B, pero no hay requisitos declarados ni verificación experimental en la información disponible.
- Opciones de despliegue: `transformers` (se indica `library_name: transformers` y `text-generation` como pipeline). No hay soporte documentado para `llama.cpp`, `Ollama`, `vLLM` o `TGI`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (GSM8K-jv) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r7 (este) | Base 2B, LoRA r=16 | No disponible | 0,2949 (nativo) / 0,2707 (pro1) | MIT | Hub |
| Qwen/Qwen3.5-2B (base pinneado) | 2B | No disponible | 0,2350 (nativo) / 0,2085 (pro1) | No disponible en esta ficha | Hub |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible en esta ficha | MIT | Hub (por prefijo de ID) |

No se dispone de información de alternativas comparables fuera de esta familia para esta ficha.

## Limitaciones y advertencias

- El autor declara explícitamente que es un artefacto de investigación; los informes del estudio definen su alcance.
- Precisión nativa de 29,5 %: insuficiente para uso en producción sin validación humana.
- Olvido en inglés: pérdida de 1,21 puntos respecto al base en GSM8K-en.
- Solo se ajustó en javanés; no consta soporte evaluado en otros idiomas distintos de `en` y `jv`.
- Riesgo de alucinación inherente a modelos de razonamiento con datos escasos de ajuste (395 filas).
- Sesgos de género, culturales o de dominio no se han documentado en la información proporcionada.
- La licencia MIT permite uso comercial, pero la model card no avala la idoneidad para producción.
- El conjunto de entrenamiento cubre solo el 39,5 % de las muestras de evaluación (395 de 1319), lo que limita la generalización de los resultados.
- No se han publicado cuantizaciones ni benchmarks de latencia; cualquier uso de despliegue requiere validación propia.

## Enlaces

- Modelo: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluación nativa: https://huggingface.co/datasets/sanggusti/gsm8k-jv (revisión `2b92d78b`)
- Dataset de evaluación pro1: https://huggingface.co/datasets/sanggusti/gsm8k-jv-pro1 (revisión `7c93d442`)
- Dataset de control en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en (revisión `675872dd`)
