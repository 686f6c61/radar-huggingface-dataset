# OrbitLabsCo/Inkling-2-Mini

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc., publicado el 20 de noviembre de 2026 bajo licencia Apache 2.0. Acepta entradas de texto e imagen y genera texto, y está orientado a desarrolladores que construyen aplicaciones con agentes, uso de herramientas, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG).

Su arquitectura es un transformer decoder-only con capas de mezcla de expertos (MoE) dispersa y un mecanismo de bucle (*looped transformer*): 24 capas de pesos, de las cuales las 12 centrales se ejecutan tres veces con pesos compartidos, lo que da 48 aplicaciones de capa por token. El modelo tiene 26,4B de parámetros totales y 3,4B activos nominales, aunque con las tres pasadas del bucle el coste efectivo por token asciende a unos 5,4B de parámetros activos.

Destaca por combinar un tamaño reducido (checkpoint de unos 20 GB en precisiones mixtas NVFP4 y MXFP8) con una ventana de contexto de hasta 1M de tokens y capacidad multimodal nativa, lo que permite ejecutarlo en hardware local como un NVIDIA DGX Spark o un Apple Silicon con 32 GB o más de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa y bucle de capas (looped transformer); visión mediante vision transformer |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B nominales; ~5,4B efectivos por token con las tres pasadas del bucle |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 (checkpoint oficial); versiones GGUF cuantizadas disponibles vía Unsloth y llama.cpp |
| Idiomas soportados | Inglés y soporte multilingüe general; múltiples lenguajes de programación |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint único de ~20 GB en precisiones mixtas NVFP4/MXFP8; GGUF para llama.cpp y Ollama |

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo multimodal de 24 capas con capas de alimentación hacia delante de tipo MoE dispersa. En cada capa, cada token se enruta a 8 de 128 expertos. Las 12 capas centrales se ejecutan tres veces con pesos compartidos, de modo que el modelo realiza 48 aplicaciones de capa por token partiendo de 24 capas de pesos; según la model card, cada pasada adicional por las capas en bucle añade aproximadamente 1,0B de parámetros activos efectivos. La atención es híbrida, combinando capas locales y globales. La multimodalidad es nativa: las imágenes se codifican mediante un vision transformer y las entradas de imagen y texto se proyectan a un espacio oculto compartido que procesa conjuntamente el decoder.

Los datos de entrenamiento incluyen texto, imágenes y vídeo, procedentes de fuentes públicas de internet y repositorios accesibles públicamente, de terceros, generados internamente o sintéticos/aumentados. El proceso de curación incluye limpieza, deduplicación y filtrado para eliminar datos de baja calidad y avanzar objetivos de seguridad. La model card no detalla el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto e instrucciones de propósito general en inglés y otros idiomas.
- Comprensión de imágenes: entrada de cualquier imagen basada en píxeles, con dimensiones óptimas entre 40 px y 4096 px por lado.
- Razonamiento multimodal conjunto sobre texto e imagen en un espacio oculto compartido.
- Programación en múltiples lenguajes de código.
- Uso orientado a sistemas agénticos y de uso de herramientas (*tool use*), según la descripción del autor.
- Integración en sistemas RAG y asistentes de código.
- Conversación multi-turno con ventana de contexto de hasta 1M tokens.
- Generación de salida exclusivamente textual (el modelo no genera imágenes, audio ni vídeo).

## Casos de uso

