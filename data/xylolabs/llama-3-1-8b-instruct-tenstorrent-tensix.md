# Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix

## Resumen

Llama-3.1-8B-Instruct-Tenstorrent-Tensix es una exportacion cuantizada de meta-llama/Llama-3.1-8B-Instruct realizada por Xylolabs, empaquetada en formato block-floating-point (BFP) con disposicion de tiles especifica para las NPU Tensix de Tenstorrent (tt-metal, ttnn, tt-forge). El objetivo es ejecutar el modelo de 8.000 millones de parametros de Llama 3.1 Instruct directamente sobre aceleradores Tenstorrent (Wormhole y Blackhole) mediante el runtime tensix-runner, en lugar de GPU convencionales.

El repositorio incluye dos variantes: `bfp4-packed`, de 7,163 GB, que usa `bfloat4_b` en las proyecciones gate/up del MLP y `bfloat8_b` en atencion, MLP down y LM head, con una divergencia KL media de 0,02282; y `bfp8-packed`, de 9,535 GB, que mantiene `bfloat8_b` en atencion y MLP con una KL media de 0,00085. Ambas variantes conservan el resto de tensores en `bf16`.

Es relevante porque demuestra la viabilidad de servir un modelo Instruct de uso comercial sobre hardware no-GPU con precisiones sub-byte nativas del formato BFP de Tenstorrent, con benchmarks medidos en Blackhole p300c (hasta 114,31 tokens/s en decodificacion con 4 chips en TP4) y sin necesidad de GPU NVIDIA o AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), exportado en BFP con tiles Tensix |
| Parametros totales | 8B (modelo base Llama-3.1-8B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Llama 3.1: 128K en el modelo original, no confirmado para esta exportacion) |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (MLP gate/up en bfp4-packed), `bfloat8_b` (atencion, MLP down, LM head), `bf16` (resto) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.1 (Llama 3.1 Community License + Acceptable Use Policy) |
| Formato de pesos | safetensors empaquetados en BFP (carpetas `bfp4-packed/` y `bfp8-packed/`), unpackable a `bf16` |
| Tamano del repositorio | 15,6 GB (ambas variantes) |
| Tamano por variante | 7,163 GB (`bfp4-packed`), 9,535 GB (`bfp8-packed`) |
| Runtime requerido | tensix-runner v0.2.0 o superior |
| Hardware objetivo | Tenstorrent Tensix NPU (Wormhole, Blackhole) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.1-8B-Instruct de Meta: transformer decoder-only denso con atencion por grupos (GQA), capas MLP SwiGLU y LM head atada a embeddings. Las innovaciones de esta exportacion son de cuantizacion y formato, no de arquitectura: Xylolabs aplica un esquema de block floating point (BFP) con precision mixta por capa y empaqueta los tensores en tiles alineados con el layout nativo de los nucleos Tensix, de modo que el hardware ejecuta directamente matrices `bfloat4_b` y `bfloat8_b` sin reconvertir a `bf16` en cada operacion.

El proceso de cuantizacion es GPTQ sobre el modelo base (la organizacion lo publica en el repositorio `tensix-bfp-gptq`), con evaluacion de divergencia KL frente al modelo original sobre 16.056 posiciones (WikiText-2 y Wikipedia en coreano). La variante `bfp8-packed` alcanza una KL media de 0,00085, practicamente indistinguible del modelo en `bf16`; la variante `bfp4-packed` sube a 0,02282 como contrapartida por reducir el tamano de 9,535 GB a 7,163 GB. No hay datos publicados sobre el dataset de calibracion GPTQ ni sobre reentrenamiento posterior.

## Capacidades

