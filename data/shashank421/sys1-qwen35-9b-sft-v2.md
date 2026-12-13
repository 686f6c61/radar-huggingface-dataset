# shashank421/sys1-qwen35-9b-sft-v2

## Resumen

sys1-qwen35-9b-sft-v2 es un ajuste fino supervisado (SFT) del modelo Qwen3.5-9B desarrollado por el usuario shashank421 y publicado en Hugging Face bajo licencia Apache 2.0. El modelo conserva la arquitectura original Qwen3_5ForCausalLM con 8.953.803.264 parametros y una ventana de contexto nativa de 262.144 tokens, y esta especializado en un contrato de "System-1": respuestas directas sin modo de razonamiento extendido y salida en JSON estrictamente minificado que comienza en el primer token.

La propuesta del modelo es eliminar el coste y la variabilidad del modo de pensamiento (etiquetas think) que incorporan muchos modelos actuales, forzando una salida estructurada y determinista desde el primer token. Esto lo orienta a pipelines de produccion donde se necesita parsear la respuesta de forma fiable, baja latencia y compatibilidad con servidores de inferencia sin flags adicionales.

El nombre de la publicacion menciona entrenamiento sobre modalidades de audio e imagen ("Audio+Image+Type-Strict"), aunque la model card no detalla la composicion del dataset ni los datos multimodales empleados. El repositorio ocupa 17,9 GB en formato safetensors y esta etiquetado como compatible con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForCausalLM) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos (max_position_embeddings) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5, con la clase Qwen3_5ForCausalLM y 8.953.803.264 parametros, por debajo del limite de 9.000 millones que declara el autor. Mantiene la ventana de contexto nativa de 262.144 tokens del modelo base, lo que permite procesar documentos extensos y conversaciones multi-turno largas sin truncamiento.

El ajuste es un SFT (supervised fine-tuning) sobre Qwen/Qwen3.5-9B. La model card indica que el contrato "System-1" esta integrado en tokenizer_config.json y chat_template.jinja, de modo que el modelo no emite etiquetas think y devuelve JSON minificado con la llave de apertura en el primer token. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detalla la innovacion tecnica del entrenamiento multimodal mencionado en el titulo.

## Capacidades

- Generacion de texto conversacional en formato de chat, con plantilla propia incluida en el repositorio.
- Salida estructurada estricta: JSON minificado que comienza en el primer token, pensado para parsing directo.
- Modo sin razonamiento extendido: no genera etiquetas think, lo que reduce latencia y tokens de salida.
- Contexto largo de hasta 262.144 tokens nativos, adecuado para documentos y dialogos extensos.
- Compatibilidad con endpoints y con servidores de inferencia tipo vLLM sin flags adicionales.
- Capacidades multimodales (audio e imagen) mencionadas en el titulo de la publicacion, sin documentacion tecnica que las respalde.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Extraccion de datos estructurados: el modelo devuelve JSON minificado desde el primer token, lo que simplifica el parsing en pipelines de ingestion de documentos y evita post-procesado de texto libre.
- Clasificacion y etiquetado por lotes: al no activar modo de razonamiento, el coste por peticion es menor y el throughput mayor en tareas de etiquetado masivo.
- Backend de agentes con salida tipada: la respuesta JSON estricta encaja como capa de decision en agentes que esperan objetos validables por esquema.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir o extraer informacion de contratos, informes o expedientes completos en una sola pasada.
- Servicio de chat en produccion: el despliegue con vLLM sin flags y la plantilla de chat incluida facilitan la integracion detras de una API compatible con OpenAI.
- Generacion de codigo o SQL estructurado: la salida JSON permite devolver objetos con campos como lenguaje, codigo y explicacion de forma parseable.
- Prototipado rapido de asistentes conversacionales: el formato de chat y el contexto largo permiten mantener historiales extensos sin gestion manual de truncamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en precision completa (bf16/fp16): aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para inferencia comoda.
- Cuantizacion: no se publican pesos GGUF ni cuantizados, por lo que el uso en VRAM reducida requeriria convertir los safetensors a formatos como GPTQ, AWQ o GGUF.
- GPU recomendadas: A100 40/80 GB, H100 para contexto completo de 262.144 tokens; en consumer, una RTX 4090 (24 GB) puede alojar los pesos en bf16 con contexto moderado, y GPUs de 16 GB requeririan cuantizacion.
- Despliegue: vLLM es la opcion documentada por el autor (`vllm serve shashank421/sys1-qwen35-9b-sft-v2 --max-model-len 131072`); tambien es compatible con transformers y, previa conversion, con llama.cpp u Ollama.
- Latencia y throughput: no disponibles; el modo sin razonamiento reduce el numero de tokens generados frente a modelos con thinking, lo que en principio mejora la latencia, pero no hay cifras publicadas.
- Nota: el contexto completo de 262.144 tokens exige gran cantidad de memoria para la cache KV; el autor sugiere servir con max-model-len de 131.072.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| sys1-qwen35-9b-sft-v2 | 8.953.803.264 | 262.144 | Apache 2.0 | SFT con salida JSON estricta y sin modo think |
| Qwen/Qwen3.5-9B (base) | no disponible | no disponible | no disponible en la informacion | Modelo base del ajuste; incluye modo de razonamiento |
| Otros modelos de ~9B | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion por la comunidad.
- La model card es muy escueta: no documenta dataset de entrenamiento, evaluaciones, sesgos ni comportamiento fuera del contrato JSON.
- El contrato de salida JSON estricto puede dificultar tareas que requieran texto libre o conversacion abierta; conviene validar el formato en cada caso de uso.
- Las capacidades de audio e imagen mencionadas en el titulo no estan documentadas tecnicamente y no deben asumirse sin verificacion.
- Riesgo de alucinacion inherente a los modelos generativos; la salida estructurada no garantiza veracidad del contenido.
- Idiomas soportados no declarados: el rendimiento multilingue es incierto.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de benchmarks y de documentacion de entrenamiento desaconseja su adopcion en produccion sin evaluacion propia.
- El contexto completo de 262.144 tokens implica un coste de memoria elevado; el autor recomienda limitar a 131.072 en servicio.

## Enlaces

- Hugging Face: https://huggingface.co/shashank421/sys1-qwen35-9b-sft-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
