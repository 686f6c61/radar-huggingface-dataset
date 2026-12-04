# whcl412/FinchAI-Rune4

## Resumen

FinchAI-Rune4 es un ajuste fino mediante LoRA, fusionado en los pesos finales, del modelo Qwen3.5-4B de Alibaba. Lo desarrolla el usuario whcl412 bajo la etiqueta FinchAI y está pensado como asistente local: respuestas concisas, sin fórmulas de cortesía, con capacidad de invocar herramientas y de leer documentos largos. No pretende enseñar conocimiento nuevo al modelo base, sino estabilizar y constrenir comportamientos que el modelo base ya posee pero ejecuta de forma inconsistente.

El modelo parte de la arquitectura qwen3_5, una variante de transformer con atención lineal híbrida, y conserva el torreón visual del modelo base, aunque este no se ha entrenado. El contexto nativo del modelo base es de 256K tokens, si bien el entrenamiento del ajuste solo cubrió hasta 24K. El resultado son 4.539 millones de parámetros en bf16 (unos 8,48 GiB), licencia Apache 2.0 y soporte declarado de chino e inglés.

Su relevancia actual reside en que demuestra un patrón de ajuste muy económico (menos de 40 minutos de entrenamiento en dos fases) para convertir un modelo base de 4B en un asistente local con comportamiento predecible en tool calling y recuperación de detalles en documentos largos, un caso de uso habitual en despliegues sobre hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer con atención lineal híbrida), clase Qwen3_5ForConditionalGeneration |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens nativos del modelo base; entrenamiento del ajuste solo hasta 24K |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en bf16) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea la arquitectura qwen3_5, que combina atención lineal con atención estándar y se expone mediante la clase `Qwen3_5ForConditionalGeneration`, de carácter multimodal (image-text-to-text). FinchAI-Rune4 conserva esa estructura completa, incluido el torreón visual, pero el ajuste se aplicó únicamente sobre el componente lingüístico. El ajuste consistió en un LoRA con r=16, alpha=32 y 7 capas de proyección, posteriormente fusionado en los pesos finales.

El entrenamiento se dividió en dos fases deliberadamente separadas. La fase 1 usó 1408 muestras cortas con learning rate 2e-5 durante 352 pasos (11,5 minutos), con una mezcla de multiturno (302), conocimiento sin herramientas (275), código (210), chat (200), tool calling (150), rechazo de peticiones peligrosas (100, incluidas 12 muestras de peticiones aparentemente sensibles pero legítimas), identidad (90) y aclaración mediante pregunta (82). La fase 2 usó 35 muestras largas de 11K a 24K tokens con learning rate 1e-5 durante 9 pasos (25,8 minutos). La separación es la innovación metodológica clave: mezclar ambas fases habría hecho que las muestras largas absorbieran el 94% del gradiente, arrasando las capacidades de conversación corta. La pérdida final fue de 0,0052.

## Capacidades

- Generación de texto conversacional en chino e inglés con estilo conciso y directo, sin fórmulas de cortesía ni repetición de la pregunta.
- Tool calling en formato Qwen (`<tool_call><function=...><parameter=...>`), con parámetros copiados literalmente y capacidad de solicitar aclaración cuando faltan datos en lugar de inventarlos.
- Razonamiento multi-turno con resolución de referencias y anáforas en conversaciones encadenadas.
- Recuperación de detalles dispersos en documentos largos (hasta 24K tokens entrenados), incluyendo referencias a secciones y valores concretos.
- Generación y lectura de código en contextos técnicos.
- Rechazo de peticiones peligrosas, con ejemplos positivos entrenados para no confundir peticiones sensibles legítimas con solicitudes dañinas.
- Modo de pensamiento activable mediante `enable_thinking` en la plantilla de chat, con el razonamiento forzado a escribirse en chino.
- Identidad propia entrenada: se presenta como FinchAI-Rune4, asistente local.
- Capacidad visual heredada del modelo base, presente en la arquitectura pero no entrenada durante el ajuste.

## Casos de uso

