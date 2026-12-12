# wwww12332/Tieba-Sunxiaochuan-Aggressive-9B

## Resumen

Tieba-Sunxiaochuan-Aggressive-9B es un ajuste fino por supervisión (SFT) del modelo Qwen/Qwen3.5-9B, desarrollado por el usuario wwww12332, especializado en reproducir el registro conversacional del foro chino Baidu Tieba, concretamente del subforo «Sun Xiaochuan». No es un asistente general: está entrenado para responder como un usuario de ese foro, con réplicas breves, irónicas y coloquiales, tanto a hilos principales como en conversaciones anidadas de varios turnos.

El modelo parte de una base densa de 8.953.803.264 parámetros (aproximadamente 9B), con arquitectura transformer de la familia Qwen3.5 en su variante puramente textual (`Qwen3_5ForCausalLM`), sin el codificador visual del modelo original. Se ha entrenado mediante LoRA (r=32, alpha=64, all-linear) sobre un conjunto de 74.778 diálogos extraídos y limpiados del dataset KrisTHL181/tieba-sunxiaochuan-ruozhi, y posteriormente se han fusionado los pesos con `merge_and_unload()`.

Su relevancia es acotada pero clara: sirve como caso de estudio de transferencia de estilo y modelado de jerga comunitaria en chino, con un pipeline de limpieza de datos documentado (filtrado por reputación, eliminación de ruido, separación por identificador de hilo para evitar fugas) y una selección de checkpoint justificada empíricamente. La licencia es Apache 2.0, pero el propio autor advierte de que la salida puede contener lenguaje agresivo y que no debe usarse como asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen3.5, variante textual (`Qwen3_5ForCausalLM`); sin codificador visual |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de vLLM usa `--max-model-len 4096`; el entrenamiento usó secuencias de 1536 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el autor indica compatibilidad con llama.cpp vía conversion a GGUF |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, pesos completos fusionados); conversion a GGUF mencionada |
| Tamano del repositorio | 17,9 GB |
| Modelo base | Qwen/Qwen3.5-9B |
| Metodo de ajuste | LoRA (r=32, alpha=64, all-linear) fusionado con `merge_and_unload()` |
| Dataset de entrenamiento | KrisTHL181/tieba-sunxiaochuan-ruozhi (74.778 muestras) |
| Plantilla de chat | ChatML (sin bloque de razonamiento) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-9B base, un transformer denso de aproximadamente 9B parámetros. El autor ha eliminado el codificador visual y los preprocesadores multimodales no utilizados, dejando un modelo puramente de texto, y ha completado los identificadores de fin de secuencia (`eos_token_id: [248046, 248044]`, correspondientes a `<|im_end|>` y `<|endoftext|>`) para garantizar compatibilidad con Transformers, vLLM y llama.cpp.

El entrenamiento se realizó con SFT sobre 74.778 diálogos construidos a partir de 1.490.000 registros originales del subforo Sun Xiaochuan, tras un proceso de purificación de dominio, eliminación de ruido (posts vacíos, cadenas de teclado, respuestas de tipo «+3», enlaces, cadenas magnéticas, menciones) y extracción de dos tipos de muestra: 35.574 respuestas directas a hilos principales (47,6%) y 39.204 conversaciones anidadas de 2 a 6 turnos (52,4%). La partición entre entrenamiento y validación se hizo por identificador de hilo (`tid`), con 14.952 hilos independientes, para evitar fugas de datos. La pérdida se calcula únicamente sobre los tokens de la respuesta del asistente.

La configuración de entrenamiento emplea AdamW con un learning rate máximo de 3e-5, programación coseno sobre 5 épocas planificadas, batch efectivo de 32 (per_device_bs=4, grad_accum=4, DDP sobre 2 GPU) y longitud máxima de secuencia de 1536. Se seleccionó el checkpoint de la época 0,75 (step 1.716), con `eval_loss = 3.9681`, por ofrecer el mejor equilibrio entre ajuste de estilo, coherencia conversacional y ausencia de repetición en una evaluación ciega de 100 preguntas. Una innovación destacable es la inyección dinámica de un system prompt con glosario de jerga y emojis solo cuando la muestra los contiene, lo que reduce la contaminación estilística en conversaciones normales.

## Capacidades

- Generación de texto conversacional en chino con registro coloquial de foro (Baidu Tieba, subforo Sun Xiaochuan).
- Respuesta a hilos principales en un solo turno, con réplicas breves y directas (longitud media de 23,2 caracteres frente a 165,0 del modelo base).
- Conversación multi-turno anidada (2 a 6 turnos) manteniendo el hilo argumental y el tono.
- Empleo natural de jerga, abreviaturas y combinaciones de emojis propios de la comunidad, con inyección dinámica de glosario.
- Supresión del modo de razonamiento: no genera bloques de etiquetas think ni listas en formato Markdown.
- No soporta tool calling ni function calling de forma nativa (no documentado).
- No soporta agentes ni razonamiento multi-paso planificado.
- Capacidad multilingüe limitada al chino; no se documentan otros idiomas.
- Sin capacidades de visión, audio ni modalidades adicionales.

