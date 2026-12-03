# nokkela-ai/Inkling-2-Mini-GGUF

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc., publicado el 20 de noviembre de 2026 bajo licencia Apache 2.0. Acepta entradas de texto e imagen y genera texto, y está pensado para aplicaciones agénticas, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG). Su relevancia actual radica en que combina capacidades multimodales con un tamaño contenido (26.070 millones de parámetros totales) en una arquitectura MoE, lo que permite ejecutarlo en hardware de consumo de gama alta.

La arquitectura es un transformer autoregresivo con bucles (looped transformer) de 24 capas decoder-only con capas feed-forward de mezcla de expertos dispersa (MoE). El checkpoint original se distribuye en unas 20 GB con precisiones mixtas NVFP4 y MXFP8, lo que facilita la inferencia local. Esta ficha describe la variante cuantizada en GGUF publicada por nokkela-ai, un fork independiente del repositorio de Unsloth, que ofrece múltiples niveles de cuantización desde UD-IQ1_S (7,76 GB) hasta UD-Q8_K_XL (22,87 GB).

El modelo está orientado a uso conversacional, seguimiento de instrucciones y tareas naturales de lenguaje y visión, con soporte multilingüe general (inglés como idioma principal) y múltiples lenguajes de programación. Su licencia permisiva y su tamaño lo sitúan como una opción atractiva para desarrolladores que necesitan un modelo multimodal capaz de ejecutarse en estaciones de trabajo o portátiles con memoria unificada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only autoregresivo con bucles, 24 capas, capas feed-forward MoE dispersas |
| Parámetros totales | 26.070.390.272 (26,07 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Unsloth Dynamic: UD-IQ1_S, UD-IQ1_M, UD-IQ2_XXS, UD-Q2_K_XL, UD-IQ3_XXS, UD-Q3_K_XL, UD-IQ4_XS, UD-Q4_K_M, UD-Q4_K_XL, UD-Q8_K_XL; checkpoint original en NVFP4 y MXFP8 |
| Idiomas soportados | inglés y soporte multilingüe general |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (esta variante); safetensors/NVFP4/MXFP8 en el modelo base |

## Arquitectura y entrenamiento

Inkling 2 Mini es un transformer autoregresivo con bucles (looped transformer) de 24 capas decoder-only. Las capas feed-forward emplean mezcla de expertos dispersa (MoE), lo que reduce el coste computacional por token al activar solo una fracción de los parámetros. La naturaleza "looped" implica que el modelo reutiliza bloques de capas en varias iteraciones, una técnica que aumenta la profundidad efectiva sin incrementar el número de parámetros. El checkpoint original se distribuye en precisiones mixtas NVFP4 y MXFP8, con un tamaño aproximado de 20 GB.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que el modelo está diseñado para uso conversacional, seguimiento de instrucciones y tareas multimodales, y que se publica con pesos abiertos para investigación, ajuste fino e integración en productos de terceros. La variante GGUF de nokkela-ai utiliza cuantización dinámica de Unsloth (Unsloth Dynamic 3.1) con matriz de importancia (imatrix), optimizada para preservar la calidad en niveles bajos de bits.

## Capacidades

- Generación de texto y razonamiento general en tareas de lenguaje natural.
- Procesamiento de imágenes: entrada image-text-to-text, útil para descripción, análisis visual y preguntas sobre imágenes.
- Generación y asistencia de código en múltiples lenguajes de programación.
- Uso conversacional multi-turno y seguimiento de instrucciones.
- Soporte para sistemas agénticos y de uso de herramientas (tool-use), según la model card.
- Integración en pipelines de RAG (generación aumentada por recuperación).
- Soporte multilingüe general, con inglés como idioma principal.
- Capacidad de ajuste fino mediante la plataforma Tinker y el ecosistema Unsloth.

## Casos de uso

- Asistentes de código en producción: el modelo puede generar y revisar código en varios lenguajes, integrarse en pipelines de CI/CD y asistir en tareas de refactorización, gracias a su soporte de tool calling y su orientación a asistentes de código.
- Atención al cliente automatizada: puede gestionar conversaciones multi-turno con contexto conversacional y derivar a herramientas externas mediante function calling, adecuado para chatbots de soporte.
- Análisis de imágenes en aplicaciones empresariales: al aceptar entradas de imagen y texto, sirve para extraer información de capturas, documentos escaneados o interfaces gráficas y responder preguntas sobre ellas.
- Sistemas RAG: su capacidad de seguir instrucciones y procesar contexto lo hace apto para responder preguntas sobre documentación recuperada, combinado con un motor de búsqueda vectorial.
- Automatización de tareas agénticas: con soporte de tool-use y razonamiento multi-paso, puede orquestar llamadas a APIs y ejecutar flujos de trabajo en entornos controlados.
- Despliegue local en estaciones de trabajo: las cuantizaciones GGUF desde 7,76 GB permiten ejecutar el modelo en portátiles Apple Silicon con 32 GB o GPUs con 32 GB de VRAM, útil para prototipado y desarrollo sin depender de la nube.
- Asistencia multimodal en entornos de diseño: la model card muestra un ejemplo de ejecución en Blender con MCP, lo que sugiere uso en herramientas creativas mediante protocolos de contexto de modelo.

## Benchmarks y rendimiento

La información disponible incluye datos de calidad de cuantización (KLD y coincidencia de top-1) frente a la cuantización de referencia UD-Q8_K_XL, pero no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.).

