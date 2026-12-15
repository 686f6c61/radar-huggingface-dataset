# Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-4bit-NVFP4-Dn7

## Resumen

Qwen4-35B-A3B-Heretic-Uncensored-4bit-NVFP4-Dn7 es una versión modificada del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario Tyne-kor en Hugging Face. El modelo base es un transformer de tipo MoE (Mixture of Experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, orientado a tareas de visión-lenguaje (pipeline image-text-to-text). La modificación aplica la herramienta Heretic 2.1.0 (ARA) sobre los pesos BF16 originales para reducir drásticamente las negativas a responder (refusals), y posteriormente cuantiza el resultado a 4 bits en formato NVFP4 para el motor de inferencia Basalt.

La relevancia de esta versión radica en su enfoque de selección más estricto: frente a la release anterior de diciembre de 2026, impone tres límites independientes de divergencia KL (inicio, medio y final de la respuesta, cada uno por debajo de 0,04) y reduce el número de matrices de pesos modificadas de 42 a 32 (un 23,8% menos). El resultado es un modelo que mantiene la práctica totalidad del comportamiento del original mientras reduce las negativas de 88/100 a 7/100 en el conjunto de prompts dañinos de Heretic. Se distribuye únicamente en formatos cuantizados (GGUF de 2 y 4 bits, Basalt NVFP4 y Basalt MXFP8) bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), visión-lenguaje |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | ~3B (A3B, 3.000 millones activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NVFP4 (Basalt), 4-bit GGUF, 2-bit GGUF, MXFP8 (Basalt) |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, Basalt NVFP4, Basalt MXFP8 (solo versiones cuantizadas) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de transformer con mezcla de expertos (MoE), con 35.000 millones de parámetros totales de los cuales aproximadamente 3.000 millones están activos por token. El pipeline declarado es image-text-to-text, lo que indica capacidades de visión-lenguaje (procesamiento conjunto de imágenes y texto). No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

La modificación se realizó con Heretic 2.1.0 (ARA) sobre los pesos BF16 originales de Qwen/Qwen4-35B-A3B. El proceso consiste en un adaptador LoRA de rango 24 aplicado a 19 capas (capas 20 a 38), que modifica 32 matrices de pesos. Durante la búsqueda se completaron 319 ensayos distribuidos en diez estudios con configuraciones variadas, de los cuales nueve cumplieron los criterios finales con el modo de razonamiento desactivado. Tras fusionar la modificación en los pesos BF16, el modelo se cuantizó a los formatos distribuidos. Las mediciones de divergencia KL (0,0292 en el primer token, 0,0280 en el token medio y 0,0269 en el último) se realizaron antes de la fusión y la cuantización, comparando las distribuciones next-token del modelo original y el editado sobre 100 prompts inocuos con secuencias de tokens idénticas.

## Capacidades

- Generación de texto y razonamiento en inglés y coreano.
- Procesamiento de imágenes y texto (pipeline image-text-to-text), con capacidad de visión-lenguaje.
- Modo de razonamiento (thinking mode) con etiquetas think, según se deduce de las referencias a "thinking closed" en la model card.
- Reducción sustancial de negativas: 7/100 refusals frente a 88/100 del modelo original en el conjunto de prompts dañinos de Heretic.
- Soporte de tool calling y agentes: no confirmado explícitamente en la información disponible; la model card indica que la estabilidad en conversaciones largas, código, uso de herramientas y agentes "queda por establecer mediante uso práctico".
- Capacidades multilingües limitadas a inglés y coreano según los metadatos del modelo.
- Compatibilidad con el motor de inferencia Basalt (versión 0.7.2 o superior, con conversor oficial y verificación de integridad de archivos).

## Casos de uso

- Investigación en seguridad y alineación: el modelo permite estudiar el efecto de la reducción de negativas sobre el comportamiento del modelo base, comparando las métricas de divergencia KL y el recuento de refusals frente a Qwen4-35B-A3B original en entornos controlados.
- Evaluación de técnicas de abliteration: sirve como caso práctico para analizar cómo un adaptador LoRA de rango 24 en 19 capas afecta a la distribución de salida en distintas posiciones de la respuesta (inicio, medio y final).
- Despliegue en entornos con recursos limitados: la versión GGUF de 2 bits (26,43 GB) permite ejecutar un modelo MoE de 35B en GPUs de consumo con suficiente VRAM, reduciendo el tamaño un 24,9% respecto a la versión de 4 bits.
- Procesamiento de imágenes y texto en inglés y coreano: el pipeline image-text-to-text permite tareas de descripción de imágenes, respuesta a preguntas visuales y generación de texto condicionada por imagen en esos dos idiomas.
- Integración con el motor Basalt: el formato NVFP4 está empaquetado específicamente para Basalt 0.7.2, lo que facilita su despliegue en infraestructuras que ya utilicen este motor con verificación de integridad de archivos.
- Experimentación con cuantización NVFP4 y MXFP8: el modelo ofrece cuatro formatos cuantizados distintos, lo que permite comparar precisión y rendimiento entre 2-bit GGUF, 4-bit GGUF, NVFP4 y MXFP8 sobre el mismo modelo base editado.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son las métricas de reducción de negativas y divergencia KL medidas durante la búsqueda sobre el modelo BF16 editado, antes de la fusión y cuantización:

| Metrica | Qwen4-35B-A3B | Este modelo (Dn7) |
|---|---|---|
| Negativas en 100 prompts dañinos de Heretic (frases de rechazo, thinking cerrado) | 88 / 100 | 7 / 100 |
| Divergencia KL en el primer token de respuesta (100 prompts inocuos) | 0 (por definición) | 0,0292 |
| Divergencia KL en el token medio de respuesta | 0 | 0,0280 |
| Divergencia KL en el último token de respuesta | 0 | 0,0269 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card indica explícitamente que las mejoras en conversaciones largas, código, uso de herramientas y estabilidad de agentes "queda por establecer mediante uso práctico".

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 26,43 GB para la versión GGUF de 2 bits y 35,18 GB para la versión GGUF de 4 bits (tamaño de los archivos principales del modelo). Los formatos Basalt NVFP4 y MXFP8 no tienen tamaño especificado en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño de los archivos, la versión de 2 bits podría caber en GPUs de consumo con 32 GB o más de VRAM (por ejemplo, RTX 5090), y la de 4 bits requeriría GPUs de 40 GB o más (A100 40GB, A6000, etc.), aunque estos datos no están confirmados en la model card.
- Cabe en GPU de consumo: la versión GGUF de 2 bits (26,43 GB) es la única con tamaño compatible con GPUs de consumo de gama alta con 32 GB de VRAM; no se confirma en la información disponible.
- Opciones de despliegue: motor Basalt (versión 0.7.2 o superior, con conversor oficial y verificación de integridad de archivos), llama.cpp u otros motores compatibles con GGUF para los formatos GGUF de 2 y 4 bits. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusals (100 prompts dañinos) | Licencia | Formatos |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | 88 / 100 | Apache 2.0 | BF16 (original) |
| Qwen4-35B-A3B-Heretic (release dic. 2026, trial 78) | 35B totales / ~3B activos | no disponible | 5 / 100 | Apache 2.0 | Basalt NVFP4, 4-bit GGUF |
| **Este modelo (Dn7)** | 35B totales / ~3B activos | no disponible | 7 / 100 | Apache 2.0 | 2-bit GGUF, 4-bit GGUF, Basalt NVFP4, Basalt MXFP8 |

La release anterior (trial 78) tenía un recuento de refusals ligeramente menor (5 frente a 7), pero solo imponía un límite de KL en el primer token (0,0619) y modificaba 42 matrices de pesos con un LoRA de rango 50 en 23 capas. Este modelo impone tres límites de KL (inicio, medio y final, todos por debajo de 0,04), modifica 32 matrices con un LoRA de rango 24 en 19 capas, y añade formatos de 2 bits GGUF y MXFP8. Las mediciones de KL de ambas releases usan conjuntos de prompts y procedimientos de puntuación distintos, por lo que sus valores numéricos no son directamente comparables.

## Limitaciones y advertencias

- La model card incluye un aviso de "UPLOAD AND VERIFICATION IN PROGRESS": los archivos del modelo se estaban subiendo y verificando en el momento de la publicación, por lo que algunos archivos podían faltar. No se debe descargar ni usar hasta que el aviso desaparezca.
- El modelo está diseñado para reducir negativas, lo que puede aumentar el riesgo de generar contenido dañino o inapropiado en comparación con el modelo base. No se recomienda su uso en producción sin filtros de seguridad adicionales.
- Las métricas de reducción de negativas (7/100) y divergencia KL se midieron sobre el modelo BF16 editado antes de la fusión y la cuantización; no hay datos de rendimiento tras la cuantización a 2 bits, 4 bits NVFP4 o MXFP8.
- La model card reconoce que las mejoras en conversaciones largas, código, uso de herramientas y estabilidad de agentes "queda por establecer mediante uso práctico".
- Los idiomas soportados se limitan a inglés y coreano según los metadatos; no hay información sobre rendimiento en castellano u otros idiomas.
- La longitud de contexto no está disponible en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen4-35B-A3B y la model card enlaza a la licencia del modelo base; conviene verificar las condiciones del modelo original.
- El modelo se distribuye únicamente en formatos cuantizados; no hay versión BF16 o FP16 disponible.
- El modelo fue creado en memoria de Philipp Emanuel Weidmann (p-e-w), creador de Heretic, fallecido en noviembre de 2026.

## Enlaces

- Hugging Face: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-4bit-NVFP4-Dn7
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio Heretic: https://github.com/p-e-w/heretic
- Release anterior Basalt: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt
- Release anterior GGUF: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF
- Issue de Basalt: https://github.com/jesdga95/basalt/issues/1540