## Casos de uso

- Investigación en transferencia de estilo: el modelo permite estudiar cómo un ajuste fino con LoRA sobre 74.778 muestras modifica el registro de un modelo base de 9B, sirviendo como referencia metodológica para experimentos de personalidad o estilo.
- Modelado de jerga comunitaria: útil para analizar la evolución de abreviaturas, emojis y expresiones del subforo Sun Xiaochuan, con un glosario dinámico ya integrado en el entrenamiento.
- Generación de datos sintéticos de foro: puede producir réplicas verosímiles para aumentar corpus de diálogo coloquial chino destinados a otros entrenamientos, siempre con revisión humana.
- Simulación de conversaciones para evaluación de moderación: al generar respuestas potencialmente agresivas o irónicas, sirve para probar sistemas de filtrado y clasificadores de toxicidad en chino.
- Prototipos de chatbots de entretenimiento: integrado en vLLM con `--max-model-len 4096`, puede desplegarse como bot de rol en entornos cerrados y con una pasarela de moderación externa obligatoria.
- Estudio de dinámicas de conversación anidada: su entrenamiento con un 52,4% de muestras multi-turno lo hace adecuado para investigar cómo se mantiene el contexto en hilos de discusión con respuestas encadenadas.
- Docencia y divulgación sobre ajuste fino: el repositorio documenta con detalle el pipeline de limpieza, la configuración de LoRA y la selección de checkpoint, lo que lo convierte en un ejemplo didáctico reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta métricas internas de evaluación cualitativa sobre 100 preguntas: longitud media de respuesta de 23,2 caracteres (frente a 165,0 del modelo base), tasa de deduplicación del 100%, cero respuestas vacías y una proporción de emojis estable en torno al 5%. También se indica `eval_loss = 3.9681` para el checkpoint seleccionado.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18 GB solo para los pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 24 GB para inferencia con contexto moderado.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 6000 Ada para despliegue en producción; una RTX 4090 (24 GB) puede alojar el modelo en BF16 con contexto limitado o en cuantización de 8 bits.
- GPU de consumo: cabe en RTX 4090 y, con cuantización a 4 bits vía GGUF, en tarjetas de 12-16 GB como RTX 4080 o RTX 4070 Ti, a costa de cierta pérdida de calidad.
- Opciones de despliegue: Transformers (con `trust_remote_code=True`), vLLM (`vllm serve` con `--dtype bfloat16 --max-model-len 4096`), llama.cpp tras conversión a GGUF y, presumiblemente, Ollama y TGI mediante los mismos formatos.
- Latencia y throughput: no disponibles en la informacion proporcionada. El ejemplo de vLLM sugiere un uso con contexto de 4096 tokens, pero no se aportan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tieba-Sunxiaochuan-Aggressive-9B | ~9B (denso) | No disponible | SFT de estilo de foro chino | Apache 2.0 | Hugging Face (145 descargas) |
| Qwen/Qwen3.5-9B (base) | ~9B (denso) | No disponible | Asistente general y razonamiento | Apache 2.0 | Hugging Face |
| Modelos de rol en chino de tamaño similar | No disponible | No disponible | Roleplay general | Variable | Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada. Frente a su modelo base, la diferencia principal es el estilo: el ajuste reduce la longitud de respuesta de 165 a 23 caracteres de media y elimina el modo de razonamiento, a cambio de perder capacidades de asistente general, código y verificación factual.

## Limitaciones y advertencias

- El modelo genera de forma deliberada respuestas con tono agresivo, irónico, coloquial y potencialmente ofensivo; el propio autor lo etiqueta como «Aggressive» y advierte de que no representa su posición.
- Riesgo elevado de alucinación en contextos factuales: no está entrenado para verificación de hechos, matemáticas, código ni asesoramiento médico, legal o financiero.
- Uso comercial permitido por la licencia Apache 2.0, pero el autor recomienda encarecidamente desplegar una pasarela de moderación externa si se expone en un servicio público.
- Cobertura lingüística limitada al chino; no se documentan capacidades en otros idiomas.
- Longitud de contexto no especificada en la model card; el ejemplo de despliegue usa 4096 tokens y el entrenamiento se realizó con secuencias de 1536, por lo que el rendimiento más allá de ese rango no está validado.
- El sesgo del corpus (subforo Sun Xiaochuan) puede reproducir estereotipos, jerga ofensiva y dinámicas de confrontación propias de esa comunidad.
- No soporta tool calling, agentes ni razonamiento multi-paso, lo que limita su integración en pipelines automatizados más allá de la generación de texto.
- El checkpoint seleccionado (época 0,75) prioriza el estilo sobre la fidelidad semántica; el `eval_loss` de 3,9681 indica un ajuste moderado, no exhaustivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wwww12332/Tieba-Sunxiaochuan-Aggressive-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/KrisTHL181/tieba-sunxiaochuan-ruozhi
