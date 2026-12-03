# obitresearch/Obit-Mallard-1.0-9B

## Resumen

Obit Mallard 1.0-9B es un modelo de lenguaje de 8.985 millones de parámetros desarrollado por Obit Research como un *finetune* de conversión de Qwen/Qwen3.5-9B. No es un preentrenamiento nuevo: parte de los pesos de Qwen3.5-9B y modifica únicamente las 8 capas de atención completa para reducir drásticamente el tamaño de la caché KV, manteniendo intactas las 24 capas Gated-DeltaNet del modelo original. El objetivo es hacer viable el contexto completo de 262.144 tokens en GPUs de consumo.

La innovación principal es la compresión de la caché KV mediante multi-head latent attention (MLA, al estilo de DeepSeek-V2) combinada con sparse attention (DeepSeek Sparse Attention, como en DeepSeek-V3.2). El resultado es una caché de 6.288 bytes por token frente a los 32.768 del modelo original en f16, lo que supone una reducción de 5,2x: 1,65 GB frente a 8,59 GB a plena longitud de contexto.

Es relevante ahora porque permite ejecutar el contexto completo de 262k tokens con pesos de 8 bits en una GPU de 12 GB, algo que el Qwen3.5-9B original no consigue ni con caché KV de 8 bits (requiere 16 GB) ni con la caché f16 por defecto (24 GB). El coste es una degradación moderada en razonamiento matemático y científico, con una ligera penalización en código y conocimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (24 capas Gated-DeltaNet + 8 capas de atención completa con MLA y sparse attention), basado en Qwen3.5 |
| Parámetros totales | 8.985.784.832 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | GGUF desde UD-Q2_K_XL (3,4 GB) hasta BF16 (18,0 GB); pesos bf16; caché KV latente a 4 bits (q4_1, grupo 32) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, 17,97 GB, solo decodificador de texto), GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura de Qwen3.5-9B con 32 capas: 24 capas Gated-DeltaNet (estado recurrente de tamaño fijo, unos 50 MB por secuencia, sin caché KV) y 8 capas de atención completa (índices 3, 7, ..., 31), que son las únicas que almacenan caché KV. Mallard mantiene todo bit-idéntico excepto esas 8 capas de atención, donde introduce tres cambios. Primero, la caché clave/valor se representa como un latente de bajo rango (MLA): por token y capa, un vector de rango 512-1.024 en lugar de 4 cabezas de clave y 4 de valor de 256 dimensiones; el latente se almacena a 4 bits (q4_1, grupo 32) junto con claves rotatorias de 4 bits y escalas de key-norm en fp32. Segundo, cada query lee solo los 4.096 tokens pasados más relevantes mediante DeepSeek Sparse Attention: un pequeño "lightning indexer" puntúa cada token pasado a partir de una clave de índice de 8 bits (FP8 E4M3) y selecciona el top 4.096; antes de la posición 4.096 se leen todos los tokens. Tercero, las capas convertidas se entrenaron con destilación on-policy para que igualen las salidas del modelo original sobre las propias generaciones del modelo convertido.

El modelo incluye además una cabeza de predicción multi-token (MTP) heredada de Qwen3.5-9B, sin cambios y en Q8_0 (2,4 GB), que actúa como borrador de decodificación especulativa para los GGUF, con una aceleración de generación de 1,3-1,7x. La model card no detalla el volumen de tokens de entrenamiento ni la composición del dataset de destilación.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo.
- Razonamiento de largo alcance con modo *thinking* activado.
- Recuperación de información en contexto largo (long-context retrieval).
- Comprensión de código en repositorios largos (RepoQA).
- Generación y finalización de código (HumanEval+).
- Razonamiento matemático (AIME 2025 y 2026).
- Razonamiento científico (GPQA Diamond).
- Seguimiento de instrucciones (IFEval, modo estricto y laxo).
- Respuesta a preguntas sobre documentos largos (LongBench v2).
- Decodificación especulativa mediante cabeza MTP para acelerar la generación en GGUF.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Capacidades multilingües: limitadas al inglés según los metadatos del modelo.