| Cuantización | Tamaño (GB) | KLD medio vs UD-Q8_K_XL | Mismo token top-1 |
|---|---|---|---|
| UD-IQ1_S | 7,76 | 0,0911 | 89,4% |
| UD-IQ1_M | 8,02 | 0,0867 | 90,2% |
| UD-IQ2_XXS | 8,49 | 0,0726 | 90,6% |
| UD-Q2_K_XL | 9,14 | 0,0595 | 91,6% |
| UD-IQ3_XXS | 11,66 | 0,0269 | 94,7% |
| UD-Q3_K_XL | 13,63 | 0,0174 | 96,3% |
| UD-IQ4_XS | 15,73 | 0,0109 | 97,7% |
| UD-Q4_K_M | 16,61 | 0,0108 | 97,9% |
| UD-Q4_K_XL | 17,63 | 0,0107 | 98,0% |
| UD-Q8_K_XL | 22,87 | referencia | — |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde unos 8 GB para cuantizaciones de 1-2 bits (UD-IQ1_S, 7,76 GB) hasta unos 23 GB para UD-Q8_K_XL (22,87 GB).
- El checkpoint original requiere aproximadamente 20 GB en precisiones mixtas NVFP4/MXFP8.
- GPU recomendadas: NVIDIA DGX Spark (soporte oficial), GPUs con 32 GB o más de VRAM; Apple Silicon con 32 GB o más de memoria unificada (MacBook, Mac mini, Mac Studio).
- Cabe en GPU de consumo: sí, en modelos con 24-32 GB de VRAM (por ejemplo, RTX 4090 con 24 GB para cuantizaciones de hasta Q4, y tarjetas de 32 GB para Q8). En Apple Silicon, desde 32 GB de memoria unificada.
- Opciones de despliegue: llama.cpp, Unsloth Desktop GUI, Ollama (formato GGUF), y endpoints compatibles según los tags del repositorio. El modelo base también está disponible vía Tinker (API) y su playground.
- Latencia y throughput: no disponibles en la información proporcionada. La model card menciona que la GUI de Unsloth permite ejecutar Inkling 2 Mini hasta 1,9 veces más rápido, sin cifras absolutas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la información proporcionada. Se indica "no disponible" para una comparativa cuantitativa fiable.

| Modelo | Parámetros totales | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Inkling 2 Mini (esta ficha) | 26,07 mil millones | no disponible | Apache 2.0 | GGUF, NVFP4/MXFP8 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos conocidos; se recomienda evaluar el modelo en el dominio de aplicación antes de producción.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado métricas de fidelidad en la información disponible.
- Longitud de contexto no documentada; puede limitar casos de uso con documentos muy largos.
- El soporte multilingüe es general, con inglés como idioma principal; el rendimiento en otros idiomas no está cuantificado.
- La licencia Apache 2.0 permite uso comercial, pero el proveedor aplica una Política de Uso Aceptable del Modelo que debe revisarse.
- Esta variante GGUF es un fork independiente de nokkela-ai sobre el trabajo de Unsloth; la calidad de las cuantizaciones de baja precisión (1-2 bits) degrada la fidelidad (KLD de hasta 0,09 y coincidencia top-1 del 89,4%).
- El repositorio tiene 268 GB de tamaño total y 0 likes en el momento de la consulta; verificar la integridad de los archivos antes de desplegar.
- No se dispone de información sobre parámetros activos del MoE, lo que impide estimar con precisión el coste computacional por token.

## Enlaces

- Repositorio Hugging Face de esta variante: https://huggingface.co/nokkela-ai/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Guía de ejecución de Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- Benchmarks de cuantización Unsloth Dynamic 3.1: https://unsloth.ai/docs/basics/unsloth-dynamic-v3.0-gguf
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Discord de Unsloth: https://discord.gg/unsloth
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Banner del fork de Nokkela.AI: https://raw.githubusercontent.com/NokkelaAI/nokkela-huggingface-fork-banner/main/nokkela-fork-banner.svg
