# pgg3/Qwen3.5-9B-DeltaSoftmax-MLX-4bit

## Resumen

Qwen3.5-9B-DeltaSoftmax-MLX-4bit es una conversión cuantizada a 4 bits para MLX (Apple Silicon) del modelo Qwen3.5-9B modificado con Delta-Softmax, una variante de atención que sustituye el decaimiento clásico de la caché KV por una selección de claves mediante "erase kernels" entrenados. Lo publica el usuario pgg3 y se apoya en el artículo arXiv:2612.20844 ("Delta-Softmax Attention: Unbounded Recall with Key-Selective Erasure and Constant-Memory Scaling"), de Guo et al.

El objetivo es resolver el coste de memoria de la ventana de contexto: en lugar de almacenar una caché KV que crece linealmente con la longitud de la secuencia, el modelo mantiene un estado de tamaño constante (0,0 B por token) entre 4K y 262K tokens, con una caché paginada que descarta páginas según la supervivencia de las claves. La build MLX 4-bit ocupa 4,82 GiB de pesos (4,605 bpw) y tiene un pico de 5,84 GB con prompts cortos, lo que permite ejecutarla en Macs de 16 GB o más.

Es relevante porque demuestra que un modelo de 9B puede atender secuencias de 262K tokens con memoria acotada y sin degradar el recuerdo de claves persistentes, algo que afecta directamente a casos de uso de contexto largo en hardware de consumo Apple.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con atención Delta-Softmax (erase kernels + caché paginada) |
| Parámetros totales | 9B (según el nombre del modelo base Qwen/Qwen3.5-9B; recuento no verificado) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | Hasta 262K tokens verificados en la model card (rango 4K-262K) |
| Tipos de cuantización | 4-bit affine con `group_size=64`; 120 tensores `erase_kernel` preservados en FP32; existe build MLX 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, librería `mlx`); tamaño del repo 5,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y le aplica Delta-Softmax Attention: una modificación de la atención que introduce "erase kernels" (120 tensores en esta build) para decidir qué claves sobreviven en la caché. En lugar de un decaimiento continuo, se usa una erasure de tipo "thresholded cosine spherical-cap" que mantiene los hechos persistentes a decaimiento cero. La implementación MLX incluye un shader Metal (`mx.fast.metal_kernel` SIMDgroup page survival) y una `DeltaSoftmaxPagedCache` que sostiene 0,0 B/token entre 4K y 262K tokens.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card cita benchmarks de referencia en BF16 con EvalScope 1.15.1 y RULER de 500 prompts, lo que sugiere una evaluación centrada en tareas de contexto largo más que en un pipeline de alineamiento descrito. La cuantización es mixta: el backbone en 4-bit affine y los tensores de erasure en FP32 para preservar el comportamiento de la atención.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y recuperación de información en contextos muy largos (hasta 262K tokens) con memoria constante.
- Recuerdo de claves persistentes (passkey recall del 100 % en la verificación con tope de 64 páginas por capa).
- Evicción automática de borradores tras la etiqueta think (según la model card).
- Ejecución en Apple Silicon mediante MLX, con runtime Metal personalizado.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el contexto largo y el recuerdo persistente son la base técnica.

## Casos de uso

- Análisis de documentos largos en un Mac: procesar contratos, informes o libros de hasta 262K tokens con memoria acotada, aprovechando la caché paginada para no agotar la RAM del equipo.
- Asistentes de código sobre repositorios extensos: mantener el contexto de múltiples ficheros y conversaciones largas sin que el coste de la caché KV crezca con cada turno.
- Recuperación de hechos persistentes en conversaciones multi-turno: el mecanismo de erasure mantiene claves estables (por ejemplo, identificadores o preferencias del usuario) con decaimiento cero durante sesiones prolongadas.
- Evaluación de técnicas de atención en investigación: comparar Delta-Softmax frente a StreamingLLM en tareas RULER o LongBench v2 usando la build MLX como referencia reproducible.
- Procesamiento local de datos sensibles en estaciones Apple: inferencia en un Mac de 16 GB sin enviar información a servicios externos, con licencia Apache 2.0 para uso comercial.
- Prototipado de aplicaciones de contexto largo en portátiles: validar pipelines de resumen jerárquico o búsqueda sobre corpus extensos antes de escalar a GPUs de datacenter.
- Generación de resúmenes y QA sobre transcripciones o registros extensos: el pico de memoria de 5,84 GB con prompts cortos y 7,12 GB con 3.952 tokens bajo tope de páginas permite ejecutar sesiones de análisis en hardware de consumo.

