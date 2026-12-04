# omegabasel/Inkling-Small

## Resumen

Inkling-Small es un modelo multimodal de propósito general desarrollado por Thinking Machines que acepta entradas de texto, imagen y audio, y genera salidas de texto. Se trata de un transformer autoregresivo decoder-only de 42 capas con una columna vertebral de feed-forward basada en mezcla dispersa de expertos (MoE): cada token se enruta a 6 de 256 expertos, más 2 expertos compartidos activos en todos los tokens. El modelo está diseñado para aplicaciones de agentes, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG), así como para uso conversacional general e instrucciones.

Con 276.000 millones de parámetros totales y 12.000 millones activos por token, Inkling-Small se posiciona en la categoría de modelos MoE de gran escala con activación reducida, lo que permite un equilibrio entre capacidad y coste de inferencia. La atención es híbrida, combinando capas locales y globales, y el modelo es nativamente multimodal: las imágenes se codifican mediante un codificador jerárquico de parches y el audio mediante codificación de tokens discretos, proyectándose todas las modalidades a un espacio oculto compartido que el decoder procesa conjuntamente.

La relevancia actual de Inkling-Small radica en su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales, y en su soporte para despliegue local mediante SGLang, vLLM, TokenSpeed, Unsloth y transformers. El modelo se distribuye en BF16 y NVFP4, y cuenta con un playground y un cookbook asociados para facilitar su integración en pipelines de desarrollo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo decoder-only con MoE disperso y atención híbrida local/global |
| Parámetros totales | 276B (265.956.439.090 según safetensors) |
| Parámetros activos | 12B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16, NVFP4 |
| Idiomas soportados | Inglés, con capacidades multilingües generales en otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 y NVFP4) |

## Arquitectura y entrenamiento

Inkling-Small es un transformer decoder-only de 42 capas con una columna vertebral de mezcla de expertos dispersa. Cada token se enruta a 6 de 256 expertos, además de 2 expertos compartidos que permanecen activos en todos los tokens. La atención combina capas locales y globales, lo que permite gestionar dependencias de corto y largo alcance sin el coste cuadrático completo de una atención global en todas las capas. El modelo es nativamente multimodal: las imágenes se procesan mediante un codificador jerárquico de parches y el audio mediante codificación de tokens discretos; ambas modalidades se proyectan a un espacio oculto compartido y se procesan conjuntamente por el decoder.

