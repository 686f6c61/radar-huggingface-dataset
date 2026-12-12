# samw0903/Tieba-Sunxiaochuan-Aggressive-9B

## Resumen

Tieba-Sunxiaochuan-Aggressive-9B es un modelo de lenguaje de 8.950 millones de parámetros derivado de Qwen/Qwen3.5-9B mediante un ajuste fino supervisado (SFT) con LoRA sobre un corpus extraído del foro chino Baidu Tieba, concretamente del subforo «孙笑川吧». Lo desarrolla el usuario samw0903 y su propósito es reproducir el registro conversacional de esa comunidad: respuestas cortas, coloquiales, con jerga propia, ironía y un tono marcadamente agresivo o de burla, alejado del estilo de asistente conversacional convencional.

El modelo parte de la arquitectura Qwen3.5 (Qwen3_5ForCausalLM, transformer decoder-only) y se distribuye como pesos BF16 completamente fusionados tras el `merge_and_unload()` del adaptador LoRA. El entrenamiento se realizó sobre 74.778 muestras de diálogo (73.273 de entrenamiento y 1.505 de validación) construidas a partir de 1.490 millones de registros brutos, con el objetivo explícito de eliminar el tono de «atención al cliente» y los bloques de razonamiento del modelo base.

Su relevancia es acotada pero clara: es un caso de estudio de ajuste fino de estilo y de modelado de contexto comunitario, útil para investigación en transferencia de estilo, generación de diálogo coloquial en chino y evaluación de modelos de rol. No está pensado como asistente general y su licencia Apache 2.0 permite uso comercial, aunque con las salvedades de contenido que se detallan más abajo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForCausalLM), texto puro |
| Parámetros totales | 8.953.803.264 (~8,95 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue con vLLM usa `--max-model-len 4096` y el entrenamiento usó secuencias de 1.536 tokens |
| Tipos de cuantización | BF16 en el repo; la model card menciona conversión a GGUF para llama.cpp (cuantizaciones concretas no especificadas) |
| Idiomas soportados | chino (zh) principalmente; el modelo base Qwen3.5-9B es multilingüe, pero el ajuste fino es monolingüe en la práctica |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, pesos fusionados) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5, sin componente de mezcla de expertos. Se ha eliminado la configuración del codificador visual y del preprocesador multimodal del modelo base, dejando un modelo puramente textual. El ajuste se realizó con LoRA de rango 32 y alpha 64 sobre todas las capas lineales (`all-linear`), con AdamW, learning rate pico de 3e-5, scheduler coseno y un plan total de 5 épocas, batch efectivo de 32 (per_device 4, acumulación 4, DDP en 2 GPUs) y longitud máxima de secuencia de 1.536 tokens. La pérdida se calcula únicamente sobre los tokens de respuesta del asistente, enmascarando system y user.

El corpus se construyó a partir del dataset KrisTHL181/tieba-sunxiaochuan-ruozhi mediante un pipeline de purificación de dominio (eliminación de otros subforos), limpieza de ruido (posts vacíos, spam, `+3`/`+6`, URLs, cadenas magnéticas, menciones), y extracción de dos tipos de muestra: 35.574 respuestas de un solo turno a hilos principales (con filtro de `agree >= 3` y `agree > disagree`) y 39.204 cadenas de 2 a 6 turnos reconstruidas a partir de `reply_to_id`. La partición train/validación se hizo por `tid` para evitar fugas entre conjuntos. Se eligió el checkpoint de la época 0,75 (step 1.716, eval_loss 3,9681) por equilibrio entre adherencia de estilo, coherencia conversacional y ausencia de repetición; la longitud media de respuesta bajó de 165,0 a 23,2 caracteres respecto al base.

Como innovación destacable, el entrenamiento usa inyección dinámica de vocabulario en el system prompt: solo cuando la muestra contiene jerga o combinaciones de emoticonos del foro se añade su glosa al system, lo que reduce el «sangrado» de estilo en conversaciones genéricas (según el autor, ~5 % de emoticonos en una evaluación ciega de 100 preguntas). También se completó `eos_token_id` con `[248046, 248044]` (`<|im_end|>` / `<|endoftext|>`) y se entrena e infiere con plantilla ChatML sin etiquetas think, de modo que el modelo no genera bloques de razonamiento.

## Capacidades

- Generación de texto conversacional en chino con registro coloquial de foro (Baida Tieba), incluyendo jerga, abreviaturas y emoticonos de la comunidad.
- Modo de un solo turno: responder a un post principal como comentarista.
- Modo multirrelato de 2 a 6 turnos: continuar cadenas de respuestas manteniendo el hilo de la conversación.
- Estilo de respuesta corto y directo (media de ~23 caracteres), sin formato Markdown ni listas.
- Ausencia de bloques de razonamiento: no genera etiquetas think por diseño.
- Comprensión de contexto implícito típico del foro (elipsis, ironía, postura no declarada).
- Compatibilidad con tool calling / function calling: no documentada en la model card; al heredar la plantilla de Qwen3.5 podría soportarla, pero no está verificada ni recomendada.
- Capacidades de agente y razonamiento multi-paso: no soportadas de forma fiable; el ajuste está orientado a diálogo corto.
- Capacidades multilingües: limitadas; el ajuste es monolingüe en chino y el comportamiento en otros idiomas no está evaluado.
- Capacidades especiales: no hay visión, audio ni modo thinking; el codificador visual fue eliminado.

