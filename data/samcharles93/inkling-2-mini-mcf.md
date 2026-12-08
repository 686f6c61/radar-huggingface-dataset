# samcharles93/Inkling-2-Mini-MCF

## Resumen

Inkling-2-Mini-MCF es una distribucion cuantizada del modelo multimodal `thinkingmachines/Inkling-2-Mini`, publicada por el desarrollador independiente samcharles93. No se trata de un modelo nuevo, sino de una conversion de los pesos originales al formato propietario Model Container Format (MCF) v1.4, disenado para el motor de inferencia Mantle del mismo autor. El modelo base es un transformer con arquitectura de mezcla de expertos (MoE), disenado para tareas conversacionales de imagen-texto a texto, e incluye mecanismos de bucle recursivo (`inkling2_loop`) y prediccion multi-token (MTP).

La relevancia de esta publicacion es practica: el modelo original ocupa 18,80 GiB y requiere hardware relativamente exigente, mientras que estas variantes cuantizadas reducen el peso a 16,06 GiB o 13,62 GiB, permitiendo su ejecucion en una GPU de consumo (RTX 3060 de 12 GiB) con los expertos MoE transmitidos desde la RAM del host. Se ofrecen dos variantes con distinto equilibrio entre fidelidad y tamano: `nvfp4-nq4-q8` (casi sin perdida) y `nvfp4-tq64-q8` (mas compacta, orientada a presupuestos de 16 GiB de RAM).

La ficha se centra en los datos verificables de la model card: especificaciones de cuantizacion, metricas de calidad KL frente al contenedor sin cuantizar y rendimiento medido en una configuracion concreta. Los detalles del modelo base (parametros totales, contexto, idiomas) no se detallan en la informacion disponible y se marcan como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle recursivo (`inkling2_loop`), prediccion multi-token (MTP) y torre visual |
| Parametros totales | no disponible (repo de 17,2 GB; el contenedor `nvfp4-nq4-q8` pesa 17.238.979.176 bytes) |
| Parametros activos | no disponible (expertos en capas L0-5, L6-17 con 3x bucle y L20-23) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `nvfp4`, `nq4-32`, `tq-64`, `q8`, `bf16`, `f32` (segun tensor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | MCF v1.4 (`aligned64`) con manifiestos `integrity.v1` BLAKE3 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con una estructura de capas poco convencional: expertos en las capas L0-5, un bloque central L6-17 que se ejecuta tres veces en bucle (de ahi la etiqueta `inkling2_loop`) y expertos en L20-23. Incorpora ademas atencion densa de texto, torre visual para entrada de imagenes, prediccion multi-token (`mtp`) y varios tensores de control como `attn_res`, `middle_cycle_cross_pass_*`, controladores de bucle, pesos y sesgos de compuerta MoE, `attn_sink_proj`, escalas de recorte L2 (`q_l2_clip.scale`, `rel_l2_clip.scale`) y `rel_logits_proj`.

Sobre el entrenamiento del modelo base no se aporta informacion en la model card: no se detallan el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es el proceso de cuantizacion: los 977 tensores no expertos (control, enrutamiento y multimodales) se conservan en su precision original `f32`/`bf16`, mientras que los tensores de expertos y de atencion densa se cuantizan. La variante `nvfp4-nq4-q8` mantiene `nvfp4` en L0-5 y L6-17, aplica `nq4-32` en L20-23 y `q8` en atencion densa y unembed; la variante `nvfp4-tq64-q8` sustituye los expertos de L0-5 por `tq-64` para reducir tamano. Ambas incluyen manifiestos de integridad BLAKE3 verificables con `mantle verify`.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `image-text-to-text`).
- Comprension de imagenes combinada con texto, gracias a la torre visual incluida en los tensores conservados en `bf16`.
- Razonamiento iterativo mediante el bloque central con 3x bucle, que reutiliza computo en lugar de anadir capas.
- Prediccion multi-token (MTP) para acelerar la decodificacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales: modo thinking, audio u otras no documentadas en la informacion disponible.

## Casos de uso

- Asistente conversacional con imagenes en local: el modelo acepta entradas de imagen y texto, por lo que puede usarse para describir capturas, responder preguntas sobre diagramas o extraer informacion de documentos escaneados en un equipo con GPU de consumo.
- Despliegue en estaciones de trabajo con 12 GiB de VRAM: la variante `nvfp4-tq64-q8` (13,62 GiB en disco, 10,39 GiB de expertos en RAM) permite ejecutar el modelo en una RTX 3060 manteniendo la atencion densa y la cache KV en VRAM, util para prototipos y demos internas.
- Entornos con RAM limitada (16 GiB): la variante `tq-64` ahorra 2,44 GiB frente a la `nq4-32`, lo que la hace adecuada para portatiles o mini-PC con 16 GiB de RAM y GPU dedicada.
- Evaluacion de calidad de cuantizacion: los manifiestos y el comando `mantle compare` permiten reproducir las metricas KL y de acuerdo top-1, util para equipos que investigan tecnicas de cuantizacion de MoE.
- Generacion de codigo asistida: la model card incluye un ejemplo de inferencia con la peticion "Write an iterative binary search in Rust", lo que indica uso previsto para tareas de programacion, aunque sin benchmarks publicados que lo respalden.
- Verificacion de integridad en pipelines: cada contenedor incluye un manifiesto `integrity.v1` con hash BLAKE3 raiz, lo que permite validar la descarga antes de desplegar en produccion con `mantle verify --require-integrity`.
- Servicio de inferencia con streaming de expertos: el diseno de Mantle (tronco denso en VRAM, expertos MoE desde RAM) sirve como referencia para montar servicios de bajo coste con GPUs de gama media.

