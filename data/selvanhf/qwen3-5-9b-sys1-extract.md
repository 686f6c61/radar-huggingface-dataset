# selvanhf/qwen3.5-9b-sys1-extract

## Resumen
Qwen3.5-9B es un modelo fundacional multimodal desarrollado por el equipo Qwen (Alibaba) que combina un codificador de visión con un modelo de lenguaje causal de aproximadamente 9.653 millones de parámetros. El repositorio `selvanhf/qwen3.5-9b-sys1-extract` es un fine-tuning derivado del checkpoint base `Qwen/Qwen3.5-9B-Base`, publicado con licencia Apache 2.0 y orientado a tareas de extracción de información a partir de entradas imagen-texto. La relevancia de este modelo radica en su arquitectura híbrida, que mezcla capas de atención lineal (Gated DeltaNet) con atención clásica y capas de mezcla dispersa de expertos (MoE), lo que permite una inferencia de alto rendimiento con menor coste computacional.

El modelo soporta de forma nativa una ventana de contexto de 262.144 tokens, extensible hasta 1.010.000 tokens, y está entrenado con fusión temprana de tokens multimodales, lo que le permite alcanzar paridad con la generación Qwen3 en razonamiento, código, agentes y comprensión visual. Su pipeline declarado es `image-text-to-text`, por lo que puede recibir imágenes junto con texto y generar respuestas textuales.