- Generacion de texto en modo instruccion, heredada de Llama-3.1-8B-Instruct.
- Razonamiento multi-turno y conversacion con system prompt.
- Generacion de codigo y matematicas a nivel del modelo base de 8B.
- Capacidad multilingue en los ocho idiomas declarados (en, de, fr, it, pt, hi, es, th).
- Inferencia en precision mixta BFP con soporte nativo de `bfloat4_b` y `bfloat8_b` en hardware Tensix.
- Ejecucion trazada de kernels (`--kernels`) para reducir overhead de despacho en tensix-runner.
- Estrategias de paralelismo de tensor: TP2 y TP4 para escalar en varios chips (1c, 2c, 4c).
- No se indica soporte de vision, audio ni tool calling en la informacion proporcionada, aunque el modelo base si soporta function calling en su formato original.

## Casos de uso

- Despliegue en edge/infraestructura Tenstorrent: servir un chat instructivo de 8B en Wormhole o Blackhole sin GPU NVIDIA, aprovechando el consumo medido de 91,2 W con un chip en `bfp4-packed` y 245,8 W con cuatro chips en TP4.
- Razonamiento y asistencia para desarrolladores en entornos marinos o de laboratorio: un 8B Instruct con KL 0,00085 (`bfp8-packed`) es suficiente para autocompletado, explicacion de codigo y generacion de tests, con menor fidelidad al original cuando se usa `bfp4-packed`.
- Atencion al cliente multilingue para mercados europeos e India: los ocho idiomas soportados (de, fr, it, pt, es, hi, th) permiten atender consultas en varios mercados con un mismo modelo y coste energetico bajo.
- Traduccion y resumen documental en entornos con presupuesto electrico reducido: 1,325 J/token con 1 chip en `bfp4-packed` frente a las decenas o cientos de julios por token tipicas de una GPU de datacenter, adecuado para redes de sensores o despliegues remotos.
- Investigacion en cuantizacion sub-byte: el repo es una referencia reproducible de cuantizacion GPTQ en `bfloat4_b`/`bfloat8_b` con metricas KL publicas, util para comparar esquemas de cuantizacion sobre Llama 3.1 8B sin depender de GPU.
- Evaluacion y benchmarking de NPU Tenstorrent: los datos de pp512 y throughput de decodificacion (tg128, d4096) a 1, 2 y 4 chips sirven para planificar capacidad y comparar configuraciones TP.
- Prototipado de aplicaciones LLM on-prem con huella energética reducida: 7,163 GB en `bfp4-packed` cabe en sistemas con almacenamiento limitado y puede ejecutarse en un solo Blackhole p300c.

## Benchmarks y rendimiento

Benchmarks medidos por el autor en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion simple, kernels trazados, ttnn 0.83.0).

| Variante | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Vatio | J/tok |
|---|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 3.689 | 60,67 | 57,86 | 91,2 | 1,325 |
| bfp4-packed | 2 (TP2) | 3.630 | 83,80 | 80,26 | 148,3 | 1,420 |
| bfp4-packed | 4 (TP4) | 8.335 | 114,31 | 102,41 | 245,8 | 2,019 |
| bfp8-packed | 1 | 3.153 | 49,35 | 49,31 | 88,7 | 1,568 |
| bfp8-packed | 2 (TP2) | 3.848 | 77,30 | 66,96 | 150,6 | 1,710 |
| bfp8-packed | 4 (TP4) | 7.035 | 104,48 | 94,34 | 246,9 | 2,242 |

Metricas de calidad frente al modelo base (KL media sobre 16.056 posiciones de WikiText-2 y Wikipedia en coreano): 0,02282 para `bfp4-packed` y 0,00085 para `bfp8-packed`.