Los datos de entrenamiento incluyen una amplia variedad de tipos de contenido: texto, imágenes, audio y vídeo, procedentes de fuentes públicas, terceros y generación o aumento sintético. El proceso de curación incluye limpieza, procesamiento y modificación de datasets, con pasos variables según el tipo de dato, como deduplicación y filtrado para eliminar datos de baja calidad o avanzar en objetivos de seguridad. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general en inglés y otros idiomas.
- Procesamiento de imágenes: acepta cualquier imagen basada en píxeles, con dimensiones óptimas entre 40 px y 4096 px por dimensión.
- Procesamiento de audio: acepta WAV a 16 kHz, con duración óptima inferior a 2 minutos.
- Generación de código en múltiples lenguajes de programación.
- Soporte de tool calling y function calling para sistemas de agentes.
- Razonamiento multi-paso y uso en sistemas agénticos.
- Capacidades conversacionales multi-turno.
- Integración en sistemas de generación aumentada por recuperación (RAG).
- Seguimiento de instrucciones y tareas de lenguaje natural generales.
- Salida exclusivamente en texto UTF-8.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con entradas de texto e imagen, lo que permite a los usuarios adjuntar capturas o documentos y recibir respuestas contextualizadas. Su naturaleza multimodal y su capacidad conversacional lo hacen adecuado para asistentes de soporte que necesitan interpretar tanto texto como imágenes.
- Asistentes de código en producción: Inkling-Small soporta tool calling y generación de código en múltiples lenguajes, por lo que puede integrarse en pipelines de CI/CD para sugerencias de código, revisión automatizada de parches y generación de tests, con la ventaja de una licencia Apache 2.0 que permite uso comercial sin restricciones.
- Sistemas RAG multimodales: el modelo puede procesar documentos que combinan texto e imágenes, y generar respuestas basadas en el contexto recuperado. Su ventana de contexto (no especificada) y su capacidad de procesamiento conjunto de modalidades lo hacen adecuado para bases de conocimiento con contenido visual.
- Análisis de audio y transcripción con contexto: con entrada de audio WAV a 16 kHz, el modelo puede transcribir y razonar sobre grabaciones de reuniones, llamadas o notas de voz, integrando el contenido de audio con texto e imágenes en un mismo flujo conversacional.
- Agentes autónomos multi-paso: la combinación de tool calling, razonamiento multi-paso y procesamiento multimodal permite construir agentes que interpretan imágenes, ejecutan herramientas y mantienen contexto a lo largo de tareas complejas, como automatización de flujos de trabajo con documentos escaneados.
- Asistentes de accesibilidad: el modelo puede describir imágenes y procesar audio para generar texto, lo que resulta útil en aplicaciones de accesibilidad que requieren interpretar contenido visual o sonoro y producir descripciones textuales.
- Fine-tuning e integración en productos de terceros: al distribuirse con pesos abiertos y licencia Apache 2.0, los desarrolladores pueden ajustar el modelo con datos propios y desplegarlo en infraestructura propia mediante SGLang, vLLM, TokenSpeed o Unsloth.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones comparativas con modelos de pesos abiertos y cerrados (Qwen3.5 397B-A17B, MiMo V2.5, Minimax M2.7, DeepSeek V4 Flash, entre otros), pero los valores numéricos de los benchmarks no están disponibles en la información proporcionada. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 276B parámetros totales, en BF16 se requieren aproximadamente 552 GB de VRAM solo para los pesos, más overhead de activaciones y caché KV. En NVFP4 (4 bits), el peso se reduce a aproximadamente 138 GB, más overhead.
- GPU recomendadas: para BF16, se necesitan múltiples GPU de 80 GB (A100, H100) en configuración tensor-parallel, típicamente 8 o más. Para NVFP4, se requieren al menos 2-4 GPU de 80 GB en función de la longitud de contexto y el batch.
- ¿Cabe en consumer GPU? No en BF16 ni NVFP4 con los pesos completos. No es viable en RTX 4090 (24 GB) ni en GPUs consumer de gama alta con 48 GB.
- Opciones de despliegue: SGLang, vLLM, TokenSpeed, Unsloth, transformers. También hay acceso vía API a través de proveedores de inferencia de terceros.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-Small | 276B | 12B | no disponible | Apache 2.0 | Pesos abiertos (BF16, NVFP4) |
| Qwen3.5 397B-A17B | 397B | 17B | no disponible | no disponible | Pesos abiertos |
| MiMo V2.5 | no disponible | no disponible | no disponible | no disponible | Pesos abiertos |
| Minimax M2.7 | no disponible | no disponible | no disponible | no disponible | Pesos abiertos |
| DeepSeek V4 Flash | no disponible | no disponible | no disponible | no disponible | Pesos abiertos |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada. La comparativa se limita a los datos de parámetros y licencia extraídos de la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no se especifican en la información disponible, pero al entrenarse con datos de internet y fuentes de terceros, es probable que herede sesgos presentes en esos datos.
- Riesgo de alucinación: no se cuantifica en la model card; como modelo generativo, puede producir información factualmente incorrecta, especialmente en tareas de conocimiento especializado.
- Limitaciones de contexto: la longitud de contexto no está especificada, lo que impide evaluar su idoneidad para tareas de contexto muy largo.
- Limitaciones de idioma: el modelo está orientado principalmente al inglés, con capacidades multilingües generales no detalladas; el rendimiento en castellano u otros idiomas no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, pero se debe consultar la política de uso aceptable del modelo (Acceptable Use Policy) para conocer restricciones adicionales de uso.
- Caveats para producción: el tamaño del repositorio (531,9 GB) y los requisitos de VRAM (aproximadamente 552 GB en BF16) implican una infraestructura de múltiples GPU de gama alta; el despliegue en entornos con recursos limitados requiere cuantización NVFP4 y planificación cuidadosa.
- La información sobre el proceso de entrenamiento (número de tokens, composición exacta, RLHF/DPO) no está disponible, lo que limita la evaluación de su comportamiento en dominios específicos.

## Enlaces

- Hugging Face: https://huggingface.co/omegabasel/Inkling-Small
- Modelo BF16 (Thinking Machines): https://huggingface.co/thinkingmachines/Inkling-Small
- Modelo NVFP4: https://huggingface.co/thinkingmachines/Inkling-Small-NVFP4
- Playground: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy
- Receta SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-Small
- Receta vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-Small
- Receta TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#Inkling
- Receta Unsloth: https://unsloth.ai/docs/models/inkling
- Blog de Hugging Face: https://hf.co/blog/thinkingmachines-inkling
