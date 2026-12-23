# oneiron-dev/Ouro-2.6B-LoopMax-Fast

## Resumen

Ouro-2.6B-LoopMax-Fast es un runtime de inferencia en Triton y CUDA Graphs estáticas, publicado por oneiron-dev, para el modelo base ByteDance/Ouro-2.6B (48 capas físicas iteradas en 4 pasadas recurrentes) combinado con el drafter LoopMax de backbone compartido (haiquanlu/Ouro-2.6B-LoopMax). El repositorio no contiene pesos: el CLI descarga en tiempo de ejecución ambos repositorios Apache-2.0 y construye en memoria de GPU el nivel de cuantización seleccionado. Su objetivo es habilitar decodificación especulativa LoopMax con paridad bit a bit en una única GPU de consumo RTX 4090.

El problema técnico que resuelve es la rotura de paridad numérica entre la decodificación autorregresiva de un token (M=1) y la verificación en bloque de varios tokens (M=16..128), causada por el orden variable de reducción en los kernels cuBLAS estándar. El runtime impone invarianza por filas en todas las proyecciones lineales, la atención y el argmax fundido del LM head, todo dentro de CUDA Graphs estáticas, lo que permite verificar las cuatro pasadas recurrentes a la vez sin divergencias de token.

Con 2.6B parámetros, contexto no especificado en la información disponible y licencia Apache-2.0, el resultado declarado es de hasta 910,07 tok/s de decodificación en W4A16 con 4,89 GiB de VRAM pico, frente a 41,76 tok/s del mismo modelo en BF16 autorregresivo (21,79x en tok/s de decodificación) y 48/48 de paridad exacta en 48 prompts retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer iterado (looped transformer): 48 capas físicas repetidas en 4 pasadas recurrentes; decodificación especulativa LoopMax con drafter de backbone compartido |
| Parametros totales | 2.6B (modelo base ByteDance/Ouro-2.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, FP8 (Ada, row-invariant), W4A16 simétrico G128 con LM head G64 asimétrico, W4A16 con drafter FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No hay pesos en el repositorio: runtime de código que descarga ByteDance/Ouro-2.6B y haiquanlu/Ouro-2.6B-LoopMax y cuantiza en memoria de GPU |

## Arquitectura y entrenamiento

El modelo base es un transformer iterado de 2.6B parámetros: 48 capas físicas que se aplican cuatro veces en pasadas recurrentes, lo que reduce el número de parámetros almacenados frente a un transformer de profundidad equivalente. Sobre esa base, LoopMax añade un drafter de backbone compartido que propone bloques de 16 tokens y los extiende en bloques consecutivos mientras coincide la primera pasada superficial, verificando después las cuatro pasadas recurrentes de forma conjunta.

La innovación del runtime es de ingeniería numérica, no de entrenamiento. Incluye: GEMM Triton con plan fijo (BLOCK_N, SPLIT_K) independiente del tamaño de batch M, con diferencia máxima absoluta de 0,0 entre M=1, 16, 32 y 64 en los cuatro niveles de precisión; desempaquetado INT4 mediante truco de bits BF16 0x4300 en Ada con pipeline de 3 etapas y acumulador único (718,3 GB/s en proyecciones INT4-G128 simétricas, 728,2 GB/s en LM head INT4-G64 asimétrico, 769,4 GB/s en MLP SwiGLU fundido); atención por bloques Split-KV8 bit-exacta (0,0 de diferencia máxima entre M=1, 16 y 32; coseno 0,9999978 frente a referencia FP32); y argmax fundido e invariante por filas en el LM head (34,02 us en M=16 para INT4-G64 asimétrico frente a 214,78 us en BF16). No se dispone de datos sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto autorregresiva y verificación especulativa en bloque con el drafter LoopMax.
- Razonamiento y matemáticas: los prompts de evaluación incluyen GSM8K (32 ejemplos) y ARC-Challenge (16 ejemplos), con precisión retenida de 21/32 en GSM8K y 11/16 en ARC en el nivel W4A16.
- Paridad exacta token a token entre decodificación especulativa y autorregresiva en los cuatro niveles (48/48 en todos).
- Ejecución dentro de CUDA Graphs estáticas, apta para bucles de inferencia de baja latencia.
- Decodificación greedy con batch size 1 como configuración evaluada.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de pensamiento en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Servicio de generación de texto de baja latencia en una sola GPU de consumo: el nivel W4A16 alcanza 910,07 tok/s de decodificación con 4,89 GiB de VRAM pico en una RTX 4090, adecuado para prototipos y despliegues de un solo inquilino donde no hay presupuesto de centro de datos.
- Evaluación reproducible de decodificación especulativa: la invarianza por filas garantiza 0,0 de diferencia máxima entre M=1 y M=16..64, lo que permite comparar configuraciones de drafter sin ruido numérico de kernels.
- Investigación sobre transformers iterados: el runtime ejecuta las cuatro pasadas recurrentes de las 48 capas físicas con verificación conjunta, útil para estudiar el equilibrio entre profundidad efectiva y coste de memoria.
- Benchmarking de cuantización en Ada: los cuatro niveles (BF16, FP8, W4A16 y W4A16+FP8 drafter) permiten medir el compromiso entre precisión retenida (31/48 o 32/48) y rendimiento (344 a 910 tok/s) sobre los mismos 48 prompts.
- Integración en pipelines de generación con requisitos de determinismo: la paridad exacta frente a la decodificación autorregresiva del mismo nivel hace que el resultado sea reproducible bit a bit, condición necesaria para tests de regresión de modelos.
- Despliegue en estaciones de trabajo con una única RTX 4090: el nivel BF16 requiere 9,52 GiB de VRAM pico y el nivel W4A16 4,89 GiB, ambos por debajo de los 24 GB de la tarjeta, lo que permite ejecutar el modelo completo sin offloading a CPU.

## Benchmarks y rendimiento

Resultados de la ejecución `LP-103b-ouro26b-loopmax-v3-release` en una RTX 4090 (PyTorch 2.14.1+cu130), 48 prompts retenidos (32 GSM8K test + 16 ARC-Challenge test), hasta 384 tokens generados por prompt, batch size 1, decodificación greedy:

| Nivel | Decode tok/s | E2E tok/s | Aceleración vs AR del nivel | Mean tau | Paridad exacta | Precisión retenida | VRAM pico |
|---|---|---|---|---|---|---|---|
| w4a16_sym_g64head (k=15) | 910,07 | 809,93 | 8,1071x vs W4A16 AR (112,26 tok/s); 21,7945x vs BF16 AR (41,76 tok/s) | 12,451 | 48/48 | 32/48 (21/32 GSM8K, 11/16 ARC) | 4,89 GiB |
| w4a16_sym_g64head_fp8draft (k=14) | 897,92 | 800,87 | 8,0157x vs AR del nivel (112,02 tok/s); 21,5037x vs BF16 AR | 13,356 | 48/48 | 32/48 | 5,27 GiB |
| fp8 (k=15) | 571,69 | 482,16 | 8,0177x vs FP8 AR (71,30 tok/s); 13,6910x vs BF16 AR | 11,814 | 48/48 | 31/48 (18/32 GSM8K, 13/16 ARC) | 6,44 GiB |
| bf16 (k=14) | 343,99 | 299,88 | 8,2379x vs BF16 AR (41,76 tok/s) | 12,502 | 48/48 | 31/48 (18/32 GSM8K, 13/16 ARC) | 9,52 GiB |

Cada nivel ganador ejecutó dos rondas cronometradas consecutivas con una dispersión entre rondas inferior o igual al 0,05 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 4,89 GiB (W4A16), 5,27 GiB (W4A16 + drafter FP8), 6,44 GiB (FP8), 9,52 GiB (BF16), medidos como pico en RTX 4090 con batch size 1.
- GPU objetivo: NVIDIA RTX 4090 (Ada, sm_89); los planes de kernel están ajustados específicamente a sm_89.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con margen amplio en los cuatro niveles; no se documenta compatibilidad con otras tarjetas.
- Opciones de despliegue: runtime propio en Triton con CUDA Graphs estáticas y CLI que descarga los pesos y cuantiza en memoria; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 910,07 tok/s de decodificación y 809,93 tok/s extremo a extremo en el nivel más rápido; 343,99 y 299,88 tok/s en BF16.
- Kernels medidos: proyecciones INT4-G128 simétricas a 718,3 GB/s (8,28 us), LM head INT4-G64 asimétrico a 728,2 GB/s (8,91 us), MLP SwiGLU fundido a 769,4 GB/s (15,46 us), atención Split-KV8 a 4,13 us (M=1) y 4,90 us (M=16), argmax del LM head a 34,02 us (M=16, INT4-G64).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouro-2.6B-LoopMax-Fast (este runtime) | 2,6B | No disponible | 910,07 tok/s decode en RTX 4090 (W4A16) | Apache-2.0 | Runtime de código en Hugging Face; pesos descargados en ejecución |
| ByteDance/Ouro-2.6B | 2,6B | No disponible | 41,76 tok/s decode en BF16 AR en RTX 4090 (referencia del propio runtime) | Apache-2.0 | Pesos en Hugging Face |
| haiquanlu/Ouro-2.6B-LoopMax | 2,6B | No disponible | No disponible | Apache-2.0 | Pesos en Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: requiere descargar ByteDance/Ouro-2.6B y haiquanlu/Ouro-2.6B-LoopMax en tiempo de ejecución y cuantizar en memoria de GPU, lo que implica dependencia de revisiones concretas de ambos repositorios.
- Los planes de kernel están ajustados a Ada sm_89 (RTX 4090); no se documenta funcionamiento en otras arquitecturas de GPU.
- Todos los resultados son con batch size 1 y decodificación greedy; no se documenta rendimiento con batch mayor ni con muestreo.
- La precisión retenida es limitada: 32/48 en los niveles W4A16 y 31/48 en FP8 y BF16 sobre 48 prompts (GSM8K y ARC-Challenge), lo que indica una tasa de acierto del 64,6-66,7 % en esas tareas.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- La licencia Apache-2.0 permite uso comercial, pero se aplica al runtime; los modelos base deben cumplir su propia licencia Apache-2.0.
- El número de descargas y likes del repositorio es 0, lo que indica ausencia de validación comunitaria independiente.
- Las cifras de rendimiento provienen de una única ejecución declarada por el autor; no se han replicado de forma independiente.

## Enlaces

- Repositorio del modelo: https://huggingface.co/oneiron-dev/Ouro-2.6B-LoopMax-Fast
- Modelo base: https://huggingface.co/ByteDance/Ouro-2.6B
- Drafter LoopMax: https://huggingface.co/haiquanlu/Ouro-2.6B-LoopMax
- Repositorio LoopMax en GitHub: https://github.com/haiquanlu/LoopMax
- Paper LoopMax: https://arxiv.org/abs/2612.11533
