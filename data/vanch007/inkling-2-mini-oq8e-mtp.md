# vanch007/Inkling-2-Mini-oQ8e-mtp

## Resumen

Inkling-2-Mini-oQ8e-mtp es una cuantización de precisión mixta en formato MLX del modelo thinkingmachines/Inkling-2-Mini, un modelo multimodal de tipo mixture-of-experts con bucle (looped MoE) que combina un codificador de visión con un modelo de lenguaje de 26,4B parámetros totales y 3,4B activos (5,4B activos efectivos a lo largo de las tres pasadas del bucle intermedio). Lo publica el usuario vanch007 en Hugging Face y está pensado para ejecutarse en Apple Silicon mediante oMLX 0.8.1 o superior.

La cuantización se ha realizado con oQ (oMLX v0.8.1) y calibración imatrix oQe sobre 128 muestras de 512 tokens, manteniendo los expertos enrutados en sus formatos originales NVFP4 (capas 0-19) y MXFP8 (capas 20-23) para evitar pérdida por recuantización, mientras que las proyecciones de atención, embeddings y cabeza de vocabulario pasan a 8 bits afín. El checkpoint incluye también el codificador de visión y el borrador de decodificación especulativa DSpark (MTP) en `mtp.safetensors`, lo que permite acelerar la inferencia con oMLX Lightning MTP.

Su relevancia radica en que ofrece un modelo multimodal MoE de más de 26B parámetros en un espacio de almacenamiento de 18,8 GB, ejecutable en equipos Apple Silicon con memoria unificada de 128 GB, con una media efectiva de 5,619 bits por peso para el modelo de lenguaje y la visión (5,741 incluyendo el borrador DSpark).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (looped MoE), multimodal (lenguaje + visión) |
| Parametros totales | 26,4B en el modelo base (26,707B lógicos en el checkpoint cuantizado, incluyendo visión y borrador) |
| Parametros activos | 3,4B por pasada; 5,4B activos efectivos en el bucle de 3 pasadas |
| Longitud de contexto | No disponible (evaluado hasta 16K en la model card) |
| Tipos de cuantizacion | NVFP4 grupo 16 (expertos capas 0-19), MXFP8 grupo 32 (expertos capas 20-23), 8-bit afín grupo 64 (atención, embeddings, cabeza), BF16 (visión y borrador DSpark), FP32 (router y controladores de bucle) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts con arquitectura de bucle: el bloque intermedio se ejecuta tres veces, lo que eleva los parámetros activos efectivos de 3,4B a 5,4B. Los expertos enrutados de las capas 0 a 19 conservan su formato original NVFP4 (grupo 16, 4,50 bits/peso efectivos) y los de las capas 20 a 23 su formato MXFP8 (grupo 32, 8,25 bits/peso), sumando 24,461B de pesos lógicos en esos dos formatos (91,6% del total). Las proyecciones de atención, embeddings y cabeza de vocabulario se cuantizan a 8 bits afín con grupo 64 (1,572B lógicos), el codificador de visión y el borrador DSpark permanecen en BF16 (0,637B) y el router y los controladores de bucle en FP32 (0,036B).