- Asistente de operaciones y soporte técnico: el modelo está entrenado específicamente con datos de operación técnica en chino, por lo que puede diagnosticar problemas de latencia, leer logs y proponer pasos de verificación concretos sin rodeos.
- Automatización de atención al cliente multi-turno: mantiene el hilo de la conversación, resuelve referencias a mensajes anteriores y evita respuestas de relleno, lo que reduce la longitud media de las interacciones.
- Agente local con invocación de herramientas: el formato Qwen de tool calling es estable y copia parámetros como rutas de fichero carácter a carácter, adecuado para integrarse en un orquestador que parsee `content` con expresiones regulares.
- Análisis de documentación técnica extensa: puede localizar detalles concretos dispersos en manuales de 11K a 24K tokens, como números de sección, algoritmos o parámetros de configuración, un caso típico de consulta sobre documentación interna.
- Asistente de programación en pipelines de CI/CD: la generación de código y la lectura de fragmentos encajan en tareas de revisión automática o generación de parches acotados, aunque no debe asumirse razonamiento complejo.
- Despliegue en estación de trabajo con GPU de consumo: con 4.539 millones de parámetros en bf16 (8,48 GiB), cabe en GPUs de 12-16 GB de VRAM y permite un asistente totalmente local sin dependencia de la nube.
- Filtrado de seguridad en aplicaciones de chat: el entrenamiento de rechazo con ejemplos positivos permite distinguir peticiones dañinas de peticiones sensibles legítimas, útil como capa de moderación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de FinchAI-Rune4 en la información disponible. La model card cita métricas del modelo base Qwen3.5-4B, que se recogen a continuación como referencia del punto de partida, no del ajuste.

| Benchmark | Qwen3.5-4B (base, citado en la model card) |
|---|---|
| MMLU-Pro | 79,1 |
| GPQA | 76,2 |
| RULER 128K | 84,63 |

No hay datos de evaluación del modelo ajustado en MMLU, HumanEval, GSM8K ni en pruebas específicas de tool calling o recuperación en contexto largo.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: unos 8,5 GiB solo de pesos, más overhead de activaciones y caché KV; en la práctica, 10-12 GiB para contexto moderado.
- GPU profesionales: A100, H100 y L40S sin problema; también tarjetas de 16 GB como A4000 o RTX 4080.
- GPU de consumo: cabe en RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB) y RTX 3090 (24 GB). En tarjetas de 8-12 GB requeriría cuantización, no documentada en la información disponible.
- Opciones de despliegue: transformers con `device_map="auto"` y `trust_remote_code=True` según la model card; vLLM, llama.cpp, Ollama o TGI no están documentados para este modelo en la información proporcionada.
- Latencia y throughput: no disponibles.
- Advertencia operativa: es necesario cargar el tokenizer desde un directorio separado con los cinco ficheros indicados (`tokenizer.json`, `tokenizer_config.json`, `vocab.json`, `merges.txt`, `chat_template.jinja`) y pasar explícitamente `eos_token_id=[248046, 248044]`; de lo contrario la generación no se detiene.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| FinchAI-Rune4 | 4.539 M | 256K nativo (entrenado a 24K) | Apache 2.0 | Ajuste LoRA fusionado de Qwen3.5-4B, orientado a asistente local y tool calling |
| Qwen3.5-4B (base) | 4.539 M | 256K | Apache 2.0 | Modelo base multimodal; respuestas más verbosas y tool calling menos estable |
| Alternativas de 4B comparables | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos de la misma categoría en la información proporcionada |

No se dispone de benchmarks del modelo ajustado que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Con 4.539 millones de parámetros, el razonamiento matemático y lógico multi-paso es claramente inferior al de modelos de 9B o más; no debe usarse para tareas que exijan deducción compleja.
- El entrenamiento en contexto largo solo cubrió hasta 24K tokens; aunque el modelo base soporta 256K, el comportamiento más allá de 24K no está entrenado y puede degradarse.
- El torreón visual se conserva pero no se entrenó: las imágenes pasan por el encoder, pero la calidad de las respuestas visuales no está garantizada.
- Los datos de entrenamiento se centran en escenarios técnicos y de operación en chino; el rendimiento en otros dominios y en inglés es notablemente más débil.
- La pérdida final de 0,0052 indica riesgo de sobreajuste; el rendimiento caerá al cambiar a dominios no representados en el conjunto de entrenamiento.
- Riesgo de alucinación inherente a un modelo de 4B, especialmente en preguntas de conocimiento factual fuera del dominio de entrenamiento.
- El tool calling usa un formato XML propio de Qwen que el host debe parsear con expresiones regulares; no es JSON estándar ni el formato de otros modelos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B por si añade restricciones adicionales.
- La configuración de generación requiere pasar dos tokens de fin de secuencia de forma explícita; omitirlo provoca generación indefinida hasta `max_new_tokens`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/whcl412/FinchAI-Rune4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