## Benchmarks y rendimiento

Resultados publicados en la model card (referencia BF16, EvalScope 1.15.1 y RULER de 500 prompts):

| Benchmark | Delta-Softmax | Referencia | Notas |
|---|---|---|---|
| LongBench v2 (2048 MB) | 54,87 % | 53,28 % (Qwen3.5-9B memoria completa) | 55,47 % sin tope |
| EvalScope 5 tareas | 80,13 % sin tope / 78,86 % @ 2048 MB | 77,60 % (Qwen3.5-9B) | — |
| LongBench v2 (pool 640 MB) | 46,92 % | 38,77 % (StreamingLLM) | Estado 262K de 689 MB, 12,0× menor |
| RULER 128K, 500 prompts (pool 640 MB) | 68,34 % | 28,25 % (StreamingLLM) | +40,09 puntos; 78,99 % con 2048 MB |
| Throughput MLX (M3 Ultra, MLX 0.32.5) | 88,9-92,9 tok/s | — | Pico 5,84 GB con prompt corto |
| Memoria con tope de 64 páginas/capa (3.952 tokens) | 7,12 GB de pico | — | 100 % passkey recall |

## Requisitos de hardware

- VRAM/RAM estimada: 4,82 GiB de pesos (4,605 bpw) y pico de 5,84 GB con prompts cortos; 7,12 GB de pico con tope de 64 páginas por capa y 3.952 tokens.
- Hardware objetivo: Apple Silicon con 16 GB o más de memoria unificada (verificado en M3 Ultra con MLX 0.32.5).
- GPU NVIDIA: no disponible; esta build es específica de MLX y Metal, no de CUDA.
- Cabe en GPU de consumo: sí, en Macs de 16 GB o más; no aplica a GPUs NVIDIA en esta build.
- Despliegue: `mlx-lm` desde el fork `github.com/pgg3/mlx-lm` (rama `feat/delta-softmax-qwen35`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: 88,9-92,9 tok/s en M3 Ultra con MLX 0.32.5.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque de memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-DeltaSoftmax-MLX-4bit (este) | 9B | 262K | Caché paginada con erase kernels, 0,0 B/tok | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Caché KV completa (crece con la secuencia) | Apache 2.0 | Hugging Face |
| StreamingLLM sobre Qwen3.5-9B | 9B | 128K evaluado | Ventana deslizante con tokens ancla | Apache 2.0 (base) | Implementación de referencia |
| pgg3/Qwen3.5-9B-DeltaSoftmax (FP32) | 9B | 262K | Mismo mecanismo, módulo FP32 de 130 MB | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La build es exclusiva de MLX/Apple Silicon; no se puede ejecutar en CUDA sin una conversión adicional.
- Requiere instalar un fork de `mlx-lm` (`feat/delta-softmax-qwen35`), lo que añade dependencia de una rama no principal.
- La cuantización 4-bit puede degradar la precisión frente a la referencia BF16; los benchmarks publicados son de la versión BF16, no de esta build 4-bit.
- El recuento de parámetros no está verificado y el tamaño se infiere del nombre del modelo base; no se debe derivar VRAM del recuento sin comprobación.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe más allá de la del modelo base.
- Soporte de tool calling y agentes no documentado en la información disponible.
- Riesgo de alucinación inherente a modelos de 9B; el recuerdo de claves persistentes no elimina errores de generación.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen3.5-9B y del artículo asociado.
- El modelo tiene 44 descargas y 0 likes en el momento de la consulta: ecosistema y validación comunitaria muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/pgg3/Qwen3.5-9B-DeltaSoftmax-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Módulo FP32 Delta-Softmax: https://huggingface.co/pgg3/Qwen3.5-9B-DeltaSoftmax
- Build MLX 8-bit: https://huggingface.co/pgg3/Qwen3.5-9B-DeltaSoftmax-MLX-8bit
- Artículo: https://arxiv.org/abs/2612.20844
- Página de proyecto: https://papers.guo-ping.com/delta-softmax/
- Repositorio GitHub: https://github.com/pgg3/delta-softmax
- Fork de mlx-lm: https://github.com/pgg3/mlx-lm/tree/feat/delta-softmax-qwen35
