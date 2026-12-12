# thinkingmachines/Inkling-2-Mini

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc., publicado el 20 de noviembre de 2026 bajo licencia Apache 2.0. Acepta entradas de texto e imagen y genera texto, y está orientado a aplicaciones agénticas, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG). Su relevancia radica en combinar una arquitectura MoE con pesos compartidos en bucle ("looped transformer") y una ventana de contexto de hasta 1M tokens en un checkpoint de apenas 20 GB, lo que lo hace desplegable en hardware local.

La arquitectura es un transformer decoder-only de 24 capas con capas feed-forward de mezcla de expertos dispersa (8 de 128 expertos por token). Las 12 capas centrales se ejecutan tres veces con pesos compartidos, lo que produce 48 aplicaciones de capa por token. El modelo tiene 26,4B parámetros totales y 3,4B activos, aunque el bucle eleva los parámetros activos efectivos a aproximadamente 5,4B por token. La atención es híbrida, combinando capas locales y globales.

El modelo se distribuye en precisiones mixtas NVFP4 y MXFP8, y es nativamente multimodal: las imágenes se codifican mediante un vision transformer y se proyectan junto con el texto a un espacio oculto compartido que procesa el decoder. Con más de 451.000 descargas y 4.290 "likes" en Hugging Face, se ha consolidado como una opción práctica para inferencia local y ajuste fino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa y bucle de capas (looped transformer), atención híbrida local/global |
| Parámetros totales | 26,4B |
| Parámetros activos | 3,4B (5,4B efectivos por token con las tres pasadas del bucle) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantización | NVFP4 y MXFP8 (checkpoint distribuido); versiones GGUF cuantizadas disponibles |
| Idiomas soportados | Inglés y soporte multilingüe general; múltiples lenguajes de programación |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoint de ~20 GB en precisiones mixtas); GGUF para llama.cpp y Ollama |

## Arquitectura y entrenamiento

Inkling 2 Mini es un transformer autoregresivo multimodal con 24 capas de pesos. Las 12 capas centrales se reutilizan tres veces, de modo que cada token atraviesa 48 aplicaciones de capa. Cada capa enruta cada token a 8 de 128 expertos en las capas feed-forward de MoE. La atención combina capas locales y globales, lo que permite manejar contextos de hasta 1M tokens con un coste de atención controlado. El modelo es nativamente multimodal: un vision transformer codifica las imágenes y las proyecta, junto con el texto, a un espacio oculto compartido que procesa el decoder de forma conjunta.

Los datos de entrenamiento incluyen texto, imágenes y vídeo, procedentes de fuentes públicas de internet y repositorios públicos, datos adquiridos a terceros, generados internamente o sintéticos y aumentados. El proceso de curación incluye limpieza, deduplicación y filtrado para eliminar datos de baja calidad y para objetivos de seguridad. La model card no detalla el número exacto de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Generación de texto y razonamiento de propósito general, con instrucciones multi-turno.
- Comprensión de imágenes: acepta cualquier imagen basada en píxeles, con rendimiento óptimo cuando cada dimensión está entre 40 px y 4096 px.
- Generación de código en múltiples lenguajes de programación.
- Soporte de tool calling y function calling, orientado a sistemas agénticos.
- Razonamiento multi-paso y uso en pipelines de agentes.
- Capacidades multilingües generales, con inglés como idioma principal.
- Integración con sistemas RAG gracias a su ventana de contexto de 1M tokens.
- Ajuste fino posterior soportado mediante Miles y SkyRL, y acceso a la plataforma Tinker.

## Casos de uso

