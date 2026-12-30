# xStazz/Ternary-Bonsai-27B-gguf

## Resumen

Ternary Bonsai 27B es una cuantizacion ternaria completa del modelo Qwen3.6-27B, publicada por el usuario xStazz en formato GGUF para llama.cpp. El modelo conserva la arquitectura hibrida de atencion del original (aproximadamente 75 % de atencion lineal y 25 % de atencion completa) pero sustituye todos los pesos del lenguaje por valores ternarios {−1, 0, +1} agrupados en bloques de 128 con escalares FP16, lo que reduce el peso a unos 1,71 bits por parametro y un tamano desplegado de unos 7,2 GB frente a los 54 GB en FP16.

La propuesta surge del proyecto Bonsai de Prism ML y esta orientada a inferencia en dispositivo (portatil, GPU de consumo o movil). Segun la model card, retiene cerca del 95 % del rendimiento en modo razonamiento del modelo en precision completa y mantiene capacidades de tool calling y comportamiento agentico, con una ventana de contexto de 262 000 tokens gracias al backbone de atencion mayoritariamente lineal y a la cuantizacion 4-bit de la KV cache.

Es relevante ahora porque ofrece un punto de operacion de peso muy bajo sin recurrir a "escapes" de precision en capas criticas: embeddings, proyecciones de atencion, MLP y LM head estan todos en ternario, lo que permite ejecutar un modelo de clase 27B en hardware de consumo con kernels especificos para CUDA, Metal y CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid attention (~75 % linear / ~25 % full attention), SwiGLU MLP, RoPE, RMSNorm |
| Parametros totales | ~27,3 B de pesos de lenguaje (~24,8 B backbone en 64 bloques + ~2,5 B embedding/LM head) + ~0,46 B vision tower (27 bloques); metadatos del Hub: 26.895.998.464 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262 000 tokens |
| Tipos de cuantizacion | Ternaria Q2_0_g128: pesos {−1, 0, +1} en slots de 2 bits con escalado FP16 por grupo de 128; vision tower en HQQ 4-bit; KV cache en 4-bit; mmproj en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q2_0_g128) para llama.cpp; existencias MLX 2-bit y GGUF 1-bit en repositorios separados |

## Arquitectura y entrenamiento

El modelo deriva de Qwen3.6-27B con la arquitectura sin cambios: 64 bloques con atencion hibrida (mayoritariamente lineal y solo 16 capas con atencion completa), SwiGLU, RoPE y RMSNorm, mas un tower de vision de 27 bloques. Sobre esa base se aplica una cuantizacion post-entrenamiento ternaria en la que cada grupo de 128 pesos comparte un factor de escala FP16 y cada peso toma uno de tres valores. El coste efectivo es de aproximadamente 1,71 bits por peso (log2(3) ≈ 1,585 bits de informacion mas la escala amortizada), lo que supone una reduccion ideal de ~9,4x frente a FP16. Los pesos empaquetados se consumen directamente mediante kernels personalizados para llama.cpp en CUDA y Metal, sin expansion a FP16.

La model card no detalla el proceso de entrenamiento del modelo base (volumen de tokens, composicion del dataset, RLHF/DPO), por lo que esos datos quedan como no disponibles. Si se mencionan dos componentes añadidos: una capa drafter de decodificacion especulativa DSpark entrenada contra el modelo Bonsai 27B, que reporta un speedup de decodificacion de 1,34x en el camino CUDA, y una cuantizacion HQQ de 4 bits para el tower de vision, empaquetado en un mmproj de ~0,63 GB que solo se carga cuando hay entrada de imagen.

## Capacidades

- Generacion de texto conversacional en modo razonamiento, con retencion reportada de razonamiento, matematica y codigo en regimen sub-4 bits.
- Razonamiento matematico: puntuacion reportada de 93,40, a dos puntos de la precision completa.
- Generacion de codigo: puntuacion reportada de 85,96.
- Uso de herramientas y comportamiento agentico: puntuacion reportada de 74,01 en tareas de agentic tool use.
- Modo thinking con etiquetas think en el prompt de chat.
- Entrada multimodal de imagenes mediante el tower de vision HQQ 4-bit (mmproj opcional).
- Contexto largo de 262 000 tokens con KV cache cuantizada a 4 bits.
- Decodificacion especulativa mediante la capa drafter DSpark.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de audio: no disponible.

## Casos de uso

- Asistente de razonamiento en portatil: el modelo ocupa unos 7,2 GB desplegado y la model card reporta ~26 tok/s en un Apple M5 Pro, por lo que puede ejecutarse localmente con contexto largo sin GPU dedicada.
- Codigo asistido en estaciones de trabajo de consumo: con 85,96 en codigo y soporte de etiquetas think, se integra en plugins de edicion para autocompletado, refactorizacion y explicacion de codigo sin depender de la nube.
- Analisis de documentos extensos: la ventana de 262 000 tokens y la KV cache 4-bit permiten procesar informes, contratos o repositorios completos en una sola pasada sobre hardware de consumo.
- Agentes con uso de herramientas: las puntuaciones agenticas reportadas (~74) permiten construir flujos multi-paso con function calling, como agentes de consulta a APIs o automatizacion de tareas internas.
- Procesamiento multimodal en dispositivo: cargando el mmproj de ~0,63 GB, el modelo puede describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas en local.
- Servicio de razonamiento con coste reducido: desplegado en CUDA con la capa DSpark (1,34x de speedup), sirve peticiones de razonamiento con un consumo de memoria muy inferior al de un modelo de 27B en FP16.
- Prototipado de investigacion sobre cuantizacion: util como referencia reproducible para estudiar el efecto de pesos ternarios en tareas de razonamiento, dado que todos los pesos del lenguaje comparten el mismo esquema Q2_0_g128.

