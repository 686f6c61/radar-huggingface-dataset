# OrbitLabsCo/Inkling-2-Mini

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc. que acepta entradas de texto e imagen y genera salidas de texto. Se trata de un transformer autoregresivo con arquitectura "looped" (recurrente en profundidad) y capas de mezcla de expertos dispersa (MoE), disenado para aplicaciones de desarrollo de IA como sistemas agénticos, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG).

La arquitectura combina 24 capas de decoder-only con capas MoE dispersas, donde las 12 capas centrales se ejecutan tres veces con pesos compartidos, resultando en 48 aplicaciones de capa por token a partir de 24 capas de pesos. El modelo tiene 26.4B parámetros totales con 3.4B activos por capa, aunque el paso múltiple por las capas looped eleva los parámetros activos efectivos a 5.4B por token. La atención es híbrida, combinando capas locales y globales, y el modelo es nativamente multimodal gracias a un vision transformer que proyecta imágenes y texto a un espacio oculto compartido.

Su relevancia actual radica en que ofrece una ventana de contexto de hasta 1M tokens en un checkpoint de solo 20 GB en precisiones mixtas NVFP4 y MXFP8, lo que permite ejecutarlo en hardware local como una NVIDIA DGX Spark o dispositivos Apple Silicon con 32 GB o más de memoria. Se distribuye con pesos abiertos bajo licencia Apache 2.0, lo que facilita su investigación, ajuste fino e integración en productos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con capas MoE dispersas y bucle de profundidad (looped transformer) |
| Parametros totales | 26.4B |
| Parametros activos | 3.4B por capa; 5.4B efectivos por token (tres pasadas por las capas looped) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 (checkpoint distribuido); versiones GGUF cuantizadas disponibles via Unsloth y llama.cpp |
| Idiomas soportados | Inglés y soporte multilingüe general; múltiples lenguajes de programación |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint mixto NVFP4/MXFP8; GGUF cuantizado disponible |

## Arquitectura y entrenamiento

Inkling 2 Mini es un transformer decoder-only de 24 capas con capas de feed-forward MoE dispersas. Cada token se enruta a 8 de 128 expertos en cada capa. Las 12 capas centrales se ejecutan tres veces con pesos compartidos, lo que da 48 aplicaciones de capa por token a partir de 24 capas de pesos; cada pasada adicional por las capas looped añade aproximadamente 1.0B de parámetros activos efectivos. La atención es un híbrido de capas locales y globales. El modelo es nativamente multimodal: las imágenes se codifican mediante un vision transformer y las entradas de imagen y texto se proyectan a un espacio oculto compartido que el decoder procesa conjuntamente.

Los datos de entrenamiento incluyen una amplia variedad de tipos de contenido, como texto, imágenes y vídeo, procedentes de fuentes públicas de internet, repositorios públicos, generación interna y datos sintéticos o aumentados. La curación de datos incluye limpieza, procesamiento y modificación de los conjuntos, con pasos variables según el tipo de dato que pueden incluir deduplicación y filtrado para eliminar datos de baja calidad o para avanzar en objetivos de seguridad. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno con instrucciones.
- Comprensión de imágenes: acepta cualquier imagen basada en píxeles, con rendimiento óptimo cuando cada dimensión está entre 40 px y 4096 px.
- Razonamiento multimodal: procesa conjuntamente texto e imagen en un espacio oculto compartido.
- Generación de código en múltiples lenguajes de programación.
- Soporte para sistemas agénticos y de uso de herramientas (tool-use), según la model card.
- Soporte para sistemas de generación aumentada por recuperación (RAG).
- Capacidades multilingües generales, con inglés como idioma principal.
- Ventana de contexto de hasta 1M tokens para documentos y conversaciones extensas.

## Casos de uso