## Benchmarks y rendimiento

Calidad medida con `mantle compare` frente al contenedor sin cuantizar (referencia PPL 5,3705) sobre 511 posiciones de texto tecnico reservado:

| Variante | KL media | KL mediana | KL p99 | KL max | Acuerdo top-1 | PPL del modelo |
|---|---:|---:|---:|---:|---:|---:|
| `nvfp4-nq4-q8` | 0,00453 | 0,00171 | 0,03866 | 0,11888 | 97,06% | 5,3661 |
| `nvfp4-tq64-q8` | 0,09127 | 0,02945 | 1,03965 | 3,00012 | 87,08% | 5,8461 |

Rendimiento medido con `mantle benchmark --backend cuda --cache-type q8 --warmup 1 --runs 2 -n 64` en una NVIDIA RTX 3060 12 GiB con Intel Core i7-6700K (8 hilos, AVX2):

| Variante | Tamano | Prompt corto | Prompt largo (~260 tok) | Decodificacion (corto / largo) | RSS host (corto / largo) | VRAM | Carga |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline nativo | 18,80 GiB | 14,3 tok/s | 19,3 tok/s | 5,84 / 6,58 tok/s | 15,47 / 16,13 GiB | 3,38 GiB | 15,98 s |
| `nvfp4-nq4-q8` | 16,06 GiB | 17,9 tok/s | 22,0 tok/s | 8,06 / 7,98 tok/s | 13,18 / 14,55 GiB | 2,54 GiB | 1,13 s |
| `nvfp4-tq64-q8` | 13,62 GiB | 18,3 tok/s | 23,3 tok/s | 8,20 / 8,23 tok/s | 11,26 / 12,48 GiB | 2,54 GiB | 1,10-1,29 s |

Desglose de VRAM en ambas variantes cuantizadas: 2,09 GiB de pesos en GPU, 162 MiB de cache KV q8 y 12,83 GiB (`nvfp4-nq4-q8`) o 10,39 GiB (`nvfp4-tq64-q8`) de expertos MoE residentes en RAM del host.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2,54 GiB para ambas variantes cuantizadas (2,09 GiB de pesos + 162 MiB de cache KV q8); el baseline nativo requiere 3,38 GiB.
- RAM del host: 13,18-14,55 GiB para `nvfp4-nq4-q8` y 11,26-12,48 GiB para `nvfp4-tq64-q8`, donde residen los expertos MoE.
- GPU recomendadas: NVIDIA RTX 3060 12 GiB (configuracion medida); cualquier GPU CUDA con al menos 3 GiB de VRAM libre y suficiente RAM de sistema deberia poder ejecutar las variantes cuantizadas, aunque no se han publicado medidas en otras GPU.
- Cabe en GPU de consumo: si, en la RTX 3060 12 GiB probada; no se documentan pruebas en otras tarjetas (RTX 4090, A100, H100).
- Opciones de despliegue: exclusivamente Mantle (motor del autor), con backend `cuda` o `auto`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion de 8,06-8,23 tok/s y prefill de 17,9-23,3 tok/s en la configuracion medida; carga del contenedor en 1,10-1,29 s frente a 15,98 s del baseline nativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-MCF (`nvfp4-nq4-q8`) | no disponible | no disponible | Apache 2.0 | MCF v1.4 | Hugging Face, requiere Mantle |
| Inkling-2-Mini-MCF (`nvfp4-tq64-q8`) | no disponible | no disponible | Apache 2.0 | MCF v1.4 | Hugging Face, requiere Mantle |
| Inkling-2-Mini (base, sin cuantizar) | no disponible | no disponible | Apache 2.0 | MCF (nativo NVFP4/MXFP8/BF16) | Hugging Face (thinkingmachines) |

No se dispone de datos sobre modelos alternativos de la misma categoria en la informacion proporcionada; la comparativa se limita a las variantes del propio modelo y su version sin cuantizar.

## Limitaciones y advertencias

- Dependencia de un motor propietario: los contenedores MCF solo se ejecutan con Mantle; no son compatibles con llama.cpp, vLLM, Ollama ni TGI, lo que limita la portabilidad.
- La variante `nvfp4-tq64-q8` degrada la calidad de forma notable: 87,08% de acuerdo top-1 y PPL 5,8461 frente a 5,3705 de referencia; la `nvfp4-nq4-q8` es casi sin perdida (97,06% de acuerdo top-1).
- Las metricas de calidad se midieron sobre solo 511 posiciones de texto tecnico reservado; no cubren dominios como codigo, matematicas o multimodal, por lo que la generalizacion es incierta.
- El rendimiento se midio en una unica configuracion (RTX 3060 12 GiB + i7-6700K); no hay datos en GPU de gama alta ni en otros backends.
- El modelo base no documenta sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma en la informacion disponible.
- Uso comercial permitido por la licencia Apache 2.0, pero sujeta a la Model Acceptable Use Policy del modelo base de thinkingmachines.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y su fecha de creacion es posterior a la de esta ficha; conviene verificar la integridad con `mantle verify --require-integrity` antes de usarlo en produccion.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan comparar el modelo con alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/samcharles93/Inkling-2-Mini-MCF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor Mantle: https://github.com/samcharles93/mantle
- Especificacion del formato MCF: https://github.com/samcharles93/mantle/blob/main/model-container-file.md
- Politica de uso aceptable del modelo base: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
