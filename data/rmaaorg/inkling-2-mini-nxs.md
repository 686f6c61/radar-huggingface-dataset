# rmaaorg/Inkling-2-Mini-NXS

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc., publicado el 20 de noviembre de 2026 con pesos abiertos bajo licencia Apache 2.0. Acepta entradas de texto e imagen y genera texto, y está orientado a aplicaciones de desarrollo: asistentes de código, sistemas agénticos con uso de herramientas, chatbots y pipelines de generación aumentada por recuperación (RAG). El checkpoint distribuido en este repositorio (rmaaorg/Inkling-2-Mini-NXS) es una conversión de 8 bits del modelo original, con pesos en safetensors y compatibilidad con transformers.

Arquitectura destacable: un transformer decodificador de 24 capas con capas de feed-forward de mezcla de expertos dispersa (MoE), donde las 12 capas centrales se ejecutan tres veces compartiendo pesos, lo que da 48 aplicaciones de capa por token. Cada token se enruta a 8 de 128 expertos por capa. El modelo es nativamente multimodal, con un vision transformer que proyecta imágenes y texto a un espacio oculto compartido. Tiene 26.400 millones de parámetros totales y unos 3.400 millones activos por pasada, con un contexto de hasta 1 millón de tokens.

Su relevancia actual radica en la combinación de contexto extremadamente largo, multimodalidad nativa, arquitectura MoE eficiente en cómputo y una licencia permisiva (Apache 2.0) que facilita el ajuste fino y la integración en productos de terceros. El checkpoint cuantizado a 8 bits reduce los requisitos de memoria hasta permitir inferencia en hardware de consumo con 32 GB o más.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decodificador con MoE dispersa y capas centrales repetidas (looped transformer), atención híbrida local/global, vision transformer para imágenes |
| Parámetros totales | 26.400 millones (26,4B) |
| Parámetros activos | 3,4B por pasada; 5,4B efectivos por token con las tres pasadas de las capas repetidas |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantización | NVFP4 y MXFP8 (checkpoint original); este repositorio está en 8 bits (modelopt); versiones GGUF cuantizadas vía Unsloth y llama.cpp |
| Idiomas soportados | Inglés y soporte multilingüe general (la model card no detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (este repositorio, 8 bits); GGUF disponible mediante herramientas externas |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo multimodal de tipo looped. Consta de 24 capas decodificadoras con capas MoE en el feed-forward: cada token se enruta a 8 de 128 expertos. Las 12 capas centrales se ejecutan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa a partir de 24 capas de pesos. La atención combina capas locales y globales, lo que resulta coherente con la ventana de 1M tokens. La modalidad de imagen se procesa mediante un vision transformer y se proyecta junto con el texto a un espacio oculto compartido que el decodificador procesa de forma conjunta. La model card indica que cada pasada adicional por las capas repetidas añade aproximadamente 1.000 millones de parámetros activos efectivos.

El entrenamiento utilizó datos de texto, imagen y vídeo procedentes de fuentes públicas de internet, repositorios públicos, generación interna y datos sintéticos o aumentados. La curación incluyó limpieza, deduplicación y filtrado para eliminar datos de baja calidad y avanzar objetivos de seguridad. La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco detalla innovaciones adicionales como decodificación especulativa o atención lineal; la innovación arquitectónica principal documentada es el esquema de capas repetidas con pesos compartidos.

## Capacidades

- Generación de texto conversacional e instrucciones de propósito general.
- Comprensión de imágenes: acepta cualquier imagen en píxeles, con rendimiento óptimo entre 40 y 4096 píxeles por dimensión.
- Razonamiento multimodal: procesa conjuntamente texto e imagen en un espacio oculto compartido.
- Soporte de múltiples lenguajes de programación, según la model card.
- Uso en sistemas agénticos y de uso de herramientas (tool calling), según la descripción del modelo.
- Aplicable a asistentes de código, chatbots y sistemas RAG.
- Contexto de hasta 1M tokens para conversaciones y documentos extensos.
- Soporte multilingüe general, con inglés como idioma principal.
- Capacidad de ajuste fino posterior (post-training) mediante Miles y SkyRL.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales extensos gracias a su ventana de 1M tokens, manteniendo el contexto de interacciones previas y documentación de producto sin truncar.
- Generación y asistencia de código en producción: su soporte de varios lenguajes de programación y su orientación a tool calling permiten integrarlo en pipelines de CI/CD para revisión de código, generación de tests y corrección automática.
- Análisis de documentos largos con imágenes: informes, contratos o expedientes que combinan texto y capturas pueden procesarse en una sola pasada gracias al contexto de 1M tokens y a la entrada de imagen.
- Sistemas RAG multimodales: el modelo puede consumir fragmentos recuperados de texto e imágenes y generar respuestas fundamentadas, adecuado para bases de conocimiento con contenido visual.
- Asistentes agénticos multi-paso: su capacidad de tool calling y razonamiento multi-paso lo hace apto para agentes que planifican y ejecutan tareas con herramientas externas.
- Despliegue en local para prototipado: el checkpoint de 8 bits cabe en hardware de consumo con 32 GB o más (MacBooks, Mac mini, DGX Spark), lo que permite experimentar sin infraestructura de servidor.
- Ajuste fino para dominios específicos: al publicarse con pesos abiertos y licencia Apache 2.0, puede adaptarse con Miles o SkyRL a tareas verticales.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones que compara Inkling 2 Mini con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL. Sin embargo, la información proporcionada solo contiene el encabezado de la tabla y no los valores numéricos de los resultados. Por tanto:

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El checkpoint original se distribuye en unas 20 GB en precisiones mixtas NVFP4 y MXFP8; este repositorio de 8 bits ocupa 40,4 GB.
- VRAM recomendada: 32 GB o más para el checkpoint de 8 bits.
- Hardware soportado oficialmente: 1x NVIDIA DGX Spark; dispositivos Apple Silicon con 32 GB o más de memoria (MacBook, Mac mini, Mac Studio); otras GPU con 32 GB o más de VRAM.
- Cabe en GPU de consumo de gama alta con 32 GB o más; no se especifican modelos concretos de RTX.
- Opciones de despliegue: transformers (Hugging Face), SGLang, vLLM, TokenSpeed, NVIDIA Dynamo, Unsloth (incluidas versiones GGUF cuantizadas), llama.cpp, Llama App, y en Apple Silicon Ollama y Exo Labs.
- Post-entrenamiento: Miles y SkyRL.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La model card cita como comparables Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL, pero no se dispone de sus especificaciones ni de los resultados numéricos de la comparación en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26,4B totales / 3,4B activos | 1M tokens | Apache 2.0 | Pesos abiertos en HF, Tinker |
| Gemma 4 31B | no disponible | no disponible | no disponible | no disponible |
| Muse Glimmer | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible |
| Nemotron 3.5 Super VL | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al entrenarse con datos de internet, es previsible que herede sesgos de esas fuentes, pero no se cuantifican.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado tasas de alucinación.
- El soporte multilingüe es "general" según la model card, sin lista detallada de idiomas ni evaluaciones por idioma.
- Aunque la licencia es Apache 2.0, existe una Política de Uso Aceptable del modelo que puede imponer restricciones adicionales al uso.
- El checkpoint de este repositorio está cuantizado a 8 bits, lo que puede introducir degradación de calidad respecto al original en NVFP4/MXFP8; no se documentan métricas de esa degradación.
- La ventana de 1M tokens no implica que el rendimiento se mantenga uniforme en toda la longitud; no se aportan datos de recuperación en contexto largo.
- No se especifican los datos de entrenamiento en detalle (número de tokens, composición), lo que limita la evaluación de riesgos de contaminación de benchmarks.
- Para producción, conviene validar el comportamiento en tool calling y en tareas agénticas, ya que no se publican evaluaciones específicas de esas capacidades.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rmaaorg/Inkling-2-Mini-NXS
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Receta de TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- Documentación de Unsloth: https://unsloth.ai/docs/inkling-2-mini
- Llama App: https://llama.app/
- Ollama: https://ollama.com/library/inkling-2-mini
- Documentación de Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- Documentación de SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
