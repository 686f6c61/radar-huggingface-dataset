# rob-x-ai/kai-decider-35b-qwen4-MLX-8bit

## Resumen

kai-decider-35b-qwen4-MLX-8bit es una conversión a MLX de 8 bits del modelo kroonen-ai/kai-decider-35b-qwen4, un modelo de decisión basado en la arquitectura Qwen4 MoE. Lo publica el usuario rob-x-ai y está pensado para ejecutarse en Apple silicon mediante la librería mlx-lm. No es un modelo generativo al uso: lee un estado estructurado y preguntas tipadas (`choice`, `noul`, `score`) y devuelve una probabilidad para cada opción, extraída de la distribución del siguiente token sobre las etiquetas de las opciones.

El modelo resuelve el problema de convertir estados arbitrarios (por ejemplo, un JSON con datos de facturación) en decisiones calibradas y auditables, en lugar de texto libre. Es relevante porque ofrece una interfaz de clasificación probabilística con calibración por tipo de pregunta (temperaturas 0.973 para `choice`, 1 para `noul` y 0.91 para `score`), lo que facilita integrarlo en pipelines de decisión automatizados.

La conversión cuantiza los pesos a 8 bits en formato afín con grupo de tamaño 64, ocupando 59.0 GB. El modelo base declara 55.518.000.128 parámetros totales según los safetensors. La verificación se realizó con mlx-lm sobre el backend CUDA de MLX (MLX 0.32.5, una RTX PRO 6000), no en Apple silicon, comparando contra los resultados de evaluación del modelo bf16 en transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (mezcla de expertos), convertida a MLX |
| Parametros totales | 55.518.000.128 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afín, grupo de tamaño 64 (MLX); existe conversión 4 bits y GGUF |
| Idiomas soportados | en (inglés) |
| Licencia | muse-spark-open (licencia "other") |
| Formato de pesos | safetensors (MLX), 59.0 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con mezcla de expertos (Qwen4 MoE), según la etiqueta `qwen4_moe` y la pull request #2140 de mlx-lm que añade soporte para Qwen4 MoE. La conversión a MLX se realizó con el comando `mlx_lm.convert --quantize --q-bits 8 --q-group-size 64` sobre el commit `7b35ab5` de mlx-lm. El modelo es un "decision model": en lugar de generar texto, realiza un forward pass y lee los logits de las etiquetas de las opciones en el token previo a cada marca, aplicando después `process_scores` para obtener probabilidades calibradas.

Los datos de entrenamiento no se detallan en la información disponible; la model card remite a la del modelo base kroonen-ai/kai-decider-35b-qwen4. Sí se documenta el proceso de descontaminación de benchmarks: antes del entrenamiento se comprobó cada fila de entrenamiento contra todos los ítems de los benchmarks públicos (Typed Decisions, OpenDecisions, JevBench, DecisionPivot, BEV y la suite Decision Index 0.3) mediante hash exacto, MinHash de 5-gramas de caracteres con umbral 0.7 y coincidencia de secuencias de 13 palabras. Se descartaron 45.385 filas. Persiste solapamiento a nivel de fuente con datasets como ARC, Aegis 2.0, Amazon ESCI, Amazon reviews y BANKING77. No se especifica si hubo RLHF o DPO.

## Capacidades

