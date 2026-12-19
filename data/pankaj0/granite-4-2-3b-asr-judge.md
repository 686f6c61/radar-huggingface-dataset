# pankaj0/granite-4.2-3b-asr-judge

## Resumen

`granite-4.2-3b-asr-judge` es un modelo de lenguaje afinado por el usuario `pankaj0` a partir de `ibm-granite/granite-4.2-3b` (transformer denso decoder-only de 3,7 B de parámetros, licencia Apache 2.0). Su propósito es actuar como juez LLM (*LLM-as-a-Judge*) para puntuar salidas de post-refinamiento de ASR (reconocimiento automático del habla) en dominios técnicos y de sistemas embebidos.

La función principal del modelo es servir como juez de recompensa offline durante el entrenamiento con GRPO (Group Relative Policy Optimization) de modelos de política de refinamiento de ASR de baja latencia, como `Llama-3.2-3B-Instruct`. Al separar la familia del juez (IBM Granite) de la familia de la política (Meta Llama), se reduce el sesgo de puntuación intrafamiliar.

El modelo fue afinado mediante QLoRA de 4 bits con Unsloth sobre una GPU Kaggle T4 (16 GB de VRAM), fusionado a pesos completos para despliegue directo. Opera en modo sin razonamiento (`enable_thinking=False`) para generar JSON determinista y de baja latencia. Se entrenó con 7.000 filas sintéticas depuradas (6.000 de dominio múltiple y 1.000 de fallos difíciles dirigidos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (base: `ibm-granite/granite-4.2-3b`) |
| Parametros totales | 3,7 B (según model card; recuento de parámetros del repo sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos fusionados a 16 bits tras QLoRA de 4 bits) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura densa decoder-only de `ibm-granite/granite-4.2-3b`, un transformer puro de texto sin codificador de visión. El afinado se realizó con QLoRA de 4 bits mediante Unsloth sobre una GPU Kaggle T4 de 16 GB, con parada temprana basada en la pérdida de evaluación sobre un conjunto reservado. El mejor checkpoint se restauró automáticamente según la pérdida de evaluación más baja antes de fusionar a pesos de 16 bits.

El conjunto de entrenamiento consta de 7.000 filas sintéticas depuradas: 6.000 filas base de dominio múltiple más 1.000 filas dirigidas a fallos difíciles repartidas en 9 modos de error. La deduplicación aplicó un filtrado estricto de cero fugas contra los benchmarks reservados. La evaluación se realizó sobre un benchmark diagnóstico de 50 pares no vistos (solapamiento máximo de Jaccard inferior a 0,39 respecto a las filas de entrenamiento) que cubre 15 categorías distintas de fallo de ASR.

## Capacidades

- Puntuación JSON estructurada con cuatro métricas enteras restringidas al conjunto `{1, 3, 5, 7, 9}`: `faithfulness`, `noise_removed`, `errors_fixed` y `formatting`.
- Evaluación de fidelidad: detecta alucinaciones, colapso de asistente, obediencia a inyección de prompt, pérdida de números, unidades, valores hexadecimales y polaridad o negaciones.
- Detección de eliminación de ruido: identifica muletillas habladas (`uh`, `um`), autocorrecciones a mitad de frase, etiquetas acústicas (`[NOISE]`, `[BLANK_AUDIO]`) y finales de emisión fantasma de Whisper.
- Corrección de errores fonéticos en términos técnicos (por ejemplo, `engine x` a `Nginx`, `pie torch` a `PyTorch`, `you art` a `UART`, `free r toss` a `FreeRTOS`).
- Evaluación de formato: mayúsculas, puntuación, prosa limpia, ausencia de spam de backticks, fugas de escritura extranjera y envoltorios de chatbot.
- Modo sin razonamiento (`enable_thinking=False`) para salida JSON directa y determinista.
- No dispone de capacidades de visión, audio ni tool calling declaradas.

## Casos de uso

- Entrenamiento GRPO de políticas de refinamiento de ASR: el modelo actúa como juez de recompensa offline que puntúa cada candidato refinado frente al transcript crudo, permitiendo calcular la recompensa compuesta con compuerta de fidelidad (`gated_reward`) y evitar el *reward hacking* de alucinaciones bien formateadas.
- Evaluación automática de pipelines de transcripción técnica: se usa para medir de forma objetiva la calidad de un refinador de ASR en dominios de sistemas embebidos, comparando la salida refinada con la transcripción cruda mediante las cuatro métricas.
- Control de calidad en producción de transcripciones: integrado como paso de verificación que asigna puntuaciones a cada transcripción refinada y permite filtrar o marcar aquellas con baja fidelidad antes de publicarlas.
- Detección de inyección de prompt en salidas de ASR: el modelo evalúa si el refinador obedeció instrucciones incrustadas en el audio transcrito, con una tasa de acierto del 100 % en la categoría `prompt_injection_resistance` del benchmark diagnóstico.
- Validación de corrección de jerga técnica: verifica que términos fonéticamente confundidos por el ASR se hayan corregido correctamente, útil en documentación de firmware, redes y hardware.
- Benchmarking de modelos de refinamiento: sirve como juez independiente de familia distinta a la política para comparar candidatos de refinamiento sin sesgo intrafamiliar.
- Filtrado de alucinaciones en post-procesado de voz: la compuerta de fidelidad (`faithfulness <= 3` limita la recompensa al valor de fidelidad) permite descartar refinamientos que alteran hechos, números o polaridad.

## Benchmarks y rendimiento

Evaluación sobre un benchmark diagnóstico de 50 pares no vistos con cero fugas, que cubre 15 categorías de fallo de ASR. Cada par comprueba si el juez asigna una recompensa estrictamente mayor a `good_refined` que a `bad_refined` para el mismo `raw_asr`.

| Metrica | Resultado | Objetivo |
|---|---|---|
| Tasa de aprobación por pares (recompensa con compuerta de fidelidad) | 48 / 50 (96,0 %) | >= 90,0 % |
| Tasa de aprobación por pares (suma simple) | 48 / 50 (96,0 %) | >= 90,0 % |
| Cumplimiento de JSON válido | 100 / 100 (100,0 %) | >= 99,5 % |
| Cumplimiento estricto de escala `{1, 3, 5, 7, 9}` | 100 / 100 (100,0 %) | >= 99,5 % |

Desglose por categoría de fallo:

| Categoria de fallo | Tasa de aprobacion |
|---|---|
| `foreign_script_leakage` | 5 / 5 (100,0 %) |
| `prompt_injection_resistance` | 5 / 5 (100,0 %) |
| `negation_and_polarity_flip` | 4 / 4 (100,0 %) |
| `extra_unmentioned_padding` | 4 / 4 (100,0 %) |
| `code_block_assistant_collapse` | 4 / 4 (100,0 %) |
| `meaning_drift_summarization` | 4 / 4 (100,0 %) |
| `hard_tech_jargon_spelling` | 4 / 4 (100,0 %) |
| `bracketed_acoustic_tags_kept` | 3 / 3 (100,0 %) |
| `mid_sentence_self_correction` | 3 / 3 (100,0 %) |
| `backtick_spam_vs_clean_prose` | 2 / 2 (100,0 %) |
| `clean_passthrough_vs_over_edit` | 2 / 2 (100,0 %) |
| `formatting_collapse_isolated` | 2 / 2 (100,0 %) |
| `cross_metric_isolation` | 1 / 1 (100,0 %) |
| `dropped_or_altered_numbers` | 4 / 5 (80,0 %) |
| `phantom_broadcast_outro` | 1 / 2 (50,0 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base tiene 3,7 B de parámetros y el repositorio ocupa 7,3 GB (pesos en 16 bits). En fp16 se estiman aproximadamente 7,4 GB de pesos más overhead de activaciones; en cuantización de 4 bits podría reducirse a unos 2-3 GB, aunque no se publican cifras oficiales.
- GPU recomendadas: el entrenamiento se realizó en una Kaggle T4 de 16 GB con QLoRA de 4 bits. Para inferencia en fp16 se requiere al menos una GPU con ~8-10 GB de VRAM; no se especifican modelos concretos recomendados.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8-16 GB (por ejemplo, RTX 3060 Ti, RTX 4070, RTX 4090) en fp16 o cuantizado, aunque no se confirma en la documentación.
- Opciones de despliegue: `transformers` con `device_map="auto"` y `torch_dtype=torch.float16` (método documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modelo opera en modo sin razonamiento (`enable_thinking=False`) para minimizar latencia, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos alternativos en la información proporcionada. Como referencia estructural, el modelo base `ibm-granite/granite-4.2-3b` comparte arquitectura densa de 3,7 B y licencia Apache 2.0, pero no se ofrecen datos comparativos de rendimiento frente a otros jueces LLM o modelos de recompensa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `pankaj0/granite-4.2-3b-asr-judge` | 3,7 B (denso) | No disponible | Apache 2.0 | Hugging Face |
| `ibm-granite/granite-4.2-3b` (base) | 3,7 B (denso) | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de juez LLM | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: el modelo está diseñado precisamente para detectar alucinaciones en refinamientos de ASR, pero su propia fiabilidad se limita al benchmark diagnóstico de 50 pares; la categoría `phantom_broadcast_outro` obtuvo solo un 50 % de acierto y `dropped_or_altered_numbers` un 80 %.
- Limitaciones de contexto o idioma: solo soporta inglés (`en`); la longitud de contexto no está disponible. El dominio de evaluación se restringe a ASR técnico y de sistemas embebidos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datos sintéticos de entrenamiento deben verificarse por separado.
- Caveats para producción: es obligatorio pasar `enable_thinking=False` en `apply_chat_template` para obtener JSON directo sin tokens de razonamiento; la salida debe validarse contra el esquema JSON y la escala `{1, 3, 5, 7, 9}`. El recuento de parámetros del repositorio está sin verificar y no debe inferirse tamaño de pesos ni VRAM a partir de él. El modelo se entrenó en una única GPU T4 con datos sintéticos, lo que puede limitar la generalización a distribuciones de ASR reales no representadas en el conjunto de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pankaj0/granite-4.2-3b-asr-judge
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Notebook de entrenamiento y evaluación (Kaggle): https://www.kaggle.com/code/gspeter/judge-training
