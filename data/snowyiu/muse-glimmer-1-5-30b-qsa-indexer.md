# Snowyiu/Muse-Glimmer-1.5-30B-QSA-Indexer

## Resumen

Muse Glimmer 1.5 30B QSA Indexer es un sidecar de indexación dispersa (sparse attention) publicado por el usuario Snowyiu para el modelo base meta-models/Muse-Glimmer-1.5-30B. Se trata de un micro-bloque de 55,4 millones de parámetros que implementa un Lightning Indexer basado en Qwen Sparse Attention (QSA), pensado para acoplarse externamente a llama.cpp mediante el flag `--qsa-indexer` y activar ventanas de contexto de 1M a 1,5M tokens en una única GPU de consumo de 24 GB.

El sidecar cubre las 13 capas globales NoPE del backbone de 52 capas y enruta la atención sobre micro-bloques de 4 tokens con un presupuesto por defecto de 512 bloques (2.048 tokens activos). Su ventaja operativa es que un único fichero GGUF de 56 MiB funciona con cualquier cuantización del modelo base (IQ3_S, IQ4_XS, Q4_K_M, Q6_K, Q8_0), sin recuantizar ni modificar los pesos del backbone de 30B.

Es relevante ahora porque propone una vía práctica para contexto ultralargo en hardware de gama alta de consumo, reduciendo el KV cache en VRAM alrededor de un 71% frente a atención densa y manteniendo una fidelidad de distribución medida con KLD medio de 0,0304 en la cola de 128K y 0,0529 en la de 256K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sidecar de sparse attention QSA (Lightning Indexer) sobre transformer denso con capas locales sliding-window y capas globales NoPE; MQA con 4 cabezas Q y 1 cabeza K compartida, head_dim 128 |
| Parametros totales | 55.381.248 (sidecar); backbone 30B (parametros exactos del backbone: no disponible) |
| Parametros activos | No aplica (no es MoE); presupuesto de enrutado top_k = 512 bloques = 2.048 tokens activos, con 4 bloques sink y 16 bloques de ventana local obligatorios |
| Longitud de contexto | Hasta 1,0M–1,5M tokens segun el autor (con IQ3_S + DFlash-2 + mmproj en RTX 3090 de 24 GB y 128 GB DDR4); contexto nativo del backbone: no disponible |
| Tipos de cuantizacion | Sidecar en Q8_0 (proyecciones) y F16, con LayerNorm siempre en F32; pesos crudos en BF16 SafeTensors; compatible con cualquier cuantizacion del base GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (q8_0 y f16), SafeTensors (BF16), configuracion JSON y parche unificado para llama.cpp |

## Arquitectura y entrenamiento

El backbone Muse Glimmer 1.5 (30B) tiene 52 capas de transformer divididas en 39 capas locales con sliding window de 2048 tokens y RoPE theta 500.000, y 13 capas globales NoPE (capas 3, 7, 11, 15, 19, 23, 27, 31, 35, 39, 43, 47 y 51) con layer_rope_theta 0. El sidecar QSA se acopla exclusivamente a esas 13 capas globales: al no aplicar rotacion posicional a las claves, el autor agrupa tokens en micro-bloques de 4 mediante mean-pooling tras un RMSNorm previo al pooling, evitando distorsion por RoPE. El indexador usa 4 cabezas Q y una unica cabeza K compartida (MQA) con head_dim 128, y puntua mediante producto escalar con ReLU puro, con pesos dinamicos de cabeza desactivados.

El entrenamiento del sidecar consta de 240 pasos, con telemetria completa incluida en `train_history.json` (kl_loss, recall_at_k, recall_long_range, lr). Se empleó una base de codigo C++ real y no repetitiva de 2,93 MB con 101 cabeceras `.h`/`.hpp` delante y 57 ficheros `.cpp`, de modo que los tokens de cola referencian declaraciones situadas entre 120K y 250K tokens antes. El autor reporta evaluacion en los checkpoints de paso 80 y paso 240, con la release final (paso 240) como version recomendada. No se especifica el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO para el backbone.

## Capacidades