## Casos de uso

- Investigación en transferencia de estilo: utilizar el modelo como referencia para estudiar cómo un SFT con LoRA sobre un corpus comunitario modifica el registro, la longitud de respuesta y la distribución de emoticonos respecto al modelo base.
- Modelado de contexto comunitario: simular respuestas de un subforo concreto para analizar dinámicas de interacción, ironía y agresividad en comunidades online, con fines sociolingüísticos o de moderación.
- Generación de datos sintéticos de diálogo coloquial en chino: producir pares user/assistant con estilo de foro para aumentar datasets de entrenamiento de clasificadores de toxicidad o de detección de jerga.
- Pruebas de robustez de filtros de moderación: generar entradas adversarias realistas (insultos, sarcasmo, jerga) para validar que un sistema de moderación externo las detecta correctamente.
- Personajes y bots de rol para entretenimiento: integrar el modelo en una aplicación de chat de rol con un «gate» de moderación en la capa exterior, aprovechando su capacidad de mantener cadenas de 2 a 6 turnos.
- Evaluación comparativa de modelos de rol en chino: usar sus respuestas como línea base estilística frente a otros modelos ajustados para la misma tarea.
- Demostración educativa de ajuste fino: servir como ejemplo reproducible de pipeline LoRA + merge + despliegue con vLLM o llama.cpp en un caso de dominio muy específico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas de entrenamiento y de una evaluación ciega de 100 preguntas:

| Métrica | Valor |
|---|---|
| eval_loss (ep 0,75, step 1.716) | 3,9681 |
| Longitud media de respuesta (base) | 165,0 caracteres |
| Longitud media de respuesta (ep 0,75) | 23,2 caracteres |
| Tasa de deduplicación (100 preguntas) | 100 % |
| Respuestas vacías | 0 |
| Proporción de emoticonos (100 preguntas) | ~5 % |

No hay datos de MMLU, HumanEval, GSM8K ni de benchmarks de diálogo estándar para este modelo.

## Requisitos de hardware

- VRAM estimada en BF16: ~18 GB solo para pesos (17,9 GB de repo), más overhead de activaciones y caché KV; en la práctica se recomienda 24 GB o más para inferencia cómoda.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16. Para GPUs de 16 GB o menos es necesario cuantizar.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) en BF16; en RTX 4080/4070 Ti (16 GB) o inferiores requiere cuantización (por ejemplo, GGUF Q4/Q5 vía llama.cpp).
- Opciones de despliegue: Transformers (ejemplo oficial con `trust_remote_code=True`), vLLM (`vllm serve ... --dtype bfloat16 --max-model-len 4096`) y llama.cpp tras conversión a GGUF. No se documenta soporte explícito de TGI u Ollama, aunque al ser un modelo transformers estándar debería poder adaptarse.
- Latencia y throughput: no disponibles. El autor no publica mediciones de tokens/s ni de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tieba-Sunxiaochuan-Aggressive-9B | ~8,95 B | no disponible (entrenado a 1.536; despliegue sugerido 4.096) | Rol/diálogo de foro chino | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible en la información | Asistente general multilingüe | según modelo base (no indicada aquí) | Hugging Face |
| Alternativas de rol en chino de tamaño similar | no disponible | no disponible | Rol/diálogo | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Contenido potencialmente ofensivo: el modelo está entrenado sobre un subforo caracterizado por burla, sarcasmo y agresividad; puede generar insultos, lenguaje soez y comentarios hirientes. El autor lo declara explícitamente y no representa su postura.
- Riesgo de alucinación: alto en contextos de verificación factual; el modelo prioriza el estilo sobre la exactitud y no debe usarse para datos, consejo médico, legal o financiero.
- No es un asistente general: no está orientado a código, matemáticas ni razonamiento multi-paso; su rendimiento en esas tareas no está evaluado y probablemente sea deficiente.
- Limitación idiomática: el ajuste es en chino; el comportamiento en castellano u otros idiomas no está validado y puede degradarse.
- Longitud de contexto: no documentada; el entrenamiento usó 1.536 tokens, por lo que contextos muy largos pueden degradar la coherencia.
- Licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede infringir políticas de plataformas o normativa de moderación; se recomienda encarecidamente una capa de moderación externa antes de exponerlo en producción.
- Sesgos: el corpus proviene de una comunidad concreta con sesgos demográficos, de género y culturales propios; el modelo puede reproducirlos y amplificarlos.
- Reproducibilidad: el checkpoint elegido (ep 0,75) responde a una selección cualitativa del autor; no hay métricas estándar que permitan comparar objetivamente con otros ajustes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samw0903/Tieba-Sunxiaochuan-Aggressive-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/KrisTHL181/tieba-sunxiaochuan-ruozhi
