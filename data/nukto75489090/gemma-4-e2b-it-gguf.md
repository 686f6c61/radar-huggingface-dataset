# Nukto75489090/gemma-4-E2B-it-GGUF

## Resumen

Gemma 4 E2B-it es la variante instruction-tuned mas pequena de la familia Gemma 4 de Google DeepMind, disenada para ejecucion en dispositivo (telefonos, portatiles y edge). Con una arquitectura hibrida que intercala atencion local de ventana deslizante (512 tokens) con atencion global, el modelo maneja texto, imagen y audio de entrada, generando texto como salida. El repositorio analizado es una cuantizacion GGUF (formato Unsloth Dynamic 2.0) del checkpoint oficial de Google, publicada por un tercero (Nukto75489090) y con tamano de repo de 80,7 GB.

El modelo declara 4.647.450.147 parametros en los metadatos del Hub, aunque la model card de Google describe al E2B como 2,3B efectivos (5,1B contando embeddings) con 35 capas. Esta discrepancia entre los metadatos del repo y la documentacion oficial debe tenerse en cuenta al planificar despliegues. La familia Gemma 4 introduce razonamiento configurable (modo think), soporte nativo de system prompt, function calling y una ventana de contexto de 128K tokens en los modelos pequenos.

Su relevancia actual estriba en que combina multimodalidad (incluido audio nativo en E2B/E4B), un contexto largo de 128K y licencia Apache 2.0, algo poco comun en modelos de este tamano. Ello lo hace apto para agentes locales, asistentes multimodales en movil y pipelines de codigo en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion local de ventana deslizante + atencion global intercalada; capas globales con Keys/Values unificadas y Proportional RoPE |
| Parametros totales | 2,3B efectivos (5,1B con embeddings) segun documentacion oficial; 4.647.450.147 reportados en metadatos del Hub |
| Parametros activos | No aplica (variante densa) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic 2.0); niveles concretos no detallados en la informacion disponible |
| Idiomas soportados | Mas de 140 idiomas (segun documentacion de la familia Gemma 4) |
| Licencia | Apache 2.0 (con enlace a licencia especifica Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | GGUF (repositorio cuantizado); checkpoints originales en safetensors no incluidos en esta ficha |
| Ventana deslizante | 512 tokens |
| Capas | 35 |
| Tamano de vocabulario | 262K |
| Modalidades de entrada | Texto, imagen, audio |
| Modalidad de salida | Texto |
| Encoder de vision | Aproximadamente 150M parametros |
| Encoder de audio | Aproximadamente 300M parametros |
| Tamano del repo | 80,7 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

Gemma 4 E2B emplea un transformer hibrido en el que las capas de atencion local (ventana deslizante de 512 tokens) se intercalan con capas de atencion global, asegurando que la capa final sea siempre global. Las capas globales usan Keys y Values unificadas y Proportional RoPE, lo que reduce el consumo de memoria en contextos largos sin sacrificar la capacidad de razonamiento sobre el contexto completo. El modelo integra encoders multimodales dedicados (aproximadamente 150M para vision y 300M para audio), con soporte nativo de audio en las variantes E2B y E4B.

El modelo se distribuye en variantes pre-entrenada e instruction-tuned; esta ficha corresponde a la variante it. La model card menciona mejoras en benchmarks de codigo y soporte nativo de function calling, pero no detalla el numero de tokens de entrenamiento ni la composicion del dataset ni el uso de tecnicas concretas como RLHF o DPO. Las actualizaciones de Unsloth registran soporte MTP (multi-token prediction) y correcciones al chat template de Google, aunque la documentacion no especifica con detalle la metodologia de entrenamiento del E2B.

## Capacidades

- Generacion de texto, razonamiento y matematicas con modo de razonamiento configurable (etiquetas think).
- Comprension de imagenes con soporte de aspect ratio y resolucion variables.
- Procesamiento de audio de forma nativa en esta variante.
- Generacion y analisis de codigo, con mejoras reportadas en benchmarks de programacion.
- Soporte nativo de function calling y tool calling.
- Capacidades de agente y razonamiento multi-paso orientadas a workflows autonomos.
- Soporte multilingue en mas de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Procesamiento de video mencionado a nivel de familia; la indicacion concreta para E2B no se detalla en la informacion disponible.

## Casos de uso

- Asistentes multimodales en movil: el modelo combina texto, imagen y audio en un unico checkpoint con 128K de contexto, lo que permite conversaciones largas con entrada de camara y microfono en hardware de gama alta.
- Agentes locales con tool calling: el soporte nativo de function calling y razonamiento multi-paso permite orquestar herramientas locales (calendario, archivos, reservas) sin depender de API externa.
- Analisis de documentos con imagenes: procesamiento de capturas, recibos o diagramas en pipelines de extraccion de datos, aprovechando el encoder de vision y el contexto largo para concatenar paginas.
- Transcripcion y resumen de reuniones: la entrada de audio nativa permite resumir grabaciones o generar notas estructuradas con el rol `system` para fijar formato.
- Generacion de codigo en IDE local: cuantizado en GGUF, puede desplegarse en portatil con llama.cpp u Ollama para autocompletado, explicacion de errores y generacion de tests sin salir del equipo.
- Atencion al cliente en edge: conversaciones multi-turno con contexto de 128K y 140 idiomas para despliegues con requisitos de privacidad que impiden enviar datos a la nube.
- Fine-tuning ligero con Unsloth: la disponibilidad de GGUF cuantizados y el soporte de Unsloth permiten adaptar el modelo a dominios concretos en una unica GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no detallada por nivel de cuantizacion en la informacion proporcionada; el tamaño de repo (80,7 GB) sugiere que el repositorio incluye multiples niveles GGUF, por lo que la huella real depende del fichero seleccionado.
- Parametros efectivos de 2,3B (5,1B con embeddings): una cuantizacion Q4_K_M tipica para modelos de este orden cabe en GPUs consumer con 8-12 GB de VRAM.
- GPUs recomendadas: RTX 4060 Ti / RTX 4070 / RTX 4090 para inferencia local; A100/H100 no son necesarias para este tamano y contexto, salvo para servir en modo batching con 128K.
- Despliegue: llama.cpp, Ollama, Unsloth Studio (mencionado explicitamente en la model card), vLLM y TGI con soporte GGUF o safetensors; el tag `endpoints_compatible` del Hub indica compatibilidad con inference endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Actualizacion MTP: la model card hace referencia a un MTP Guide de Unsloth que puede mejorar throughput en decodificacion, sin cifras publicadas en esta ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma 4 E2B-it | 2,3B efectivos (5,1B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Variante pequena orientada a dispositivo |
| Gemma 4 E4B | 4,5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Mas capacidad, mismo contexto y multimodalidad |
| Gemma 4 31B Dense | 30,7B | 256K | Texto, imagen | Apache 2.0 | Contexto extendido, sin audio |
| Gemma 4 26B A4B | No detallado (MoE) | 256K | Texto, imagen | Apache 2.0 | Variante MoE con 4B activos, segun nombre |

La comparativa se limita a variantes de la misma familia porque la informacion disponible no incluye modelos de terceros con los que contrastar el rendimiento del E2B.

## Limitaciones y advertencias

- Discrepancia de parametros: los metadatos del Hub reportan 4.647.450.147 parametros mientras que la documentacion oficial describe 2,3B efectivos (5,1B con embeddings); validar el conteo antes de dimensionar hardware.
- El repositorio es una cuantizacion de terceros (autor Nukto75489090) del checkpoint `google/gemma-4-E2B-it`; la fidelidad de la cuantizacion y la actualizacion del chat template dependen del publicador, no de Google.
- Certificacion de la licencia: la licencia declarada es Apache 2.0 con enlace a la licencia especifica Gemma 4; verificar los terminos de uso comercial del documento oficial.
- La model card no detalla sesgos, evaluaciones de seguridad ni limitaciones de idioma concretas para E2B; asumir los riesgos habituales de modelos open-weights de este tamano.
- Riesgo de alucinacion presente en tareas de razonamiento y multimodalidad; requiere validacion en pipelines con datos criticos.
- El modo think y el razonamiento multi-paso pueden incrementar la latencia y el consumo de tokens; medir en produccion.
- El soporte de video mencionado a nivel de familia no esta confirmado explicitamente para esta variante en la informacion disponible.
- El tamano de repo de 80,7 GB indica multiples ficheros GGUF; descargar solo el nivel necesario para evitar uso innecesario de disco.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nukto75489090/gemma-4-E2B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Coleccion oficial Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Coleccion de cuantizaciones Gemma 4 de Unsloth: https://huggingface.co/collections/unsloth/gemma-4
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Guia Unsloth para ejecutar Gemma 4: https://docs.unsloth.ai/models/gemma-4
- Benchmarks Unsloth Dynamic 2.0 GGUF: https://unsloth.ai/docs/basics/unsloth-dynamic-v2.0-gguf
- Guia MTP de Unsloth: https://unsloth.ai/docs/models/mtp
- Unsloth Studio: https://unsloth.ai/docs/new/studio
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Discord Unsloth: https://discord.gg/unsloth
- GitHub Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion Gemma: https://ai.google.dev/gemma/docs/core
- Pagina de modelos Gemma de Google DeepMind: https://deepmind.google/models/gemma/
