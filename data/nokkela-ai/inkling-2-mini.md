# nokkela-ai/Inkling-2-Mini

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, publicado el 20 de noviembre de 2026 bajo licencia Apache 2.0. Acepta entradas de texto e imagen y genera texto, y está diseñado para aplicaciones de agentes, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG). La versión reseñada aquí es un fork independiente de Nokkela.AI sobre el checkpoint original de Thinking Machines, distribuido en precisiones mixtas NVFP4 y MXFP8.

La arquitectura es un transformer decoder-only de 24 capas con capas feed-forward de mezcla de expertos dispersa (MoE). Las 12 capas centrales se ejecutan tres veces con pesos compartidos, lo que da 48 aplicaciones de capa por token a partir de 24 capas de pesos. Cada token se enruta a 8 de 128 expertos por capa. El modelo tiene 26.400 millones de parámetros totales y 3.400 millones activos nominales, que ascienden a unos 5.400 millones efectivos por token al ejecutarse con tres pasadas por las capas en bucle.

Su relevancia actual radica en la combinación de ventana de contexto de hasta 1 millón de tokens, multimodalidad nativa y un tamaño que permite inferencia local en hardware de consumo alto (Apple silicon con 32 GB o más, una NVIDIA DGX Spark) y en GPU con 32 GB o más de VRAM. El checkpoint completo ocupa unos 20 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa y capas en bucle (looped transformer) |
| Parámetros totales | 26.400 millones (26.388.646.440 según safetensors) |
| Parámetros activos | 3.400 millones nominales; ~5.400 millones efectivos por token con tres pasadas |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantización | Checkpoint nativo en NVFP4 y MXFP8; versiones GGUF cuantizadas vía Unsloth y llama.cpp; variante 8-bit (modelopt) en el fork |
| Idiomas soportados | Inglés y soporte multilingüe general; lenguajes de programación múltiples |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint único de ~20 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo multimodal con 24 capas de pesos. Las 12 capas intermedias se aplican tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa. Cada capa enruta cada token a 8 de 128 expertos en las capas MoE. La atención es híbrida, combinando capas locales y globales. La multimodalidad es nativa: las imágenes se codifican mediante un vision transformer y las representaciones de imagen y texto se proyectan a un espacio oculto compartido que procesa conjuntamente el decoder. Cada pasada adicional por las capas en bucle añade aproximadamente 1.000 millones de parámetros activos efectivos.

Los datos de entrenamiento incluyen texto, imágenes y vídeo, procedentes de fuentes públicas de internet, repositorios públicos, terceros, generación interna y generación o aumento sintético. El curation aplica limpieza, procesado, deduplicación y filtrado para eliminar datos de baja calidad y para objetivos de seguridad. La model card no detalla el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO. El checkpoint se distribuye en precisiones mixtas NVFP4 y MXFP8, lo que reduce el peso a unos 20 GB.

## Capacidades

- Generación de texto y razonamiento de propósito general, con instrucciones en lenguaje natural.
- Comprensión de imágenes: acepta cualquier imagen basada en píxeles, con rendimiento óptimo si cada dimensión está entre 40 px y 4096 px.
- Generación de código en múltiples lenguajes de programación.
- Soporte declarado para sistemas agénticos y de uso de herramientas (tool use), asistentes de código y chatbots.
- Adecuado para RAG según la model card.
- Ventana de contexto de hasta 1 millón de tokens, útil para documentos largos y conversaciones multi-turno extensas.
- Soporte multilingüe general, con inglés como idioma principal.
- Entrada multimodal conjunta: texto e imagen se procesan en un espacio oculto compartido.

## Casos de uso