- Asistentes de código en producción: el modelo puede integrarse en pipelines de desarrollo para autocompletado, revisión de código y explicación de fragmentos, aprovechando su soporte multilingüe de programación y su capacidad de instrucción.
- Sistemas agénticos con uso de herramientas: su orientación explícita a *tool use* y razonamiento multi-paso permite construir agentes que encadenen llamadas a APIs y funciones externas.
- Chatbots de atención al cliente: la ventana de 1M tokens permite mantener conversaciones largas con historial extenso y documentos de referencia sin truncar el contexto.
- RAG multimodal: puede recuperar y razonar sobre documentos que combinan texto e imágenes (informes, manuales, capturas) gracias a su codificación nativa de imagen y texto en un espacio compartido.
- Análisis de documentos e imágenes: extracción de información de capturas, diagramas o documentos escaneados con dimensiones de hasta 4096 px por lado.
- Despliegue local en estaciones de trabajo: con un checkpoint de ~20 GB en NVFP4/MXFP8, es viable ejecutarlo en un DGX Spark o en Apple Silicon con 32 GB o más, útil para prototipado y entornos con requisitos de privacidad.
- Fine-tuning por desarrolladores: al publicarse con pesos abiertos y licencia Apache 2.0, permite ajuste fino e integración en productos de terceros.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones comparativa con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL, pero los valores numéricos de dicha tabla no están disponibles en la información proporcionada.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- Checkpoint oficial de ~20 GB en precisiones mixtas NVFP4 y MXFP8.
- Ejecutable en 1x NVIDIA DGX Spark.
- Ejecutable en dispositivos Apple Silicon con 32 GB o más de memoria (MacBook, Mac mini, Mac Studio).
- Otras GPU y plataformas son posibles, con 32 GB o más de VRAM recomendados.
- Frameworks de inferencia soportados: Hugging Face, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth (incluidas versiones GGUF cuantizadas), llama.cpp (GGUF), Llama App, Ollama y Exo Labs en Apple Silicon.
- Post-entrenamiento soportado con Miles y SkyRL.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26,4B totales / 3,4B activos (~5,4B efectivos) | 1M tokens | Apache 2.0 | Pesos abiertos en Hugging Face; API vía Tinker |
| Gemma 4 31B | 31B (no disponible el detalle de activos) | No disponible | No disponible | No disponible |
| Muse Glimmer | No disponible | No disponible | No disponible | No disponible |
| Qwen3.8-27B | 27B | No disponible | No disponible | No disponible |
| Nemotron 3.5 Super VL | No disponible | No disponible | No disponible | No disponible |

Los modelos comparables aparecen mencionados en la tabla de evaluaciones de la model card, pero no se dispone de sus especificaciones detalladas ni de los resultados numéricos de la comparación en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos específicos en la información disponible; el entrenamiento con datos de internet y sintéticos implica los riesgos habituales de sesgo.
- Riesgo de alucinación: no se documenta una evaluación específica de tasas de alucinación.
- Idiomas: el soporte multilingüe se describe como "general", sin lista de idiomas verificada; el inglés es el idioma principal declarado.
- Licencia Apache 2.0: permite uso comercial, pero el autor remite a una Política de Uso Aceptable del modelo que conviene revisar antes de desplegarlo en producción.
- El checkpoint oficial usa precisiones NVFP4 y MXFP8; para hardware sin soporte nativo de estas precisiones será necesario recurrir a versiones GGUF cuantizadas, con la posible pérdida de calidad asociada.
- El mecanismo de bucle de capas implica un coste computacional efectivo mayor que el sugerido por los 3,4B de parámetros activos nominales (~5,4B efectivos por token).
- La información pública disponible es limitada: no hay datos de benchmarks numéricos, latencia, throughput ni composición detallada del dataset.

## Enlaces

- Hugging Face (ID en esta ficha): https://huggingface.co/OrbitLabsCo/Inkling-2-Mini
- Hugging Face (modelo del autor): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Receta de TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- NVIDIA NIM: https://catalog.ngc.nvidia.com/orgs/nim/nvidia/resources/inkling-2-mini-recipe
- NVIDIA Dynamo: https://docs.nvidia.com/dynamo/recipes/inkling-2-mini
- Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- llama.cpp: https://github.com/ggml-org/llama.cpp
- GGUF: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Llama App: https://llama.app/
- Ollama: https://ollama.com/library/inkling-2-mini
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
