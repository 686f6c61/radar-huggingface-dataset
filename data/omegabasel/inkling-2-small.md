# omegabasel/Inkling-2-Small

## Resumen

Inkling 2 Small es un modelo multimodal de propósito general desarrollado por Thinking Machines que acepta entradas de texto e imagen y genera texto. Se trata de un transformer autoregresivo decoder-only de 48 capas con una columna vertebral de mezcla de expertos (MoE) dispersa: cada token se enruta a 8 de 384 expertos. Con 594.000 millones de parámetros totales y 17.000 millones activos, el modelo combina una ventana de contexto de hasta 1 millón de tokens con capacidades nativas de visión.

El modelo está pensado para desarrolladores que construyen aplicaciones de IA: sistemas agénticos y de uso de herramientas, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG). Se distribuye con pesos abiertos bajo licencia Apache 2.0, lo que permite investigación, ajuste fino e integración en productos de terceros.

La relevancia actual del modelo radica en su combinación de escala MoE eficiente (solo 17B parámetros activos por token), contexto extremadamente largo (1M tokens) y multimodalidad nativa, todo ello con pesos abiertos. Se distribuye en dos formatos de checkpoint: NVFP4 (precisión nativa, requiere al menos 500 GB de VRAM agregada) y MXFP8 (requiere al menos 800 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de 48 capas con MoE dispersa (8 de 384 expertos por token), atención híbrida local/global, vision transformer para imágenes |
| Parametros totales | 594.050.672.720 (594B) |
| Parametros activos | 17B |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | MXFP8 y NVFP4 (precisión nativa NVFP4) |
| Idiomas soportados | Inglés, con capacidades multilingües generales en otros idiomas; múltiples lenguajes de programación |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoints NVFP4 y MXFP8); tags indican 8-bit y modelopt |

## Arquitectura y entrenamiento

Inkling 2 Small es un transformer autoregresivo decoder-only de 48 capas con una columna vertebral de mezcla de expertos (MoE) dispersa. Cada token se enruta a 8 de 384 expertos, lo que resulta en 17B parámetros activos sobre un total de 594B. La atención es un híbrido de capas locales y globales, lo que permite gestionar una ventana de contexto de hasta 1M tokens de forma eficiente. El modelo es nativamente multimodal: las imágenes se codifican mediante un vision transformer y las entradas de imagen y texto se proyectan en un espacio oculto compartido que el decoder procesa conjuntamente.

Los datos de entrenamiento incluyen una amplia variedad de tipos de contenido: texto, imágenes y vídeo, procedentes de fuentes públicas, terceros, generación interna y datos sintéticos o aumentados. El proceso de curación incluye limpieza, procesamiento, deduplicación y filtrado para eliminar datos de baja calidad y avanzar en objetivos de seguridad. El modelo fue preentrenado, entrenado intermedio y postentrenado en NVFP4, que es su precisión nativa. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno con instrucciones.
- Razonamiento y tareas de lenguaje natural de propósito general.
- Comprensión de imágenes (entrada multimodal imagen-texto) con resolución recomendada entre 40px y 4096px por dimensión.
- Generación y asistencia de código en múltiples lenguajes de programación.
- Soporte para sistemas agénticos y de uso de herramientas (tool calling / function calling), según la orientación de uso del modelo.
- Capacidades multilingües generales, con inglés como idioma principal.
- Integración en sistemas RAG gracias a la ventana de contexto de hasta 1M tokens.
- Salida exclusivamente en texto codificado en UTF-8.

## Casos de uso

- Asistentes de código en producción: el modelo puede integrarse en pipelines de CI/CD y entornos de desarrollo para autocompletado, revisión y generación de código en múltiples lenguajes, apoyándose en su soporte para tool calling y su contexto de 1M tokens para manejar repositorios completos.
- Atención al cliente automatizada: gestión de conversaciones multi-turno con contexto largo, incluyendo el análisis de capturas de pantalla o documentos escaneados enviados por el usuario gracias a su entrada multimodal.
- Sistemas RAG sobre corpus extensos: la ventana de 1M tokens permite incorporar grandes volúmenes de documentación directamente en el contexto, reduciendo la dependencia de recuperación externa en casos de corpus medianos.
- Agentes autónomos multi-paso: el modelo puede planificar y ejecutar secuencias de acciones con uso de herramientas, adecuado para automatización de flujos de trabajo que requieren razonamiento sobre texto e imágenes.
- Análisis de documentos técnicos y visuales: extracción de información de manuales, diagramas e informes que combinan texto e imágenes, con salida de texto estructurado.
- Asistentes de investigación: síntesis de literatura científica y técnica con contexto largo, permitiendo procesar múltiples artículos o patentes en una sola pasada.
- Moderación y clasificación de contenido multimodal: análisis conjunto de texto e imagen para tareas de filtrado y etiquetado en plataformas.

