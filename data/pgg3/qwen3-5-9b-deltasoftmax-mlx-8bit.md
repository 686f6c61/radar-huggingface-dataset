# pgg3/Qwen3.5-9B-DeltaSoftmax-MLX-8bit

## Resumen

Qwen3.5-9B-DeltaSoftmax-MLX-8bit es una variante cuantizada a 8 bits para Apple Silicon (formato MLX) del modelo Qwen3.5-9B de Qwen, adaptada por pgg3 con una modificacion de atencion denominada Delta-Softmax. Su propuesta principal es ofrecer recuperacion de informacion de manera ilimitada con un coste de memoria constante por token (0,0 B/token) entre 4K y 262K tokens de contexto, mediante un mecanismo de borrado selectivo de claves. El modelo se entrega con un runtime Metal personalizado y una cache paginada (`DeltaSoftmaxPagedCache`) que evita el crecimiento habitual de la KV cache.

La relevancia del proyecto reside en el problema que ataca: en modelos de contexto largo convencionales la memoria de atencion crece linealmente con la secuencia, lo que limita el despliegue en equipos de consumo. Esta variante, segun el autor, supera al Qwen3.5-9B de memoria completa en LongBench v2 con 2048 MB de pool (54,87 % frente a 53,28 %) y en una evaluacion de cinco tareas de EvalScope (80,13 % sin tope y 78,86 % a 2048 MB frente a 77,60 %).

El repositorio pesa 9,7 GB, declara 8,99 GiB de pesos y 8,590 bits por peso efectivos, y esta pensado para Macs con 24 GB de RAM unificada o mas. Se distribuye bajo licencia Apache 2.0 y depende de un fork no oficial de `mlx-lm` para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con modificacion Delta-Softmax en la atencion (erasure selectiva de claves y cache paginada de memoria constante) |
| Parametros totales | no disponible (el recuento de parametros del repo figura sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262K tokens (validado en el rango 4K-262K con memoria constante por token) |
| Tipos de cuantizacion | 8-bit affine, `group_size=64`; 120 tensores `erase_kernel` conservados en FP32; existe build de 4 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca MLX, Apple Silicon) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base `Qwen/Qwen3.5-9B` y le introduce Delta-Softmax, una variante de atencion descrita en el articulo arXiv:2612.20844, "Delta-Softmax Attention: Unbounded Recall with Key-Selective Erasure and Constant-Memory Scaling" (Guo, Zhang, Zhang, Song, Lin y Yuan). El mecanismo se apoya en un borrado selectivo de claves mediante capacidad esferica coseno con umbral sobre un pool de memoria fijo y en un kernel Metal SIMDgroup de supervivencia de paginas, de modo que las entradas persistentes no sufren decaimiento semantico por debajo del limite del pool.

La cuantizacion es mixta: el backbone Qwen3.5-9B se cuantiza a 8 bits con cuantizacion afin por grupos de 64, mientras que los 120 tensores del kernel de borrado se mantienen en FP32 (con huella SHA-256 publicada) para no degradar la logica de eliminacion. El autor no documenta en la informacion disponible detalles sobre el corpus de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO; tampoco se indica si el proceso de adaptacion requirio reentrenamiento completo o solo un ajuste de la capa de atencion.

Entre las piezas tecnicas diferenciadoras figuran el `DeltaSoftmaxPagedCache`, un kernel Metal propio (`mx.fast.metal_kernel`) y la serializacion de la cache de prompt entre procesos mediante `mlx_lm.cache_prompt`. Ademas, existe una integracion opcional con `ashhart/HKV` (HorizonKV v0.5.1+) para volcar paginas frias (`B=16`) a NVMe L4 en un area alineada a 4 KiB y recuperarlas con Survival-Time RoPE sin huecos, manteniendo el borrado en RAM sin escrituras a SSD.

## Capacidades