## Casos de uso

- Procesamiento de documentos largos en GPU de consumo: con contexto de 262.144 tokens y una caché KV de solo 1,65 GB, se puede cargar un corpus extenso (manuales, expedientes, bases de conocimiento) en una única GPU de 12 GB con pesos Q8_0 y hacer preguntas sobre él sin fragmentar el documento.
- Recuperación en contexto largo (RAG sin índice externo): el modelo mantiene un rendimiento en RULER cercano al original (−0,15 a −0,74 puntos según longitud), por lo que se puede usar como recuperador-generador sobre ventanas de 128k-262k tokens en lugar de montar un pipeline de búsqueda vectorial.
- Análisis de repositorios de código: con 74,17 en RepoQA (por encima de los 71,25 del original), es adecuado para tareas de comprensión de código a nivel de repositorio, como localización de funciones, explicación de módulos o generación de parches sobre bases de código que caben en contexto.
- Asistente conversacional de largo alcance: con 83,0 en IFEval chat y buen rendimiento en comparaciones cara a cara, sirve para atención al cliente o asistentes que mantienen historiales extensos sin perder el hilo, gracias a la caché KV reducida que abarata la concurrencia.
- Servicio con alta concurrencia en hardware limitado: 16 peticiones simultáneas de 82.944 tokens requieren 7,8 GiB de caché KV con Mallard frente a 40,5 GiB del original con caché f16 y 21,5 GiB con caché de 8 bits, lo que permite desplegar un endpoint multi-usuario en una sola GPU de 24 GB.
- Generación de código en producción con decodificación especulativa: la cabeza MTP incluida acelera la generación 1,3-1,7x en llama.cpp, útil en pipelines de CI/CD o asistentes de autocompletado donde la latencia importa; el rendimiento en HumanEval+ es de 87,80 pass@1.
- Razonamiento científico y matemático con presupuesto de pensamiento amplio: para GPQA Diamond y AIME conviene asignar al menos 80k-130k tokens de pensamiento, ya que el modelo razona entre 1,07x y 1,25x más que el original y con topes bajos deja respuestas sin terminar.

## Benchmarks y rendimiento

Todas las comparaciones son emparejadas (mismos prompts, muestreo y semillas) con *thinking* activado y el muestreo recomendado por el equipo de Qwen.

| Área | Benchmark | Qwen3.5-9B | Mallard 1.0-9B |
|---|---|---|---|
| Recuperación en contexto largo | RULER (1.440 filas), a 8k / 32k / 128k | referencia | −0,15 / +0,18 / −0,74 |
| Código en contexto largo | RepoQA (pooled @0.8) | 71,25 | 74,17 |
| QA en contexto largo | LongBench v2 (pooled) | 28,0 | 28,0 |
| Conocimiento | MMLU-Pro (500) | 78,8 | 77,6 |
| Seguimiento de instrucciones | IFEval (200), estricto / laxo | 91,0 / 96,1 | 90,5 / 94,8 |
| Chat | IFEval (chat) / juez cara a cara | 82,0 / 10 de 30 | 83,0 / 11 de 30 |
| Código | HumanEval+ (164), pass@1 | 89,63 | 87,80 |
| Razonamiento científico | GPQA Diamond (198), ~80k de presupuesto | 83,33 | 81,31 |
| Razonamiento matemático | AIME 2025 + 2026 (120), 130k de presupuesto | 89,17 | 85,83 |

En GPQA Diamond con un tope de 32.768 tokens, 18 de 198 respuestas de Mallard seguían en modo pensamiento al alcanzar el límite (frente a 3 de Qwen), y la puntuación cae a 76,26 frente a 82,83.

## Requisitos de hardware