- Asistencia de código en producción: el modelo genera y explica código en varios lenguajes y puede integrarse en pipelines de revisión o generación asistida, gracias a su soporte declarado para tool calling y su contexto de hasta 1M tokens para analizar repositorios completos.
- Agentes con uso de herramientas: su diseño para sistemas agénticos permite encadenar llamadas a funciones y razonamiento multi-paso en flujos de automatización, con el contexto largo necesario para mantener el estado de la tarea.
- RAG sobre documentación extensa: con 1M tokens de contexto puede ingerir manuales, contratos o bases de conocimiento completas y responder preguntas con citas del material original.
- Análisis de documentos con imágenes: al aceptar entradas de imagen y texto conjuntamente, sirve para extraer información de capturas, diagramas, formularios escaneados o gráficos junto con texto explicativo.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con historial largo sin truncar, manteniendo coherencia en sesiones extensas.
- Despliegue local en estación de trabajo: con unos 20 GB de checkpoint y soporte para Apple silicon de 32 GB o más, una DGX Spark o GPU con 32 GB de VRAM, permite prototipado y ejecución en local sin depender de la nube.
- Fine-tuning y post-entrenamiento: al publicarse con pesos abiertos y soporte en Miles y SkyRL, es apto para adaptación a dominios específicos por parte de equipos de investigación.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones comparativa con Gemma 4 31B, Muse Glimmer y Qwen3.8-27B, pero el contenido de la tabla está truncado en la información disponible y no se han podido extraer los valores numéricos. No se presentan aquí cifras de MMLU, HumanEval, GSM8K ni de otras pruebas porque no están disponibles en los datos proporcionados.

## Requisitos de hardware

- Checkpoint completo de ~20 GB en NVFP4 y MXFP8; se recomienda un mínimo de 32 GB de VRAM para inferencia.
- GPU compatibles según la model card: 1x NVIDIA DGX Spark; otras GPU y plataformas son posibles con 32 GB o más de VRAM.
- Apple silicon con 32 GB o más de memoria unificada (MacBook, Mac mini, Mac Studio).
- Frameworks de inferencia soportados: Hugging Face Transformers, SGLang, vLLM, TokenSpeed, NVIDIA Dynamo, Unsloth (incluidas versiones GGUF cuantizadas), llama.cpp para GGUF, Llama App, Ollama y Exo Labs en Apple silicon.
- Post-entrenamiento soportado con Miles y SkyRL.
- Acceso API e inferencia alojada mediante la plataforma Tinker y su playground.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26,4B totales / 3,4B activos (~5,4B efectivos) | 1M tokens | Apache 2.0 | Pesos abiertos en Hugging Face, Tinker |
| Gemma 4 31B | 31B (no confirmado en detalle) | no disponible | no disponible | no disponible |
| Muse Glimmer | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-27B | 27B (no confirmado en detalle) | no disponible | no disponible | no disponible |

Los tres modelos de comparación aparecen citados en la tabla de evaluaciones de la model card, pero la información proporcionada no incluye sus especificaciones completas ni los resultados numéricos de la comparación, por lo que no es posible establecer diferencias de rendimiento cuantitativas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni resultados de evaluaciones de seguridad o sesgo.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado métricas de fidelidad en la información disponible.
- El idioma principal es el inglés; el soporte multilingüe se describe como general, sin lista de idiomas ni evaluaciones por idioma.
- Aunque la licencia es Apache 2.0, el proveedor publica una Política de Uso Aceptable del modelo que puede imponer restricciones adicionales al uso.
- El fork de Nokkela.AI es una copia independiente del checkpoint original; conviene verificar la integridad y procedencia de los pesos antes de usarlo en producción.
- La cuantización 8-bit del fork y las versiones GGUF pueden introducir degradación de calidad respecto al checkpoint original en NVFP4/MXFP8; no se han publicado comparativas de degradación.
- No se dispone de datos sobre latencia, throughput ni comportamiento en cargas de producción de alta concurrencia.
- El contexto de 1M tokens puede implicar costes de memoria y latencia elevados según el framework y el hardware; no se han publicado mediciones.

## Enlaces

- Modelo en Hugging Face (fork): https://huggingface.co/nokkela-ai/Inkling-2-Mini
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Receta de TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- Documentación de Unsloth: https://unsloth.ai/docs/inkling-2-mini
- Llama App: https://llama.app/
- Documentación de Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- Documentación de SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Política de Uso Aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