- Generacion de texto conversacional de un solo turno y multi-turno con contexto largo (hasta 262K tokens) sin crecimiento de memoria por token.
- Razonamiento en cadenas largas, con gestion de etiquetas think y recolector de basura en RAM para borradores de razonamiento.
- Recuperacion de informacion persistente: recuperacion literal de tipo passkey y retencion de hechos a lo largo de sesiones extensas.
- Uso de cache de prompt serializada entre procesos, util para reanudar sesiones sin recomputar el prefill.
- Soporte de ejecucion en Apple Silicon mediante MLX y kernel Metal personalizado.
- Integracion opcional con almacenamiento externo NVMe L4 para superar el limite fijo del pool en RAM.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Analisis de documentos extensos en un Mac: procesar contratos, informes o expedientes de cientos de miles de tokens en una maquina con 24 GB de memoria unificada, donde una KV cache convencional no cabria.
- Asistentes con memoria de sesion en local: mantener conversaciones multi-turno con hechos persistentes del usuario gracias a la retencion de claves por debajo del tope del pool y a la serializacion de cache entre procesos.
- Resumen incremental de repositorios y registros: recorrer transcripciones, logs o historiales largos manteniendo memoria acotada durante todo el proceso.
- Recuperacion de tipo passkey en entornos de evaluacion: usar el modelo como referencia para probar sistemas de recuperacion a 128K tokens con presupuestos de memoria fijos.
- Investigacion sobre mecanismos de atencion: reproducir los experimentos del autor comparando Delta-Softmax con StreamingLLM y con atencion de memoria completa bajo los mismos limites de pool.
- Despliegue en dispositivos Apple sin GPU dedicada: servir un modelo de 9B en 8 bits con 103,5 tok/s en un M3 Ultra y 10,37 GB de pico con prompt corto.
- Prototipado de agentes con historial largo en local: aprovechar el volcado opcional a NVMe L4 para mantener hechos frios fuera de la RAM sin perder la recuperacion literal.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden al modulo FP32 de referencia (BF16), no al build MLX de 8 bits, y se midieron con EvalScope 1.15.1 y RULER de 500 prompts.

| Prueba | Qwen3.5-9B-DeltaSoftmax (referencia) | Qwen3.5-9B memoria completa | StreamingLLM |
|---|---|---|---|
| LongBench v2, pool 2048 MB | 54,87 % | 53,28 % | no disponible |
| LongBench v2, sin tope | 55,47 % | no disponible | no disponible |
| LongBench v2, pool 640 MB | 46,92 % | no disponible | 38,77 % |
| EvalScope 5 tareas, sin tope | 80,13 % | no disponible | no disponible |
| EvalScope 5 tareas, pool 2048 MB | 78,86 % | 77,60 % | no disponible |
| RULER NVIDIA 128K, 500 prompts | 68,34 % (pool 640 MB) | no disponible | 28,25 % |
| RULER NVIDIA 128K, pool 2048 MB | 78,99 % | 94,00 % | no disponible |

Otros datos de rendimiento verificados en M3 Ultra con MLX 0.32.5: 103,5 tok/s con prompt corto y pico de 10,37 GB. En el modo con volcado L4 de HorizonKV se reporta un estado de 262K tokens de 689 MB (12,0 veces menor que la referencia) y una diferencia maxima de logits float32 de 0,000000 cuando no hay paginas frias.

## Requisitos de hardware