No hay tablas de MMLU, HumanEval ni GSM8K publicadas en la informacion proporcionada. El autor remite a BENCHMARKS.md del repositorio para tablas completas.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole o Blackhole). No es un modelo para GPU NVIDIA o AMD sin desempaquetar a `bf16`.
- Huella de memoria: 7,163 GB de pesos en `bfp4-packed` y 9,535 GB en `bfp8-packed`, mas KV cache y buffers de ejecucion.
- Configuracion escalada: 1, 2 (TP2) o 4 chips Tensix (TP4) segun la variante. En Blackhole p300c con TP4 la precision por tensionresulta 31+1/32 en 1c/2c y 32/32 en 4c para `bfp4-packed`.
- Consumo: 88,7 W (bfp8, 1 chip) hasta 246,9 W (bfp8, 4 chips) en el banco de pruebas.
- Runtime: tensix-runner v0.2.0 o superior (descarga y ejecucion con `tensix-runner run`).
- Desempaquetado a `bf16`: `python -m tensix_bfp.packed unpack` desde `XylolabsInc/tensix-bfp-gptq`, para usar con Transformers en CPU/GPU.
- No cabe en GPU de consumo de capacidad equivalente (p. ej. RTX 4090 con 24 GB) en formato nativo BFP; en `bf16` el modelo original ocupa del orden de 16 GB y si cabria en una RTX 4090 o RTX 3090 de 24 GB, pero ese uso requiere el desempacado y no aprovecha Tensix.
- Opciones de despliegue: tensix-runner (nativo), y via `bf16` desempacado, ecosistemas estandar de Transformers/vLLM/llama.cpp/Ollama no verificados en la informacion proporcionada.
- Latencia estimada: con batch 1 y kernels trazados, 60,67 tok/s (bfp4, 1 chip) hasta 114,31 tok/s (bfp4, TP4). Prompt processing pp512 entre 3.153 y 8.335 tok/s segun configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix | 8B | No disponible en la ficha | BFP (`bfloat4_b`/`bfloat8_b`) en Tensix | llama3.1 | Hugging Face, tensix-runner v0.2.0 |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K (segun documentacion del base) | `bf16` en GPU/CPU | llama3.1 | Hugging Face, Transformers, vLLM |
| Llama-3.1-8B-Instruct en GGUF (p. ej. Q4_K_M) | 8B | 128K | Cuantizacion GGUF 4-bit, llama.cpp/Ollama | llama3.1 | Amplia, ecosistema comunitario |
| Llama-3.1-8B-Instruct-AWQ | 8B | 128K | AWQ 4-bit en GPU (vLLM) | llama3.1 | Hugging Face, vLLM |

La diferencia clave frente a las alternativas GGUF, AWQ y el original `bf16` es el hardware objetivo: la version de Xylolabs esta pensada para Tensix y no es directamente portable a GPU o CPU; a cambio ofrece consumo energetico por token medido y verificable en Blackhole. La cuantizacion BFP es similar en espiritu a formatos como MXFP4 o NVFP4, pero especifica de Tenstorrent y no interoperable con kernels de CUDA.

## Limitaciones y advertencias

- Dependencia estricta de tensix-runner v0.2.0 o superior y de chips Tensix (Wormhole/Blackhole); fuera de ese entorno requiere desempacar a `bf16` y se pierden las ventajas de cuantizacion.
- La variante `bfp4-packed` introduce una divergencia KL media de 0,02282, sensiblemente mayor que la de `bfp8-packed` (0,00085); puede degradar tareas de razonamiento largo o generacion de codigo frente al modelo original.
- No hay benchmarks de calidad (MMLU, HumanEval, GSM8K) en la ficha; la evaluacion publica se limita a KL y throughput.
- El benchmark KL se hace sobre 16.056 posiciones de ingles y coreano, mientras que la lista de idiomas incluye ocho lenguas; la fidelidad de cuantizacion en esos otros idiomas no esta medida.
- Riesgo de alucinacion propio del modelo base de 8B: no es apto para tareas criticas de factualidad sin verificacion adicional.
- Licencia Llama 3.1 Community License: restringe usos prohibidos por la Acceptable Use Policy, exige atribucion y tiene umbral de usuarios activos mensuales (700 millones) para licencias comerciales ampliadas en el acuerdo de Meta.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La longitud de contexto efectiva de la exportacion no se documenta en la informacion proporcionada; conviene tratarla como la del base (128K) solo tras verificacion empírica en tensix-runner.
- No se documentan planes de soporte para tool calling ni agentes en la exportacion, aunque el base los soporte en formato Llama 3.1.
- Numero de descargas y likes muy reducido (48 descargas, 1 like): proyecto con poca validacion comunitaria hasta la fecha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