- Asistentes de código en producción: el modelo genera y revisa código en varios lenguajes y soporta tool calling, por lo que puede integrarse en pipelines de CI/CD para tareas de revisión automática, generación de tests y corrección de errores.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto largo gracias a su ventana de hasta 1M tokens, lo que permite mantener el historial completo de una sesión sin truncar.
- Sistemas RAG sobre documentación extensa: la ventana de 1M tokens permite inyectar grandes volúmenes de contexto recuperado, reduciendo la necesidad de técnicas de compresión agresivas.
- Análisis de documentos e imágenes: al ser nativamente multimodal, puede procesar capturas, diagramas, facturas o páginas escaneadas junto con texto para extraer información estructurada.
- Agentes autónomos multi-paso: el soporte de function calling y razonamiento multi-paso lo hace adecuado para orquestar herramientas y APIs en flujos de trabajo complejos.
- Inferencia local en portátiles y estaciones de trabajo: su checkpoint de ~20 GB y los formatos GGUF permiten ejecutarlo en Apple Silicon con 32 GB o más y en GPUs de consumo con 32 GB de VRAM, útil para prototipado y privacidad de datos.
- Ajuste fino específico de dominio: mediante la plataforma Tinker o frameworks como Miles y SkyRL, se puede adaptar a tareas concretas de la organización.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones que compara Inkling 2 Mini con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL, pero los valores numéricos de esa tabla no están disponibles en la información proporcionada. No se han publicado resultados de benchmarks detallados en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint se distribuye en ~20 GB en NVFP4/MXFP8; se recomiendan 32 GB o más de VRAM para inferencia.
- GPU recomendadas: NVIDIA DGX Spark (soporte oficial); GPUs con 32 GB o más de VRAM.
- Apple Silicon: MacBooks, Mac minis y Mac Studios con 32 GB o más de memoria unificada.
- Cabe en GPU de consumo: sí, en modelos con 32 GB de VRAM (por ejemplo, gamas profesionales o GPUs de consumo de 32 GB); las versiones GGUF cuantizadas reducen aún más el requisito.
- Opciones de despliegue: Hugging Face Transformers, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth (incluidas versiones GGUF), llama.cpp, Llama App, Ollama y Exo Labs en Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26,4B totales / 3,4B activos (5,4B efectivos) | 1M tokens | Apache 2.0 | Pesos abiertos en Hugging Face |
| Gemma 4 31B | 31B | no disponible | no disponible | no disponible |
| Muse Glimmer | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | no disponible | no disponible |
| Nemotron 3.5 Super VL | no disponible | no disponible | no disponible | no disponible |

Los datos de rendimiento comparativo de la tabla de evaluaciones de la model card no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la información disponible; al entrenarse con datos de internet, es probable que herede sesgos presentes en esas fuentes.
- Riesgo de alucinación: como todo modelo generativo, puede producir información incorrecta o inventada, especialmente en tareas de razonamiento complejo o con contexto muy largo.
- Limitaciones de idioma: el modelo está optimizado para inglés; el soporte multilingüe es general y no se especifican niveles de calidad por idioma.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero el autor publica una Política de uso aceptable del modelo que debe consultarse y respetarse.
- Contexto largo: aunque soporta hasta 1M tokens, el rendimiento en ventanas muy extensas puede degradarse; no se han publicado métricas específicas de recuperación en contextos largos.
- Precisión numérica: el checkpoint se distribuye en NVFP4/MXFP8; para algunos casos puede ser necesario recurrir a versiones cuantizadas adicionales o a mayor precisión, con el consiguiente impacto en memoria.
- Producción: no se han publicado datos de latencia ni throughput, por lo que conviene realizar pruebas de carga antes de desplegar en entornos de alta concurrencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Receta de TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- Receta de NVIDIA NIM: https://catalog.ngc.nvidia.com/orgs/nim/nvidia/resources/inkling-2-mini-recipe
- Documentación de NVIDIA Dynamo: https://docs.nvidia.com/dynamo/recipes/inkling-2-mini
- Documentación de Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- llama.cpp: https://github.com/ggml-org/llama.cpp
- GGUF en Hugging Face: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Llama App: https://llama.app/
- Ollama: https://ollama.com/library/inkling-2-mini
- Documentación de Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- Documentación de SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