- Asistentes de código en producción: el modelo puede integrarse en pipelines de CI/CD y entornos de desarrollo para generar, revisar y explicar código en múltiples lenguajes, aprovechando su soporte para tool calling y su contexto de hasta 1M tokens para analizar repositorios completos.
- Atención al cliente automatizada: puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 1M tokens, manteniendo el hilo de interacciones extensas y consultando documentación adjunta.
- Análisis de documentos con imágenes: al aceptar entradas de imagen y texto de forma nativa, puede procesar facturas, capturas de pantalla, diagramas o formularios escaneados junto con instrucciones textuales para extraer y resumir información.
- Sistemas RAG empresariales: su contexto extendido permite incluir grandes volúmenes de documentos recuperados en una sola pasada, reduciendo la necesidad de fragmentación agresiva y mejorando la coherencia de las respuestas.
- Agentes autónomos multi-paso: el soporte para tool-use y razonamiento multi-paso lo hace adecuado para orquestar flujos de trabajo que requieren consultar APIs, interpretar resultados intermedios y tomar decisiones encadenadas.
- Despliegue en hardware local: con un checkpoint de 20 GB y requisitos de 32 GB de VRAM o memoria unificada, puede ejecutarse en una NVIDIA DGX Spark o en Apple Silicon (MacBook, Mac mini, Mac Studio) para prototipado, investigación y aplicaciones de privacidad donde los datos no deben salir del dispositivo.
- Fine-tuning e investigación: al distribuirse con pesos abiertos bajo Apache 2.0 y soportar post-entrenamiento con Miles y SkyRL, es adecuado para experimentación académica y adaptación a dominios específicos.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones que compara Inkling 2 Mini con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL. Sin embargo, en la información proporcionada no se incluyen los valores numéricos de dichos benchmarks, únicamente los encabezados de la tabla y los nombres de los modelos comparados. Por tanto, no se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- Checkpoint de aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8.
- VRAM recomendada: 32 GB o más.
- GPU compatibles: 1x NVIDIA DGX Spark; otras GPU y plataformas posibles con 32 GB o más de VRAM.
- Apple Silicon: dispositivos con 32 GB o más de memoria unificada (MacBook, Mac mini, Mac Studio).
- Cabe en GPU de consumo: sí, siempre que dispongan de 32 GB o más de VRAM; no se especifican modelos concretos de consumo más allá de la DGX Spark.
- Opciones de despliegue: Hugging Face, SGLang, vLLM, TokenSpeed, NVIDIA Dynamo, Unsloth (incluidas versiones GGUF cuantizadas), llama.cpp (para GGUF cuantizados), Llama App, Ollama y Exo Labs en Apple Silicon.
- Post-entrenamiento: Miles y SkyRL.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La model card compara Inkling 2 Mini con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL, pero no se proporcionan los valores numéricos de rendimiento ni las especificaciones detalladas de los modelos comparados en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26.4B totales / 5.4B activos efectivos | 1M tokens | Apache 2.0 | Pesos abiertos en Hugging Face |
| Gemma 4 31B | no disponible | no disponible | no disponible | no disponible |
| Muse Glimmer | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible |
| Nemotron 3.5 Super VL | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos específicos en la información disponible; al entrenarse con datos de internet, es probable que herede sesgos presentes en dichas fuentes.
- Riesgo de alucinación: no se cuantifica en la model card; como todo modelo generativo, puede producir información incorrecta o inventada, especialmente en tareas de razonamiento factual.
- Limitaciones de idioma: el inglés es el idioma principal; el soporte multilingüe es general y no se especifica su alcance ni calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero existe una Política de Uso Aceptable del modelo que puede imponer restricciones adicionales al uso.
- Caveats para producción: no se proporcionan datos de benchmarks numéricos ni métricas de latencia/throughput; el checkpoint requiere precisiones NVFP4/MXFP8 y hardware con 32 GB o más de memoria, lo que limita su despliegue en GPUs de consumo de gama media.
- El modelo está fechado en noviembre de 2026 y el repositorio de Hugging Face muestra 0 descargas y 0 likes en el momento de la consulta, lo que indica que su adopción y validación por la comunidad aún no están contrastadas.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/OrbitLabsCo/Inkling-2-Mini
- Hugging Face (pesos del autor): https://huggingface.co/thinkingmachines/Inkling-2-Mini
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
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
