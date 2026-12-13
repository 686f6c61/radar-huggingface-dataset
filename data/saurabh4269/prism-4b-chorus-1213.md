# saurabh4269/Prism-4B-Chorus-1213

## Resumen

Prism-4B-Chorus-1213 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario saurabh4269 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de 4.022.468.096 parametros (4B) orientado a la extraccion de informacion estructurada: recibe un documento, una pregunta y un JSON Schema, y devuelve una respuesta en JSON. El modelo parte de la arquitectura transformer densa de Qwen3 y conserva la ventana de contexto nativa de 262.144 tokens del modelo base.

El ajuste se realizo con LoRA de tipo completion-only sobre 384 documentos generados programaticamente con objetivos JSON calculados, y posteriormente se anadieron 1536 ejemplos sinteticos adicionales. La variante Chorus incorpora ademas un LoRA de rango 16 fusionado en BF16 sobre 112 ejemplos sinteticos con revisiones de diseno a cuatro voces, llamadas telefonicas y replay multidominio. Todos los datos de entrenamiento y las etiquetas de verificacion son sinteticos.

Su relevancia radica en que ofrece un modelo pequeno (4B), desplegable en hardware modesto, especializado en tareas de extraccion JSON con esquema, un caso de uso muy demandado en pipelines de datos y agentes. No obstante, se trata de un modelo con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados y con un conjunto de entrenamiento puramente sintetico, lo que limita las garantias de calidad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (limite nativo preservado del modelo base) |
| Tipos de cuantizacion | no disponible (el autor solo menciona pesos BF16 fusionados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507, un modelo de 4B parametros con atencion estandar y ventana de contexto de 262.144 tokens. Sobre esa base se aplico un ajuste fino con LoRA de tipo completion-only (solo se calcula la perdida sobre los tokens de respuesta) usando 384 documentos generados programaticamente con objetivos JSON calculados. Posteriormente se anadieron 1536 ejemplos programaticos adicionales o grupos, y la variante Chorus incorpora un LoRA de rango 16 fusionado en BF16 sobre 112 ejemplos sinteticos con revisiones de diseno a cuatro voces, llamadas telefonicas y replay multidominio.

Una innovacion destacable es la modificacion de la plantilla de chat (Jinja): el modelo espera recibir un documento, una pregunta y un JSON Schema, y produce la respuesta estructurada. La variante Chorus anade resumenes aritmeticos opcionales de listas de items, tramos de GST (impuesto sobre bienes y servicios) y saldos acumulados, calculados unicamente a partir del mensaje actual del usuario. El autor indica que el desarrollo fue asistido por IA y que no se usaron registros de practicas de competicion ni datos SOB. No se especifica el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y extraccion de informacion estructurada en formato JSON a partir de un documento, una pregunta y un JSON Schema.
- Cumplimiento de esquemas JSON definidos por el usuario para salidas verificables.
- Razonamiento aritmetico basico sobre listas de items, tramos de GST y saldos acumulados (variante Chorus).
- Conversacion multi-turno mediante plantilla de chat modificada.
- Procesamiento de contextos largos gracias a la ventana nativa de 262.144 tokens.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el modelo base Qwen3-4B-Instruct-2507 es de texto.

## Casos de uso

- Extraccion de datos de facturas y recibos: el modelo recibe el texto OCR de una factura, una pregunta sobre los campos deseados y un JSON Schema con importes, fechas y emisor, y devuelve el JSON estructurado. Es adecuado por su entrenamiento especifico en extraccion con esquema y por el bajo coste de un modelo de 4B.
- Procesamiento de documentos legales o administrativos: con 262.144 tokens de contexto puede ingerir contratos o expedientes completos y extraer clausulas concretas segun un esquema predefinido.
- Pipelines ETL de datos no estructurados: integrado con vLLM (etiqueta declarada por el autor) para convertir texto libre en registros JSON validables antes de insertarlos en una base de datos.
- Verificacion de saldos y resumenes contables: la variante Chorus calcula resumenes aritmeticos de listas de items y saldos acumulados a partir del mensaje del usuario, util para conciliacion basica de extractos.
- Asistencia en atencion al cliente con salida estructurada: generar respuestas o clasificaciones en JSON para enrutar tickets, siempre con verificacion humana de los campos numericos.
- Prototipado rapido en entornos con GPU de consumo: al ser un modelo de 4B en BF16 (aproximadamente 8 GB de pesos), puede ejecutarse en una unica GPU consumer para pruebas de extraccion antes de escalar a modelos mayores.
- Generacion de esquemas de prueba en investigacion: util para experimentar con extraccion JSON guiada por esquema en dominios sinteticos, dado que el entrenamiento fue completamente sintetico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 12-16 GB para contextos moderados.
- Cuantizacion: el autor no publica versiones cuantizadas (GGUF, AWQ, GPTQ); habria que generarlas a partir de los safetensors.
- GPU recomendadas: A100 o H100 para contextos largos y alto throughput; RTX 4090 (24 GB) para inferencia comoda en BF16; RTX 3090 o 4080 (16-24 GB) como minimo practico.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas en BF16; con cuantizacion a 8 bits o 4 bits cabria en 8-12 GB, aunque no se ofrecen pesos cuantizados oficiales.
- Opciones de despliegue: transformers (libreria declarada), vLLM (etiqueta del autor), text-generation-inference (etiqueta del autor) y endpoints compatibles. llama.cpp u Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponibles. El autor advierte que los contextos largos pueden superar los objetivos de latencia interactiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Prism-4B-Chorus-1213 | 4,02B | 262.144 | Apache 2.0 | Extraccion JSON con esquema (fine-tune sintetico) | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | 262.144 | Apache 2.0 | Instruccion general | Ampliamente disponible |
| Modelos de extraccion JSON de 3-8B | variable | variable | variable | Extraccion estructurada | no disponible (sin datos verificables en la informacion) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Prism-4B-Chorus-1213 con alternativas; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintetico: todos los ejemplos y etiquetas de verificacion son generados programaticamente, lo que puede provocar un ajuste deficiente a distribuciones reales de documentos.
- Riesgo de alucinacion en campos numericos: el autor recomienda explicitamente verificar las salidas numericas y revisar el OCR y las correcciones finales.
- Ausencia de benchmarks: no hay evidencia publicada de calidad (MMLU, HumanEval, GSM8K ni metricas de extraccion), por lo que no puede validarse su rendimiento frente al modelo base.
- Cero adopcion: 0 descargas y 0 likes en el momento de la consulta; sin comunidad que reporte fallos.
- Idiomas no declarados: no se especifica que lenguas soporta; el modelo base Qwen3 es multilingue, pero el fine-tuning podria haber degradado idiomas no representados en los datos sinteticos.
- Plantilla de chat modificada: requiere usar la plantilla Jinja incluida; plantillas estandar de Qwen3 pueden producir salidas incorrectas.
- Decodificacion greedy recomendada: el autor indica usar decodificacion greedy, lo que limita el uso de muestreo y tecnicas de decodificacion especulativa.
- Latencia en contextos largos: contextos cercanos a 262.144 tokens pueden superar objetivos interactivos.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3-4B-Instruct-2507 conviene verificar las condiciones del modelo base (tambien Apache 2.0).
- Desarrollo asistido por IA: el autor lo declara; la calidad del proceso de anotacion no es verificable de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saurabh4269/Prism-4B-Chorus-1213
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de Qwen3 (referencia del modelo base): https://github.com/QwenLM/Qwen3
- vLLM: https://github.com/vllm-project/vllm
- Text Generation Inference: https://github.com/huggingface/text-generation-inference