- RAM unificada: 24 GB o mas en Mac con Apple Silicon; pesos de 8,99 GiB y pico de 10,37 GB con prompt corto.
- GPU recomendadas: chip de Apple Silicon; las pruebas se validaron en un M3 Ultra.
- No cabe en GPU de consumo x86 con CUDA: el formato es MLX y el runtime depende de kernels Metal, por lo que no es ejecutable directamente con llama.cpp, vLLM u Ollama.
- Opciones de despliegue: `mlx-lm` desde el fork `github.com/pgg3/mlx-lm` (rama `feat/delta-softmax-qwen35`), con CLI `mlx_lm.generate`; volcado a NVMe opcional mediante `ashhart/HKV` v0.5.1+ con `horizonkv.attach`.
- Rendimiento medido: 103,5 tok/s en M3 Ultra con prompt corto; no se publican cifras de latencia ni throughput para prompts largos mas alla de los resultados de benchmark descritos.
- Existe una variante cuantizada a 4 bits (`pgg3/Qwen3.5-9B-DeltaSoftmax-MLX-4bit`) para equipos con menos memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria por token | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pgg3/Qwen3.5-9B-DeltaSoftmax-MLX-8bit | 9B (base Qwen3.5-9B, sin verificar) | 262K | 0,0 B/token | Apache 2.0 | Hugging Face, requiere fork de mlx-lm |
| pgg3/Qwen3.5-9B-DeltaSoftmax-MLX-4bit | 9B (base Qwen3.5-9B, sin verificar) | 262K | 0,0 B/token | Apache 2.0 | Hugging Face, requiere fork de mlx-lm |
| pgg3/Qwen3.5-9B-DeltaSoftmax (FP32) | 9B (base Qwen3.5-9B, sin verificar) | 262K | 0,0 B/token | Apache 2.0 | Hugging Face, 130 MB de modulo FP32 |
| Qwen/Qwen3.5-9B | 9B | no disponible | lineal con la secuencia | Apache 2.0 | Hugging Face |

Frente a alternativa de memoria acotada, el autor compara contra StreamingLLM: con un pool de 640 MB, Delta-Softmax obtiene 46,92 % frente a 38,77 % en LongBench v2 y 68,34 % frente a 28,25 % en RULER 128K. No se dispone de datos para otros modelos de 9B de la misma familia ni de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta evaluacion de sesgos ni de seguridad.
- Riesgo de alucinacion: no se publica ninguna medicion; el mecanismo de borrado selectivo puede descartar informacion relevante si el pool se satura con hechos persistentes no eliminables.
- Idiomas: no se especifica la cobertura linguistica; el modelo base es Qwen3.5-9B, pero el autor no declara lista de idiomas.
- Dependencia de software: requiere instalar `mlx-lm` desde un fork mantenido por el autor, lo que implica un riesgo de mantenimiento y de compatibilidad con versiones futuras.
- Compatibilidad: exclusivo de Apple Silicon; no funciona en CUDA, ROCm ni CPU x86 convencional.
- Cuantizacion: los tensores del kernel de borrado se conservan en FP32, por lo que la reduccion de memoria no es uniforme en todo el modelo; los benchmarks publicados se midieron sobre la referencia BF16, no sobre este build de 8 bits.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el uso en produccion hereda las condiciones del modelo base Qwen3.5-9B y de las dependencias (MLX, fork de mlx-lm).
- Volcado a NVMe: la integracion con HorizonKV es experimental (v0.5.1+) y depende de una implementacion de terceros sin garantias de estabilidad.
- El recuento de parametros del repositorio figura sin verificar; no se debe inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pgg3/Qwen3.5-9B-DeltaSoftmax-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modulo FP32 Delta-Softmax: https://huggingface.co/pgg3/Qwen3.5-9B-DeltaSoftmax
- Build MLX de 4 bits: https://huggingface.co/pgg3/Qwen3.5-9B-DeltaSoftmax-MLX-4bit
- Articulo: https://arxiv.org/abs/2612.20844
- Pagina del proyecto: https://papers.guo-ping.com/delta-softmax/
- Repositorio GitHub: https://github.com/pgg3/delta-softmax
- Fork de mlx-lm: https://github.com/pgg3/mlx-lm/tree/feat/delta-softmax-qwen35
- HorizonKV: https://github.com/ashhart/HKV
- Integracion Delta-Softmax en HorizonKV: https://github.com/ashhart/HKV/blob/main/horizonkv/delta_softmax.py
- Incidencia de validacion en M3 Ultra: https://github.com/ashhart/HKV/issues/20