Al tratarse de un fine-tuning específico sobre el checkpoint base, hereda las capacidades generales del modelo original (multilingüismo amplio, tool calling, razonamiento multi-paso) y añade un ajuste orientado a la extracción estructurada de información, aunque la model card no documenta de forma explícita los detalles de ese ajuste ni los datos empleados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido Gated DeltaNet + Gated Attention + FFN (con capas MoE) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (la model card indica "9B" y arquitectura MoE dispersa, pero no se especifica el número de parámetros activos) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible (formato safetensors; compatible con vLLM, SGLang, KTransformers) |
| Idiomas soportados | 201 idiomas y dialectos (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura de transformer causal con codificador de visión y fusión temprana de tokens multimodales. El layout oculto se organiza en 8 bloques, cada uno compuesto por 3 sub-bloques de Gated DeltaNet seguidos de FFN y 1 sub-bloque de Gated Attention seguido de FFN. La dimensión oculta es de 4096, con 32 capas, embedding de 248.320 tokens (con padding) y una FFN de dimensión intermedia 12.288. Las capas de Gated DeltaNet usan 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128; las capas de Gated Attention usan 16 cabezas para Q y 4 para KV, con dimensión de cabeza 256 y RoPE de 64 dimensiones. El entrenamiento incluye multi-token prediction (MTP) con múltiples pasos.

El proceso de entrenamiento consta de pre-entrenamiento y post-entrenamiento. La model card menciona entrenamiento de RL a escala de millones de entornos de agentes con distribuciones de tareas progresivamente complejas, así como una infraestructura de entrenamiento multimodal con casi el 100 % de eficiencia respecto al entrenamiento solo de texto. No se detalla el número exacto de tokens de entrenamiento ni la composición del dataset en la información disponible. El fine-tuning concreto de este repositorio (`sys1-extract`) no está documentado en la model card más allá de su condición de derivado del checkpoint base.

## Capacidades
- Generación de texto y razonamiento multimodal (entrada imagen-texto, salida texto).
- Comprensión visual: el modelo integra un codificador de visión con fusión temprana, lo que le permite responder preguntas sobre imágenes y extraer información de ellas.
- Razonamiento, código y matemáticas: la model card reporta paridad con Qwen3 y mejora sobre Qwen3-VL en benchmarks de razonamiento, coding, agentes y comprensión visual.
- Soporte multilingüe amplio (201 idiomas y dialectos).
- Capacidad de tool calling y function calling (heredada del modelo base, según la orientación a agentes de la familia Qwen3.5).
- Razonamiento multi-paso y uso en entornos de agentes (entrenamiento RL con scaffolds de agentes a gran escala).
- Modo de pensamiento (thinking): la familia Qwen3.5 incluye variantes con etiquetas think; la model card del base menciona modelos Thinking en la comparativa.
- Extracción de información estructurada a partir de entradas imagen-texto (orientación declarada por el nombre del fine-tuning `sys1-extract`).

## Casos de uso
- Extracción de datos de documentos escaneados: el modelo puede recibir una imagen de una factura o formulario y devolver los campos estructurados en texto, aprovechando su codificador de visión y su contexto de 262.144 tokens para procesar documentos largos.
- Digitalización de tablas e informes: al combinar visión y generación de texto, puede transcribir tablas de imágenes a formato Markdown o JSON, útil en pipelines de ingestión de datos.
- Asistencia en atención al cliente multimodal: gestiona conversaciones multi-turno con imágenes adjuntas (capturas, fotos de producto) y mantiene contexto largo gracias a su ventana extensible.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas a partir de descripciones e imágenes de diagramas.
- Análisis de capturas de pantalla para agentes de automatización: el modelo puede interpretar la interfaz representada en una imagen y decidir la siguiente acción en un flujo de agente multi-paso.
- Procesamiento multilingüe de contenido visual: con 201 idiomas, puede extraer texto de imágenes en distintos idiomas y traducirlo o normalizarlo en un solo paso.
- Investigación en razonamiento multimodal: su arquitectura híbrida y su contexto de hasta 1.010.000 tokens lo hacen adecuado para experimentos de razonamiento sobre documentos extensos con soporte visual.

## Benchmarks y rendimiento
La model card incluye resultados parciales de benchmarks de lenguaje para Qwen3.5-9B frente a GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking y Qwen3-30BA3B-Thinking-2507. Los datos disponibles en la información proporcionada son:

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80.8 | 74.8 | 82.7 | 80.9 | 82.5 | 79.1 |
| MMLU-Redux | 91.0 | 87.8 | 92.5 | 91.4 | no disponible (dato truncado en la información) | no disponible |

No se han publicado en la información disponible resultados completos de benchmarks de visión, código (HumanEval) ni matemáticas (GSM8K) para este modelo. Los datos restantes de la tabla original aparecen truncados.

## Requisitos de hardware
- VRAM estimada para inferencia: con 9.653 millones de parámetros en safetensors (aproximadamente 19,3 GB de pesos en precisión de 16 bits), se requieren al menos unos 20 GB de VRAM para cargar los pesos en fp16/bf16, más memoria para el codificador de visión y el KV cache.
- En cuantización de 8 bits, la huella se reduce a aproximadamente 10-11 GB; en 4 bits, a unos 6-7 GB (estimaciones orientativas, no confirmadas en la información disponible).
- GPU recomendadas: A100 (40/80 GB), H100, y GPUs de consumo con 24 GB o más (RTX 4090, RTX 3090) para fp16; GPUs con 8-12 GB podrían ejecutar variantes cuantizadas.
- Opciones de despliegue: transformers, vLLM, SGLang y KTransformers, según la model card. No se menciona soporte explícito para llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B | 9,65B | 262.144 (ext. 1.010.000) | 82,5 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B | no disponible | no disponible | 79,1 | Apache 2.0 | Hugging Face |
| Qwen3-30BA3B-Thinking-2507 | 30B (MoE) | no disponible | 80,9 | no disponible | Hugging Face |
| GPT-OSS-20B | 20B | no disponible | 74,8 | no disponible | no disponible |

El modelo destaca por ofrecer un rendimiento en MMLU-Pro superior a alternativas de mayor tamaño como Qwen3-30BA3B-Thinking-2507 y GPT-OSS-20B, con una licencia permisiva Apache 2.0 y una ventana de contexto muy amplia. No se dispone de datos comparativos de benchmarks de visión ni de código en la información proporcionada.

## Limitaciones y advertencias
- El fine-tuning `sys1-extract` no documenta sus datos de ajuste ni su metodología, por lo que su comportamiento específico en extracción puede diferir del modelo base y no está validado en la model card.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en extracción de información de imágenes donde el texto puede ser ambiguo o de baja calidad.
- La model card no detalla los sesgos conocidos del modelo; al entrenarse con datos web a gran escala, es probable que herede sesgos sociales y culturales, aunque no se cuantifican.
- Aunque se declaran 201 idiomas, el rendimiento puede variar significativamente entre idiomas y no se ofrecen métricas por idioma.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base original y las condiciones de los datos de entrenamiento.
- El contexto extensible hasta 1.010.000 tokens puede degradar la calidad en los extremos de la ventana y aumentar el consumo de memoria del KV cache.
- No se dispone de información sobre cuantizaciones oficiales ni sobre el rendimiento en GPUs de consumo, lo que limita la planificación de despliegues en producción.

## Enlaces
- Repositorio del modelo: https://huggingface.co/selvanhf/qwen3.5-9b-sys1-extract
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
