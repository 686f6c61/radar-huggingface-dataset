# omegalyss/Inkling-2-Mini

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc. que acepta entradas de texto e imagen y genera salidas de texto. Se trata de un transformer autoregresivo con arquitectura de bucle ("looped transformer") y capas de mezcla de expertos (MoE) dispersa: 24 capas de las cuales las 12 centrales se ejecutan tres veces con pesos compartidos, lo que da 48 aplicaciones de capa por token. Con 26,4B de parámetros totales y 5,4B activos efectivos por token, está diseñado para aplicaciones agénticas, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG).

El modelo se publica con pesos abiertos bajo licencia Apache 2.0 y se distribuye como un único checkpoint de aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8, lo que permite ejecutarlo en hardware local como una NVIDIA DGX Spark o equipos Apple Silicon con 32 GB o más de memoria. Su ventana de contexto alcanza hasta 1M de tokens, una cifra destacable para su tamaño. La relevancia actual radica en que combina multimodalidad nativa, contexto muy largo y un tamaño reducido que cabe en estaciones de trabajo, con soporte amplio de frameworks de inferencia (vLLM, SGLang, llama.cpp, Ollama, TensorRT/NIM, entre otros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa y bucle en capas centrales (looped transformer) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B nominales; 5,4B activos efectivos por token (3 pasadas por las capas en bucle) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 (checkpoint mixto); versiones GGUF cuantizadas disponibles vía Unsloth y llama.cpp |
| Idiomas soportados | Ingles y soporte multilingue general; varios lenguajes de programacion |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); GGUF para llama.cpp/Ollama |

## Arquitectura y entrenamiento

Inkling 2 Mini es un transformer autoregresivo multimodal con 24 capas decoder-only y capas de feed-forward de tipo Mixture-of-Experts dispersa. En cada capa, cada token se enruta a 8 de 128 expertos. Las 12 capas centrales se ejecutan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa a partir de 24 capas de pesos; según la model card, cada pasada adicional por las capas en bucle añade aproximadamente 1,0B de parámetros activos efectivos, lo que explica los 5,4B activos efectivos por token. La atención es un híbrido de capas locales y globales. El modelo es nativamente multimodal: las imágenes se codifican mediante un vision transformer y tanto imágenes como texto se proyectan a un espacio oculto compartido que procesa el decoder de forma conjunta.

Los datos de entrenamiento incluyen texto, imágenes y vídeo procedentes de fuentes públicas, de terceros, generadas internamente o sintéticas. El proceso de curación incluye limpieza, deduplicación y filtrado para eliminar datos de baja calidad y avanzar en objetivos de seguridad. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de entradas de texto e imagen.
- Procesamiento de imágenes: entrada de cualquier imagen basada en píxeles, con rendimiento óptimo cuando cada dimensión está entre 40 px y 4096 px.
- Generación de código en múltiples lenguajes de programación.
- Soporte para sistemas agénticos y de uso de herramientas (tool use), según la model card.
- Conversación multi-turno e instrucciones de propósito general.
- Soporte multilingüe general, con inglés como idioma principal.
- Contexto de hasta 1M de tokens, adecuado para documentos extensos y RAG.
- Integración con sistemas de generación aumentada por recuperación (RAG).

## Casos de uso

- Asistentes de código en producción: el modelo puede integrarse en pipelines de CI/CD y editores para autocompletar, revisar y generar código en varios lenguajes, aprovechando su soporte de tool calling y su ventana de 1M tokens para incluir contexto de repositorio completo.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto largo gracias a la ventana de 1M tokens, manteniendo el historial completo de la interacción sin truncar.
- Sistemas agénticos con uso de herramientas: su diseño orientado a agentes permite orquestar llamadas a funciones externas, APIs y flujos de varios pasos en aplicaciones de automatización.
- Análisis de documentos con imágenes: al aceptar entradas de imagen y texto, puede procesar facturas, formularios, capturas de pantalla o diagramas junto con texto para extracción de información y resumen.
- RAG sobre corpus extensos: la ventana de 1M tokens permite incluir grandes volúmenes de documentos recuperados en una sola pasada, reduciendo la necesidad de fragmentación agresiva.
- Despliegue en estaciones de trabajo locales: al caber en una DGX Spark o en Apple Silicon con 32 GB, es adecuado para prototipado y aplicaciones privadas que no pueden enviar datos a la nube.
- Chatbots multimodales de propósito general: conversación e instrucciones con entrada de imagen para aplicaciones de asistencia visual.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones comparativa con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL, pero los valores numéricos de esa tabla no están disponibles en la información proporcionada.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- Checkpoint de aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8.
- Ejecutable en 1x NVIDIA DGX Spark.
- Ejecutable en Apple Silicon con 32 GB o más de memoria (MacBook, Mac mini, Mac Studio).
- Se recomienda GPU con 32 GB o más de VRAM para otras plataformas.
- Opciones de despliegue: Hugging Face Transformers, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth (incluidas versiones GGUF cuantizadas), llama.cpp, Llama App, Ollama y Exo Labs en Apple Silicon.
- Post-entrenamiento soportado con Miles y SkyRL.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26,4B totales / 5,4B activos efectivos | 1M tokens | Apache 2.0 | Pesos abiertos en Hugging Face |
| Gemma 4 31B | 31B (según nombre) | No disponible | No disponible | No disponible |
| Muse Glimmer | No disponible | No disponible | No disponible | No disponible |
| Qwen3.8-27B | 27B (según nombre) | No disponible | No disponible | No disponible |
| Nemotron 3.5 Super VL | No disponible | No disponible | No disponible | No disponible |

Los modelos de la comparativa aparecen únicamente como referencias en la tabla de evaluaciones de la model card; no se dispone de sus especificaciones detalladas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el entrenamiento con datos de internet y sintéticos puede introducir sesgos no documentados.
- Riesgo de alucinación: no se han publicado tasas de alucinación; como todo modelo generativo, puede producir contenido incorrecto, especialmente en contextos largos.
- Limitaciones de idioma: el inglés es el idioma principal; el soporte multilingüe es general pero sin garantías específicas por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero existe una Política de Uso Aceptable del modelo publicada por Thinking Machines Lab que debe revisarse.
- El modelo está diseñado para uso por desarrolladores; la model card no detalla salvaguardas específicas de contenido.
- La información sobre datos de entrenamiento (número de tokens, composición exacta, RLHF/DPO) no está disponible.
- El checkpoint se distribuye en NVFP4/MXFP8; la inferencia en hardware sin soporte para estas precisiones requerirá conversiones o versiones GGUF.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/omegalyss/Inkling-2-Mini
- Hugging Face (modelo base): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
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