- Clasificación de decisión probabilística: devuelve probabilidad por opción para preguntas de tipo `choice`, `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel y valor esperado).
- Lectura de estados estructurados (JSON) y preguntas tipadas con criterios e instrucciones.
- Calibración por tipo de pregunta mediante temperaturas definidas en `decision.json`.
- Integración con el ecosistema transformers mediante `DecisionConfig`, `label_token_ids` y `process_scores`.
- Ejecución en Apple silicon a través de mlx-lm (aunque la verificación se hizo en CUDA).
- No se documentan capacidades de generación de texto libre, tool calling, agentes, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Triaje de facturas y cobros: dado un estado con proveedor, importe, estado de pago y fecha de vencimiento, el modelo devuelve la probabilidad de que la factura esté pagada, vencida o en borrador, y si conviene alertar a finanzas, tal como muestra el ejemplo de la model card.
- Priorización de urgencias: con preguntas de tipo `score` sobre niveles ("puede esperar", "esta semana", "hoy", "ahora"), se obtiene un valor esperado de urgencia útil para ordenar colas de trabajo.
- Enrutamiento de tickets de soporte: usando preguntas `choice` con criterios definidos, el modelo asigna probabilidades a cada categoría y permite umbrales de confianza antes de derivar a un humano.
- Validación de decisiones con umbral de confianza: al devolver distribuciones calibradas, se puede rechazar automáticamente una decisión cuando la probabilidad máxima no supera un umbral, reduciendo falsos positivos en producción.
- Automatización de revisiones de cumplimiento: sobre estados con campos verificables, el modelo evalúa si se cumple cada criterio y cuantifica la incertidumbre de cada evaluación.
- Clasificación por lotes en pipelines de datos: al ser un modelo de clasificación (`text-classification`) con salida estructurada, encaja en procesos ETL que necesiten etiquetar estados con probabilidades en lugar de texto generado.
- Evaluación comparativa de políticas de decisión: la interfaz tipada permite sustituir reglas heurísticas por probabilidades del modelo y medir la calibración contra resultados reales.

## Benchmarks y rendimiento

La model card reporta la comparación de esta conversión MLX 8 bits contra los resultados de evaluación del modelo bf16 en transformers, con las mismas preguntas:

| Benchmark | Preguntas | Coincidencia en opción superior | Brecha media de probabilidad | Precisión MLX 8-bit | Precisión bf16 |
|---|---|---|---|---|---|
| OpenDecisions | 40 | 100% | 0.012 | no disponible | no disponible |
| JevBench | 40 | 100% | 0.010 | no disponible | no disponible |
| Typed Decisions | 200 | 88.0% | 0.079 (máx. 0.52) | 0.620 | 0.665 |

No se han publicado en la información disponible resultados absolutos de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 59.0 GB en 8 bits, por lo que la inferencia requiere al menos esa cantidad de memoria más overhead; en la práctica, del orden de 60-65 GB.
- GPU recomendadas: RTX PRO 6000 (usada en la verificación), A100 80 GB, H100 80 GB. No cabe en GPUs de consumo de 24 GB (RTX 4090) ni de 48 GB.
- En Apple silicon: requiere memoria unificada de al menos 64 GB; los equipos con 96 GB o 128 GB son los candidatos realistas. No se ha verificado en Apple silicon según la model card.
- Opciones de despliegue: mlx-lm (commit `7b35ab5` o posterior con la PR #2140), transformers >= 5.26 para el código de decisión, y la variante GGUF para Ollama y llama.cpp. No se menciona soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rob-x-ai/kai-decider-35b-qwen4-MLX-8bit | 55.518.000.128 | no disponible | 8 bits MLX | muse-spark-open | Hugging Face |
| kroonen-ai/kai-decider-35b-qwen4 | no disponible | no disponible | bf16 safetensors | no disponible | Hugging Face |
| rob-x-ai/kai-decider-35b-qwen4-MLX-4bit | no disponible | no disponible | 4 bits MLX | muse-spark-open | Hugging Face |
| rob-x-ai/kai-decider-35b-qwen4-GGUF | no disponible | no disponible | GGUF | muse-spark-open | Hugging Face |

No se dispone de información sobre modelos de decisión comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan capacidades multilingües.
- Es un modelo de decisión, no un generador de texto: no sirve para tareas generativas, tool calling ni razonamiento multi-paso.
- La verificación se realizó en el backend CUDA de MLX, no en Apple silicon, por lo que el rendimiento real en Mac no está validado.
- En Typed Decisions la precisión cae de 0.665 (bf16) a 0.620 (8 bits) y la coincidencia con el modelo base es del 88.0%, con brechas de probabilidad de hasta 0.52: la cuantización introduce degradación medible.
- Requiere una versión de mlx-lm no publicada estable (PR #2140 no fusionada), lo que complica la reproducibilidad.
- La licencia muse-spark-open es "other" y debe revisarse en el archivo LICENSE-MUSE-SPARK-OPEN.md antes de cualquier uso comercial.
- Existe solapamiento a nivel de fuente con datasets usados por los benchmarks (ARC, Aegis 2.0, Amazon ESCI, Amazon reviews, BANKING77), lo que puede inflar ligeramente los resultados.
- Riesgo de alucinación no aplica en el sentido generativo, pero las probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento.
- El modelo se creó para la White Circle Halo Competition; su mantenimiento y soporte a largo plazo no están garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rob-x-ai/kai-decider-35b-qwen4-MLX-8bit
- Modelo base bf16: https://huggingface.co/kroonen-ai/kai-decider-35b-qwen4
- Conversión GGUF: https://huggingface.co/rob-x-ai/kai-decider-35b-qwen4-GGUF
- Conversión MLX 4 bits: https://huggingface.co/rob-x-ai/kai-decider-35b-qwen4-MLX-4bit
- Licencia muse-spark-open: https://huggingface.co/rob-x-ai/kai-decider-35b-qwen4-MLX-8bit/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Pull request de mlx-lm que añade Qwen4 MoE: https://github.com/ml-explore/mlx-lm/pull/2140