## Benchmarks y rendimiento

La model card referencia una tabla de evaluaciones comparativa (Open Weights Flash / Open Weights Pro) que no está completa en la información disponible, por lo que no se pueden presentar resultados numéricos concretos. Según el autor, el checkpoint MXFP8 presenta una mejora marginal de 1-2 puntos porcentuales sobre el NVFP4 en las evaluaciones, diferencia que el propio autor considera no significativa para casos prácticos.

No se han publicado resultados de benchmarks detallados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 500 GB de VRAM agregada para el checkpoint NVFP4; al menos 800 GB para el checkpoint MXFP8.
- Configuraciones de ejemplo para NVFP4: 2x NVIDIA B300 o 4x NVIDIA H200.
- Configuraciones de ejemplo para MXFP8: 4x NVIDIA B300 o 8x NVIDIA H200.
- No cabe en GPU de consumo (RTX 4090, etc.) dado el tamaño del modelo y los requisitos de VRAM agregada.
- Opciones de despliegue: SGLang, vLLM, TokenSpeed, Unsloth y Hugging Face Transformers, cada uno con sus dependencias.
- Post-entrenamiento: Miles, SkyRL y Snowflake Cortex Training.
- Acceso vía API de terceros: NVIDIA, Fireworks, Together, Baseten, Nebius, Modal y Cloudflare Workers AI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la información proporcionada. La model card menciona categorías "Open Weights Flash" y "Open Weights Pro" en su tabla de evaluaciones, pero sin detallar los modelos concretos ni los resultados, por lo que no es posible establecer una comparativa rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Small | 594B totales / 17B activos | 1M tokens | Apache 2.0 | Pesos abiertos (NVFP4, MXFP8) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo requiere hardware de gama muy alta (clústeres multi-GPU con al menos 500 GB de VRAM agregada), lo que limita su despliegue local a infraestructuras especializadas.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala; no se detallan en la información disponible las tasas específicas ni las mitigaciones aplicadas.
- El idioma principal es el inglés; las capacidades multilingües se describen como "generales" sin garantías de calidad equiparable en otros idiomas.
- Aunque la licencia es Apache 2.0, la model card enlaza una política de uso aceptable (Acceptable Use Policy) que conviene revisar antes de un despliegue comercial.
- La información sobre sesgos conocidos no está detallada en la documentación disponible.
- El checkpoint MXFP8 ofrece solo una mejora marginal (1-2 puntos) sobre el NVFP4 a cambio de mayores requisitos de VRAM, por lo que el autor recomienda NVFP4 para todos los casos de uso.
- No se especifican en la información disponible los detalles sobre datos de entrenamiento (número de tokens, composición exacta) ni sobre técnicas de alineación (RLHF/DPO).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omegabasel/Inkling-2-Small
- Checkpoint NVFP4 (autor original): https://huggingface.co/thinkingmachines/Inkling-2-Small
- Checkpoint MXFP8: https://huggingface.co/thinkingmachines/Inkling-2-Small-MXFP8
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook (GitHub): https://github.com/thinking-machines-lab/tinker-cookbook
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Small
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Small
- Receta de TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2
- Receta de Unsloth: https://unsloth.ai/docs/models/inkling-2
- Miles (post-entrenamiento): https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-small
- SkyRL (post-entrenamiento): https://docs.skyrl.ai/docs/models/inkling2
- Snowflake Cortex Training: https://github.com/snowflakedb/cortex-training
- Together AI: https://www.together.ai/models/inkling-2-small
- Baseten: https://www.baseten.co/library/inkling-2-small
- Nebius Token Factory: https://tokenfactory.nebius.com/endpoints/public/thinkingmachines%2FInkling-2-Small
- Modal: https://modal.com/library/thinking-machines/inkling-2-small
- Cloudflare Workers AI: https://developers.cloudflare.com/workers-ai/models/inkling-2-small/
- Paquete tml-renderers (PyPI): https://pypi.org/project/tml-renderers/