## Benchmarks y rendimiento

La model card reporta una media de 80,49 en 15 benchmarks de modo thinking, frente a 72,73 del build convencional IQ2_XXS, con un tamano menor. Las puntuaciones por tarea disponibles son:

| Metrica | Resultado reportado | Referencia |
|---|---|---|
| Media en 15 benchmarks (thinking mode) | 80,49 | 72,73 (IQ2_XXS convencional) |
| Matematica | 93,40 | "a dos puntos de la precision completa" |
| Codigo | 85,96 | no disponible |
| Agentic tool use | 74,01 | no disponible |
| Retencion frente a FP16 | ~95 % | no disponible |
| Velocidad de decodificacion | ~26 tok/s en Apple M5 Pro | no disponible |
| Speedup con DSpark (CUDA) | 1,34x | no disponible |

No se detallan los benchmarks concretos del conjunto de 15 ni las condiciones de medicion; la model card remite al whitepaper del proyecto.

## Requisitos de hardware

- Almacenamiento: ~7,2 GB desplegados (5,9 GB en el calculo ideal a 1,71 bits/peso); el repositorio completo ocupa 86,5 GB segun los metadatos del Hub.
- VRAM/RAM para inferencia: ~7,2 GB para los pesos del lenguaje, mas ~0,63 GB si se carga el tower de vision; el repositorio de la model card indica ~4,3 GB de KV cache a ventana completa de 262K con cuantizacion 4-bit.
- Cabe en GPU de consumo: si, con margen en tarjetas de 12 GB o superiores (RTX 4090, RTX 4080, etc.); tambien cabe en un Apple M5 Pro, donde se reportan ~26 tok/s.
- GPU de datacenter: la model card no aporta cifras para A100/H100, aunque los kernels CUDA personalizados de llama.cpp son compatibles.
- Opciones de despliegue: llama.cpp (CUDA, Metal, CPU), MLX para Apple Silicon (companero Ternary-Bonsai-27B-mlx-2bit) y mlx-swift para iOS/macOS; no se menciona soporte de vLLM, TGI ni Ollama.
- Latencia y throughput: ~26 tok/s en Apple M5 Pro en modo local; 1,34x de speedup con la capa DSpark en CUDA. No hay cifras de throughput batched en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ternary Bonsai 27B (este) | ~27,3 B (+0,46 B vision) | 262K | GGUF Q2_0_g128 (~7,2 GB) | Apache 2.0 | Peso ternario completo, ~1,71 bits/peso, media 80,49 en 15 benchmarks thinking |
| Build IQ2_XXS convencional del mismo base | ~27 B | 262K (segun base) | GGUF 2-bit convencional | Apache 2.0 (base) | Media 72,73 en 15 benchmarks thinking; mayor tamano que este modelo |
| Bonsai-27B-gguf (1-bit, Prism ML) | ~27 B | 262K | GGUF 1-bit (~3,9 GB) | Apache 2.0 | Punto de operacion para movil (iPhone 17 Pro Max); no se publican puntuaciones aqui |
| Qwen3.6-27B (FP16) | ~27 B | 262K | safetensors FP16 (~54 GB) | Apache 2.0 | Base sin cuantizar; ~95 % de su rendimiento se retiene en el modelo ternario |

No se dispone de resultados de benchmark frente a otros modelos de la misma categoria distintos del propio Qwen3.6-27B y del build IQ2_XXS.

## Limitaciones y advertencias

- No hay datos de evaluacion de sesgos ni de idiomas distintos del ingles; el campo de idiomas del Hub esta vacio.
- Las puntuaciones de la model card son agregadas y provienen del propio autor del proyecto; no se detallan las condiciones de evaluacion ni el conjunto completo de benchmarks.
- La cuantizacion ternaria puede degradar tareas no cubiertas por los benchmarks reportados; el 95 % de retencion se refiere a la media del conjunto evaluado.
- El modelo requiere kernels personalizados de llama.cpp (fork de PrismML) para los formatos Q2_0_g128 y la decodificacion especulativa; con versiones upstream compatibles el soporte puede ser parcial o inexistente.
- La entrada multimodal exige cargar el mmproj HQQ 4-bit; sin el, el modelo solo procesa texto.
- El repositorio de esta ficha es una publicacion de un usuario individual (xStazz) con 0 descargas y 0 likes, y la model card describe el proyecto de Prism ML; conviene verificar la procedencia de los pesos antes de uso en produccion.
- La licencia Apache 2.0 del modelo base y de esta publicacion permite uso comercial, pero no exime de revisar los terminos y la trazabilidad de los pesos publicados por terceros.
- Contexto de 262 000 tokens sin datos de rendimiento especifico por encima de ventanas mas cortas; la KV cache crece hasta ~4,3 GB en ventana completa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xStazz/Ternary-Bonsai-27B-gguf
- Web de Prism ML: https://prismml.com
- Whitepaper: https://github.com/PrismML-Eng/Bonsai-demo/blob/main/bonsai-27b-whitepaper.pdf
- Demo y ejemplos: https://github.com/PrismML-Eng/Bonsai-demo
- Fork de llama.cpp con kernels low-bit: https://github.com/PrismML-Eng/llama.cpp
- Fork de MLX: https://github.com/PrismML-Eng/mlx
- Fork de mlx-swift (iOS/macOS): https://github.com/PrismML-Eng/mlx-swift
- Compañero MLX 2-bit: https://huggingface.co/prism-ml/Ternary-Bonsai-27B-mlx-2bit
- Compañero 1-bit GGUF: https://huggingface.co/prism-ml/Bonsai-27B-gguf
- Discord: https://discord.gg/prismml
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
