# posttrainllm/vibethinker-3b-mlx

## Resumen

VibeThinker-3B en formato MLX es una conversión del modelo base WeiboAI/VibeThinker-3B, un modelo de lenguaje de 3.085.938.688 parámetros (~3,09 B) orientado a razonamiento matemático, generación de código e instrucciones, desarrollado originalmente por WeiboAI y empaquetado para Apple Silicon por PostTrainLLM. Utiliza una arquitectura Qwen2 (`Qwen2ForCausalLM`) con pesos en BF16 Safetensors y está pensado para experimentos locales de razonamiento en equipos con chips de Apple.

El modelo se publica con licencia MIT y soporte declarado únicamente para inglés. Su relevancia radica en que permite ejecutar un modelo de razonamiento de tamaño compacto (3 B) en hardware de consumo Apple mediante MLX, sin necesidad de GPUs dedicadas. No obstante, el propio autor advierte de que la paridad numérica frente al modelo original de WeiboAI no está verificada y que el soporte de tool calling nativo no ha sido validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (`Qwen2ForCausalLM`), transformer decoder-only |
| Parametros totales | 3.085.938.688 (~3,09 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (2 shards BF16, 6,17 GB combinados) + índice de pesos, tokenizer y chat template; librería MLX |

## Arquitectura y entrenamiento

El checkpoint es una conversión directa del modelo WeiboAI/VibeThinker-3B a formato MLX. La configuración (`config.json`) especifica `Qwen2ForCausalLM`, es decir, una arquitectura transformer decoder-only con atención causal estándar de la familia Qwen2. Los pesos se distribuyen en dos shards BF16 Safetensors que suman 6,17 GB, acompañados de índice de pesos, tokenizer y plantilla de chat.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. El autor de la conversión indica que WeiboAI entrenó el modelo fuente y que PostTrainLLM se limitó a empaquetar los pesos para MLX. Existe un experimento separado de destilación agéntica (`posttrainllm/vibethinker-3b-agentic-distilled`) con pesos distintos; esta conversión corresponde a la línea base de razonamiento.

## Capacidades

- Generación de texto en inglés con modo conversacional e instruction-following.
- Razonamiento matemático, con un harness de evaluación GSM8K incluido en el repositorio de PostTrainLLM.
- Generación de código (etiqueta `code` en la model card).
- Razonamiento de tipo GPQA (etiqueta `gpqa`), orientado a preguntas de nivel avanzado.
- Soporte de tool calling: no validado según el autor.
- Capacidades de agente y razonamiento multi-paso: no verificadas en esta conversión.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo de razonamiento extendido (etiquetas think): no confirmado en la información disponible.

## Casos de uso

- Experimentos locales de razonamiento en Apple Silicon: el modelo se carga con `mlx_lm.generate` y permite probar prompts matemáticos y de lógica directamente en un Mac con chip M-series, sin GPU dedicada.
- Evaluación comparativa de conversiones MLX: útil para contrastar las salidas de esta conversión frente al modelo original de WeiboAI usando las mismas preguntas y ajustes de generación, tal como sugiere el autor.
- Resolución de problemas aritméticos y de palabras: el harness GSM8K del repositorio muestra cómo formatear preguntas y extraer la respuesta entera final, lo que sirve como base para pipelines de evaluación de matemáticas.
- Generación de código en entornos de desarrollo locales: al ser un modelo de 3 B en BF16, cabe en memoria unificada de un Mac y puede usarse para autocompletado o asistencia de código sin conexión.
- Prototipado de asistentes conversacionales en inglés: la plantilla de chat incluida permite montar un chatbot básico de instrucciones con `mlx_lm` para pruebas internas.
- Investigación sobre destilación y ajuste: al existir una variante agéntica destilada, este checkpoint sirve como línea base para comparar efectos de técnicas de post-entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la información disponible. El autor menciona únicamente una comprobación histórica de 40 preguntas de GSM8K en el registro de conversión, sin salidas emparejadas frente al modelo original, por lo que la paridad numérica y el rendimiento general de razonamiento quedan sin verificar.

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K (subconjunto de 40 preguntas) | no disponible | Comprobación histórica sin paridad verificada frente al modelo original |
| Resto de benchmarks | no disponible | Sin datos publicados |

## Requisitos de hardware

- VRAM/memoria estimada: los pesos en BF16 ocupan 6,17 GB; en memoria unificada de Apple Silicon se necesitan aproximadamente 7-8 GB considerando overhead de ejecución.
- GPU recomendadas: chips de Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No está pensado para GPUs NVIDIA/AMD en este formato.
- Cabe en hardware de consumo: sí, en Macs con al menos 8-16 GB de memoria unificada; no aplica a GPUs de consumo convencionales en formato MLX.
- Opciones de despliegue: `mlx-lm` (librería oficial de MLX para modelos de lenguaje). Para otros runtimes sería necesario convertir los pesos a otro formato, no incluido en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| posttrainllm/vibethinker-3b-mlx | ~3,09 B | no disponible | Sin benchmarks verificados | MIT | Hugging Face, formato MLX |
| WeiboAI/VibeThinker-3B (modelo base) | ~3,09 B | no disponible | Sin datos en esta ficha | no disponible | Hugging Face |
| posttrainllm/vibethinker-3b-agentic-distilled | no disponible | no disponible | No comparable (variante destilada) | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de otros autores de la misma categoría.

## Limitaciones y advertencias

- Paridad numérica no verificada frente al modelo original de WeiboAI; las salidas pueden diferir y el rendimiento real de razonamiento está sin confirmar.
- Tool calling nativo no validado; no debe asumirse en producción.
- Soporte únicamente en inglés según los metadatos; no hay evidencia de capacidades multilingües.
- Longitud de contexto no disponible en la información proporcionada.
- Riesgo de alucinación inherente a modelos de 3 B en tareas de razonamiento; los resultados matemáticos deben validarse.
- El formato MLX limita el despliegue a ecosistema Apple; para servidores con GPU sería necesaria una conversión adicional.
- La model card advierte de que el ejemplo de carga con `mlx_lm.generate` no se ha ejecutado contra esta revisión concreta.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base si se redistribuye.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/posttrainllm/vibethinker-3b-mlx
- Modelo base: https://huggingface.co/WeiboAI/VibeThinker-3B
- Registro de conversión: https://github.com/PostTrainLLM/posttrainllm/blob/5b6455a1f04ef4c1f26dacda316003f477cc877d/docs/factory/public-artifacts.md?plain=1#L311-L329
- Harness GSM8K: https://github.com/PostTrainLLM/posttrainllm/blob/5b6455a1f04ef4c1f26dacda316003f477cc877d/scripts/gsm8k_eval.py#L44-L63
- Variante agéntica destilada: https://huggingface.co/posttrainllm/vibethinker-3b-agentic-distilled/tree/fb42138b8f023308d9fee9ab87caa484c0d58a1a
- Evidencia y limitaciones: https://posttrainllm.com/artifacts/vibethinker-3b-mlx
- Listado de ficheros fijado: https://huggingface.co/posttrainllm/vibethinker-3b-mlx/tree/418410f3fd2587976c1e50838c7024e3994c3511
- Configuración: https://huggingface.co/posttrainllm/vibethinker-3b-mlx/blob/418410f3fd2587976c1e50838c7024e3994c3511/config.json
- MLX LM: https://github.com/ml-explore/mlx-lm