La cuantización emplea calibración imatrix oQe con 128 muestras de 512 tokens. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si se aplicaron técnicas de RLHF o DPO. El checkpoint incluye el borrador DSpark de decodificación especulativa (MTP) en `mtp.safetensors`, que habilita la aceleración Lightning MTP de oMLX.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, pipeline `image-text-to-text`).
- Procesamiento de imágenes mediante el codificador de visión integrado (0,318B parámetros lógicos en BF16).
- Razonamiento de múltiples pasos gracias al bucle de 3 pasadas del bloque intermedio.
- Decodificación especulativa mediante el borrador DSpark (MTP) incluido en el checkpoint.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Asistente multimodal local en Apple Silicon: el modelo acepta imagen y texto, por lo que puede usarse para descripción de imágenes, respuesta a preguntas visuales y conversación multi-turno ejecutándose íntegramente en un Mac con chip M3 Max o superior y 128 GB de memoria unificada.
- Evaluación de razonamiento en local sin conexión: con 170/210 (80,95%) en el conjunto de 210 preguntas que combina ARC-C, CMMLU, GSM8K, MMLU-Pro y TruthfulQA, es adecuado para prototipado de agentes de razonamiento en entornos aislados.
- Generación de código y matemáticas en flujos de desarrollo: el modelo base incluye capacidades de razonamiento matemático (GSM8K en el conjunto de evaluación); se puede integrar en asistentes de programación locales con oMLX como backend.
- Inferencia acelerada con decodificación especulativa: el borrador DSpark incluido permite alcanzar 22,2 tok/s en prefill 1024 y 25,2 tok/s en prefill 4096 en un M3 Max 128 GB, útil para aplicaciones interactivas de chat con latencia baja.
- Procesamiento de documentos con contexto largo: soporta hasta 16K tokens de contexto con un pico de memoria de 24,05 GiB, adecuado para resumen y extracción de información de documentos extensos con imágenes.
- Despliegue en pipelines de investigación reproducibles: al ser una cuantización determinista con calibración imatrix documentada y licencia Apache 2.0, sirve para replicar experimentos de evaluación de MoE multimodales en hardware de consumo Apple.

## Benchmarks y rendimiento

Evaluación realizada en Apple M3 Max 128 GB, oMLX 0.8.1, con DSpark MTP activado:

| Benchmark | Resultado |
|---|---|
| Conjunto de 210 preguntas (ARC-C, CMMLU, GSM8K, MMLU-Pro, TruthfulQA) | 170/210 (80,95%) |
| Memoria pico (contexto 1K / 16K) | 20,02 / 24,05 GiB |
| Decodificación single-stream pp1024 / pp4096 | 22,2 / 25,2 tok/s |

No se han publicado resultados desglosados por benchmark individual ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 20,02 GiB de pico con contexto de 1K y 24,05 GiB con contexto de 16K en Apple M3 Max 128 GB.
- Almacenamiento del checkpoint: 18,8 GB (18,062 GiB de tensores).
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (M3 Max 128 GB es la configuración de referencia); no se documentan requisitos para GPU NVIDIA.
- Compatibilidad con GPU de consumo: el formato MLX está orientado a Apple Silicon; no se indica soporte para RTX 4090 u otras GPU de consumo NVIDIA.
- Opciones de despliegue: oMLX 0.8.1 o superior (requisito explícito), con Lightning MTP para decodificación especulativa. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 22,2 tok/s con prefill 1024 y 25,2 tok/s con prefill 4096 en M3 Max 128 GB con DSpark MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-oQ8e-mtp | 26,4B totales / 3,4B activos (5,4B efectivos) | No disponible (evaluado a 16K) | Apache 2.0 | MLX safetensors | Hugging Face (vanch007) |
| thinkingmachines/Inkling-2-Mini | 26,4B totales / 3,4B activos | No disponible | Apache 2.0 | Safetensors (original) | Hugging Face (thinkingmachines) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Requiere oMLX 0.8.1 o superior; no es compatible con otros runtimes de inferencia documentados (vLLM, llama.cpp, Ollama, TGI).
- El formato MLX está restringido a Apple Silicon; no hay soporte documentado para GPU NVIDIA.
- Los idiomas soportados no están especificados, por lo que el rendimiento multilingüe no está garantizado.
- No se documentan sesgos conocidos ni tasas de alucinación.
- La cuantización de 8 bits afín en atención, embeddings y cabeza de vocabulario introduce pérdida respecto al modelo base en BF16, aunque los expertos conservan su formato original.
- La evaluación se limita a un conjunto agregado de 210 preguntas (80,95%), sin desglose por tarea ni comparativa con el modelo base sin cuantizar.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini.
- El modelo base tiene 26,4B parámetros totales; aunque solo 3,4B están activos por pasada, la memoria requerida (20-24 GiB) exige hardware con memoria unificada amplia.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/Inkling-2-Mini-oQ8e-mtp
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- oQ / oMLX: https://github.com/jundot/omlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- X (Twitter) del autor: https://x.com/vanchYe
- Perfil Hugging Face del autor: https://huggingface.co/vanch007