- Generacion de texto autoregresiva sobre el backbone de 30B, con el sidecar actuando como acelerador de contexto largo.
- Atencion dispersa con enrutado incremental: 512 bloques por defecto (2.048 tokens activos) sobre un maximo de 1,5M tokens de contexto.
- Compatibilidad con decodificacion especulativa DFlash-2 (el autor reporta 52,3 t/s a 145K tokens con DFlash-2 activado).
- Compatibilidad simultanea con vision via `mmproj` (2,0 GiB) en el mismo dispositivo.
- Agnosti­co a la cuantizacion del base: un mismo fichero de 56 MiB sirve para IQ3_S, IQ4_XS, Q4_K_M, Q6_K y Q8_0.
- Integracion con llama.cpp mediante `GGML_OP_LIGHTNING_INDEXER` y `--kv-offload-dir` (offload de KV a `/dev/shm`).
- Capacidades multilingues: no disponibles (idiomas no declarados en la ficha).
- Tool calling, function calling y comportamiento de agente: no disponibles en la informacion proporcionada (dependen del backbone, no del sidecar).

## Casos de uso

- Analisis de repositorios de codigo completos: con 1,0M–1,5M tokens de contexto, el modelo puede cargar una base de C++ o de otro lenguaje entera y responder sobre simbolos declarados cientos de miles de tokens antes, algo que la atencion densa en 24 GB no permite (topa en 512K segun el autor).
- Migracion y refactorizacion de proyectos grandes: el indexador mantiene recall sobre referencias cruzadas entre cabeceras y ficheros de implementacion, util para tareas de renombrado, deteccion de APIs obsoletas o generacion de parches sobre ficheros dispersos en el arbol.
- Inferencia local en estacion de trabajo de un solo usuario: el sidecar permite ejecutar el modelo 30B en una RTX 3090 de 24 GB con el KV cache parcialmente en DDR4 via `/dev/shm`, con lo que se evita el coste de alquiler de GPU de 80 GB.
- Evaluacion comparativa de medicion de fidelidad: la release incluye `train_history.json` con metricas de KLD, recall_at_k y recall_long_range, util para investigadores que quieran reproducir o continuar la destilacion del indexador.
- Investigacion sobre sparse attention: el archivo `qsa_indexer.safetensors` en BF16 y el parche de 10 ficheros contra llama.cpp permiten experimentar con geometrias de micro-bloque, presupuestos top_k o politicas de bloques obligatorios.
- Asistentes con memoria documental extendida: el regimen de 98,4%–99,2% de dispersión permite mantener una ventana de trabajo de 128K–256K tokens con overhead de perplejidad de solo +1,25% y +2,24% respectivamente, adecuado para bases de conocimiento tecnicas de gran tamano en local.

## Benchmarks y rendimiento

Sistema de prueba declarado: RTX 3090 (24.176 MiB, CUDA 12.8 sm_86), Ryzen 5 5600X, 128 GB DDR4 (63 GiB en `/dev/shm`), base `Muse-Glimmer-1.5-30B-Uncensored-IQ3_S.gguf` con `-fa on -ctk q8_0 -ctv q8_0 -ngl 99`.

| Contexto | Checkpoint | Dispersión | PPL (Dense -> QSA) | Ratio PPL | Corr. log-PPL | KLD medio | KLD mediano | Mismo token top | Tiempo de pase |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Cola 128K | Paso 80 (sin codigo) | 98,4% (1 de 64) | 2,147 -> 2,220 | 1,0338x | 97,11% | 0,0515 | 0,00149 | 94,52% | 116,2s -> 113,4s |
| Cola 128K | Paso 240 (release) | 98,4% (1 de 64) | 2,147 -> 2,174 | 1,0125x | 98,24% | 0,0304 | 0,00091 | 95,98% | 115,8s -> 112,0s |
| Cola 256K | Paso 80 (sin codigo) | 99,2% (1 de 128) | 1,906 -> 2,070 | 1,0861x | 91,75% | 0,1141 | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |
| Cola 256K | Paso 240 (release) | 99,2% (1 de 128) | no disponible en el extracto | no disponible | no disponible | 0,0529 | 0,00083 | 95,51% | no disponible en el extracto |

Throughput y memoria reportados por el autor en RTX 3090:

| Escenario | VRAM KV | Prefill | Decode |
|---|---:|---:|---:|
| 145K tokens llenos, QSA + /dev/shm | 332 MiB | 1.137 t/s | 26,2 t/s |
| 145K tokens llenos, Dense todo en VRAM | 1.160 MiB | 1.127 t/s | 25,0 t/s |
| 145K tokens llenos, QSA + DFlash-2 | no disponible | no disponible | 52,3 t/s |
| 1,0M tokens, QSA + IQ3_S + DFlash-2 + mmproj | 1.438 MiB libres | no disponible | no disponible |
| 1,5M tokens, QSA + IQ3_S + DFlash-2 + mmproj | 324 MiB libres | no disponible | 51,1 t/s |

