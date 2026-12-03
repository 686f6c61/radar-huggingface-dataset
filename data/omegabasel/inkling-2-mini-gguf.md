# omegabasel/Inkling-2-Mini-GGUF

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc., publicado el 20 de noviembre de 2026 bajo licencia Apache 2.0. Acepta entradas de texto e imagen y genera texto, y está pensado para aplicaciones agénticas, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG). Esta ficha documenta la versión GGUF publicada por el usuario omegabasel en Hugging Face, que cuantiza el checkpoint original para su ejecución en llama.cpp y otras herramientas compatibles.

Arquitectura destacable: transformer decodificador de 24 capas con capas de mezcla de expertos (MoE) dispersa. Las 12 capas centrales se ejecutan tres veces con pesos compartidos, lo que da 48 aplicaciones de capa por token a partir de 24 capas de pesos. Cada token se enruta a 8 de 128 expertos por capa. La atención combina capas locales y globales, y la multimodalidad es nativa: las imágenes se codifican mediante un vision transformer y se proyectan junto al texto a un espacio oculto compartido.

El modelo declara 26,2 mil millones de parámetros totales y 3,4 mil millones activos, aunque cada pasada extra por las capas en bucle añade aproximadamente 1,0 mil millones de parámetros activos efectivos, resultando en 5,4 mil millones de parámetros activos efectivos por token con las tres pasadas. El checkpoint original se distribuye en unas 20 GB en precisiones mixtas NVFP4 y MXFP8, y esta versión GGUF ofrece cuantizaciones desde 7,76 GB (UD-IQ1_S) hasta 22,87 GB (UD-Q8_K_XL).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador con MoE dispersa, capas en bucle y atención híbrida local/global; multimodal nativo con vision transformer |
| Parametros totales | 26.070.390.272 (26,2B) |
| Parametros activos | 3,4B declarados; 5,4B activos efectivos por token con las tres pasadas de capas en bucle |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Unsloth Dynamic: UD-IQ1_S, UD-IQ1_M, UD-IQ2_XXS, UD-Q2_K_XL, UD-IQ3_XXS, UD-Q3_K_XL, UD-IQ4_XS, UD-Q4_K_M, UD-Q4_K_XL, UD-Q8_K_XL; checkpoint original en NVFP4 y MXFP8 |
| Idiomas soportados | Inglés y soporte multilingüe general (sin listado detallado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (esta versión); checkpoint original en safetensors con precisiones mixtas NVFP4/MXFP8 |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo multimodal con 24 capas de decodificador y capas de alimentación hacia delante de tipo MoE dispersa. La innovación estructural principal es el bucle de capas: las 12 capas centrales se ejecutan tres veces compartiendo pesos, de modo que un token atraviesa 48 aplicaciones de capa aunque solo existan 24 conjuntos de pesos. Cada capa enruta cada token a 8 de 128 expertos. La atención es híbrida, combinando capas locales y globales. La multimodalidad es nativa: un vision transformer codifica las imágenes y las proyecta junto con el texto a un espacio oculto compartido que procesa el decodificador de forma conjunta.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card no los detalla. El modelo se distribuye con soporte para NVFP4 y MXFP8, y la versión GGUF de Unsloth emplea cuantización dinámica (Unsloth Dynamic 3.1) con matrices de importancia (imatrix) para preservar la calidad en las cuantizaciones más agresivas.

## Capacidades

- Generación de texto conversacional e instrucciones de propósito general.
- Comprensión de imágenes: entrada image-text-to-text con codificación mediante vision transformer.
- Razonamiento y tareas de lenguaje natural en inglés y soporte multilingüe general.
- Generación de código en múltiples lenguajes de programación, según declara la model card.
- Soporte para sistemas agénticos y de uso de herramientas (tool-use), orientado a asistentes de código y chatbots.
- Adecuado para sistemas RAG (generación aumentada por recuperación).
- Ajuste fino e integración en productos de terceros gracias a los pesos abiertos y la licencia Apache 2.0.
- Entrenamiento adicional posible mediante la plataforma Tinker de Thinking Machines.

## Casos de uso

- Asistentes de código en producción: el modelo declara soporte para múltiples lenguajes de programación y uso de herramientas, por lo que puede integrarse en pipelines de CI/CD y entornos de desarrollo para autocompletado, revisión y generación de parches.
- Sistemas agénticos con uso de herramientas: su orientación a tool-use y razonamiento multi-paso permite construir agentes que consulten APIs, ejecuten comandos y encadenen acciones con retroalimentación.
- Atención al cliente multimodal: puede gestionar conversaciones multi-turno que incluyan capturas de pantalla o imágenes de producto, gracias a su entrada image-text-to-text y su naturaleza conversacional.
- RAG sobre documentación técnica: combinación de recuperación de fragmentos con generación de respuestas fundamentadas, adecuado por su tamaño moderado y su licencia permisiva para despliegue en producción.
- Análisis de imágenes con descripción textual: extracción de información de capturas, diagramas o documentos escaneados y generación de resúmenes o respuestas en lenguaje natural.
- Prototipado e investigación con ajuste fino: los pesos abiertos y la licencia Apache 2.0 permiten fine-tuning sobre dominios específicos, con la opción de usar la plataforma Tinker o herramientas como Unsloth.
- Despliegue local en estaciones de trabajo: las cuantizaciones GGUF desde 7,76 GB permiten ejecutar el modelo en equipos con 32 GB de memoria (Apple Silicon) o GPUs de consumo con VRAM suficiente.

## Benchmarks y rendimiento

La información disponible incluye únicamente métricas de calidad de cuantización de Unsloth respecto al cuantizado de referencia UD-Q8_K_XL, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Cuantizacion | Tamano (GB) | KLD medio vs UD-Q8_K_XL | Mismo token top-1 |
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

- VRAM estimada para inferencia según cuantización: desde ~8 GB (UD-IQ1_S, 7,76 GB) hasta ~23 GB (UD-Q8_K_XL, 22,87 GB); el checkpoint original en NVFP4/MXFP8 ocupa unas 20 GB.
- El autor del modelo original recomienda 32 GB o más de VRAM para el checkpoint original, y soporta oficialmente 1x NVIDIA DGX Spark y dispositivos Apple Silicon con 32 GB o más de memoria (MacBook, Mac mini, Mac Studio).
- Cabe en GPUs de consumo: las cuantizaciones de 1 a 4 bits (7,76–17,63 GB) son viables en tarjetas con 12–24 GB de VRAM, como RTX 4090 (24 GB) o RTX 4080 (16 GB) para las variantes más pequeñas.
- GPUs profesionales recomendadas para las cuantizaciones mayores: A100, H100 o similares con 40–80 GB de VRAM.
- Opciones de despliegue: llama.cpp (soporte declarado), Unsloth Desktop GUI (hasta 1,9x más rápido según el autor), y herramientas compatibles con GGUF como Ollama o servidores de inferencia con endpoints compatibles (tag endpoints_compatible).
- Latencia y throughput: no disponibles. La model card menciona una aceleración de hasta 1,9x con la GUI de Unsloth, sin cifras absolutas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas para comparar con alternativas de la misma categoría. A continuación se comparan características estructurales con modelos multimodales de tamaño similar, cuando los datos están disponibles.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Inkling 2 Mini | 26,2B totales / 3,4B activos (5,4B efectivos) | no disponible | Apache 2.0 | GGUF, safetensors (NVFP4/MXFP8) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos conocidos del modelo; se recomienda auditar antes de uso en producción.
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluaciones publicadas de fiabilidad factual.
- La longitud de contexto no está documentada, lo que impide planificar casos de uso con ventanas largas.
- El listado de idiomas es genérico ("inglés y soporte multilingüe general"), sin evaluación por idioma; el rendimiento en castellano no está verificado.
- Aunque la licencia es Apache 2.0, el modelo original remite a una Política de Uso Aceptable de Thinking Machines que puede imponer restricciones adicionales al uso.
- Esta versión GGUF es una cuantización de terceros (omegabasel) del modelo original; la calidad puede degradarse en las cuantizaciones más agresivas (KLD de 0,09 y ~89% de coincidencia top-1 en UD-IQ1_S).
- El repo GGUF pesa 268 GB e incluye múltiples cuantizaciones; conviene descargar solo el archivo necesario.
- No hay información sobre latencia, throughput ni rendimiento en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/omegabasel/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Guía de ejecución de Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- Benchmarks de cuantización Unsloth Dynamic 3.1: https://unsloth.ai/docs/basics/unsloth-dynamic-v3.0-gguf
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Discord de Unsloth: https://discord.gg/unsloth
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