- VRAM estimada a contexto completo (262k), pesos más caché, antes de buffers de ejecución: Q4 ~7,6 GB; Q8_0 ~11,2 GB; BF16 ~19,6 GB.
- GPU recomendadas: una RTX 4090 (24 GB) ejecuta BF16 a contexto completo; una GPU de 12 GB ejecuta Q8_0 a contexto completo; con Q4 cabe en tarjetas de ~8 GB. Para servicio concurrente, A100 o H100 permiten muchas secuencias simultáneas (16 peticiones de 82.944 tokens consumen 7,8 GiB de caché KV).
- Cabe en GPU de consumo: sí, con Q8_0 en 12 GB y con Q4 en torno a 8 GB a plena longitud de contexto.
- Opciones de despliegue: llama.cpp mediante los GGUF incluidos; PyTorch con `transformers` y `trust_remote_code=True` usando la implementación de referencia `modeling_mallard.py`. Soporte en vLLM, TGI u Ollama: no disponible en la información proporcionada.
- Latencia y throughput: la decodificación especulativa con la cabeza MTP Q8_0 proporciona una aceleración de generación de 1,3-1,7x en los GGUF. No se publican cifras absolutas de tokens por segundo.
- Almacenamiento: el repositorio ocupa 88,1 GB por incluir todos los GGUF, las matrices de importancia y los ficheros de procedencia; los pesos bf16 solos son 17,97 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Caché KV a 262k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Obit Mallard 1.0-9B | 8,99B | 262.144 | 1,65 GB (6.288 B/token) | Apache 2.0 | Hugging Face, GGUF y safetensors |
| Qwen3.5-9B (modelo base) | 9B | 262.144 | 8,59 GB f16 / 4,56 GB 8-bit / 2,42 GB 4-bit | no disponible en la información | Hugging Face |
| DeepSeek-V2 (referencia de MLA) | no disponible | no disponible | no disponible | no disponible | no disponible |
| DeepSeek-V3.2 (referencia de sparse attention) | no disponible | no disponible | no disponible | no disponible | no disponible |

Frente al modelo base, Mallard ofrece la misma arquitectura y contexto con una caché KV 5,2x menor y un coste de calidad moderado: mejora en RepoQA (+2,92) y en chat juzgado (11 de 30 frente a 10 de 30), empata en LongBench v2, y pierde entre 1,2 y 3,3 puntos en MMLU-Pro, HumanEval+, GPQA Diamond y AIME. Los datos de los modelos de referencia de DeepSeek no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Degradación medible en razonamiento matemático (AIME: 85,83 frente a 89,17) y científico (GPQA Diamond: 81,31 frente a 83,33), además de una caída de 2,0 puntos en MMLU-Pro.
- El modelo razona entre 1,07x y 1,25x más que el original; con topes de pensamiento bajos (por ejemplo, 32.768 tokens en GPQA) deja respuestas incompletas y la puntuación se desploma a 76,26.
- La sparse attention limita cada query a los 4.096 tokens más relevantes: aunque RULER se mantiene cercano, la degradación crece con la longitud (−0,74 puntos a 128k) y puede afectar a tareas que requieran dependencias exactas a muy larga distancia.
- Modelo solo en inglés; no se declara soporte multilingüe.
- Requiere `trust_remote_code=True` con la implementación de referencia `modeling_mallard.py`; el soporte en motores de inferencia distintos de llama.cpp y transformers no está confirmado.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base Qwen3.5-9B; conviene verificar las condiciones del modelo original.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones específicas de sesgo ni de tasa de alucinación en la información proporcionada.
- Al ser un *finetune* de conversión y no un preentrenamiento, la calidad está acotada por la del modelo base; los datos de entrenamiento de destilación no se detallan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/obitresearch/Obit-Mallard-1.0-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Especificación del formato (FORMAT.md): https://huggingface.co/obitresearch/Obit-Mallard-1.0-9B/blob/main/FORMAT.md
- Implementación de referencia (modeling_mallard.py): https://huggingface.co/obitresearch/Obit-Mallard-1.0-9B/blob/main/modeling_mallard.py
- Guía de GGUF (GGUF.md): https://huggingface.co/obitresearch/Obit-Mallard-1.0-9B/blob/main/GGUF.md
- Página de investigación de Obit Research: https://obitmc.com/research