A 256K de prefill, el autor reporta que QSA + /dev/shm es entre un 5,8% y un 8,7% mas rapido que la atencion densa completamente en VRAM.

## Requisitos de hardware

- VRAM del sidecar: 56,13 MiB en Q8_0 (recomendado) o 105,64 MiB en F16; LayerNorm en F32 en ambos casos.
- VRAM del conjunto en el escenario de referencia: IQ3_S (11,4 GiB) + DFlash-2 (1,5 GiB) + mmproj Vision (2,0 GiB), mas KV cache reducido (332 MiB a 145K tokens frente a 1.160 MiB en denso).
- GPU objetiva del autor: RTX 3090 de 24 GB con 128 GB de DDR4 como apoyo para `/dev/shm`; GPU de 80 GB (A100, H100) no estan evaluadas en la documentacion.
- Cabe en GPU de consumo: si, en RTX 3090; el autor menciona el franja de 24 GB como objetivo, pero no publica pruebas en otras tarjetas (RTX 4090, 4080, 5090: no disponible).
- Motor de despliegue: llama.cpp (ggml-org) con el parche de 10 ficheros contra el commit 43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100, `GGML_OP_LIGHTNING_INDEXER` y `--kv-offload-dir`.
- Otras opciones de despliegue (vLLM, TGI, Ollama): no disponibles; el sidecar solo se distribuye para llama.cpp.
- Latencia y throughput: 26,2 t/s de decode a 145K tokens con QSA + /dev/shm (52,3 t/s con DFlash-2) y 51,1 t/s a 1,5M tokens; prefill de 1.137 t/s a 145K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mecanismo de contexto largo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B + QSA Indexer (esta ficha) | 55,4M sidecar + backbone 30B | Hasta 1,5M tokens | Sparse attention QSA con Lightning Indexer y bloques NoPE | Apache-2.0 | GGUF y SafeTensors en Hugging Face, parche para llama.cpp |
| Muse Glimmer 1.5 30B denso (sin sidecar) | 30B | 512K en 24 GB segun el autor | Atencion densa con sliding window de 2048 y 13 capas globales | no disponible | Modelo base referenciado como meta-models/Muse-Glimmer-1.5-30B |
| Otros modelos de 30B con contexto largo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks comparativos frente a otros modelos de la misma categoria; los unicos datos son la comparacion interna entre modo denso y modo QSA.

## Limitaciones y advertencias

- El sidecar solo es valido para la arquitectura de Muse Glimmer 1.5 30B: la geometria de 13 capas globales NoPE y hidden size 6656 es especifica del backbone.
- El parche de llama.cpp esta fijado al commit 43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100; cambios posteriores en `GGML_OP_LIGHTNING_INDEXER` pueden romper la compatibilidad.
- El soporte depende del offload de KV a `/dev/shm` (memoria RAM compartida): sin 63 GiB de DDR4 disponibles, el escenario de 1M–1,5M tokens no es replicable en un equipo con menos memoria.
- Los benchmarks de calidad son de un unico dominio (codigo C++, 2,93 MB) y de un unico checkpoint; no hay datos de prosa, multilenguaje ni dialogos.
- La dispersión de 1 de 64 a 1 de 128 implica que la mayoria del contexto no se atiende: tareas con dependencias globales finas (recuperacion de un dato exacto en una posicion arbitraria) pueden degradarse sin que la PPL lo refleje.
- Las cabeceras de 128K y 256K reportadas muestran un KLD medio de 0,0304 y 0,0529; aunque son bajos, implican colas con desviacion no despreciable (KLD p99 de 0,356 en 128K).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no existe validacion comunitaria ni test independiente.
- Licencia Apache-2.0 en el sidecar, pero la licencia y las restricciones del backbone base no se detallan en esta ficha; habria que verificar la licencia de meta-models/Muse-Glimmer-1.5-30B antes de uso comercial.
- El nombre del fichero base usado en los benchmarks incluye la etiqueta Uncensored; el efecto de esa variante sobre el sidecar no esta documentado.
- Idiomas soportados no declarados: el comportamiento multilenguaje no esta verificado.
- Riesgo de alucinacion: no evaluado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Snowyiu/Muse-Glimmer-1.5-30B-QSA-Indexer
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- llama.cpp (ggml-org): https://github.com/ggml-org/llama.cpp
- Commit de referencia del parche: 43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100 (https://github.com/ggml-org/llama.cpp/commit/43f93ee8f1614e5d9b8af3ffa3be8af5c21d8100)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
