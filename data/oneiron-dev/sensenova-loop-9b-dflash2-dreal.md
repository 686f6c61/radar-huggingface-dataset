# oneiron-dev/SenseNova-Loop-9B-DFlash2-DREAL

## Resumen

SenseNova-Loop-9B-DFlash2-DREAL es un paquete de pesos de borrador (drafter) para decodificacion especulativa y un runtime de inferencia en Triton y CUDA Graphs, publicado por oneiron-dev sobre el modelo base sensenova/SenseNova-Loop-9B-DFlash2. Su proposito es acelerar la generacion en una unica GPU de consumo (RTX 4090) manteniendo la disposicion de servicio exacta del modelo DFlash2 original, con 81 claves en un unico `model.safetensors` de 2,0 GB.

El modelo base pertenece a la familia SenseNova-Loop, con arquitectura de transformers con bucles (looped transformers) y capas de atencion lineal Gated DeltaNet combinadas con 8 capas de atencion completa. El repo incorpora un drafter D-REAL entrenado con aceptacion esperada on-policy y regularizacion TVP con annealing, junto con kernels Triton propios (WY chunked Gated DeltaNet, W4A16-K32, FP8) y un grafo CUDA unico que fusiona drafting, verificacion, proyeccion de contexto y rollback perezoso.

Su relevancia practica es el rendimiento medido: hasta 318,32 tok/s en una RTX 4090 con 8,08 GiB de VRAM en la variante Hybrid W4A16 All-Head, frente a 32,99 tok/s del modelo nativo en BF16 (8,73x). El repositorio tiene 75 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto de investigacion reciente y poco adoptado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped) y atencion lineal Gated DeltaNet; 8 capas de atencion completa fisicas; drafter de decodificacion especulativa DFlash2 |
| Parametros totales | 967.264.768 segun metadatos del Hub (el nombre del modelo indica 9B, discrepancia no aclarada en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP8, Hybrid W4A16+FP8, Hybrid W4A16 All-Head (INT4-G128 W4A16-K32), INT4 W4A16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un unico `model.safetensors` con 81 claves) |

## Arquitectura y entrenamiento

El modelo base es un transformer con bucles que alterna capas de atencion lineal Gated DeltaNet con 8 capas de atencion completa fisicas. Sobre esa base se anade un drafter especulativo DFlash2 post-entrenado con D-REAL, un metodo de aceptacion esperada on-policy con regularizacion TVP (temperature-varying probability) con annealing. El drafter propone K tokens (K=11 o K=15 en las configuraciones publicadas) que el modelo objetivo verifica en paralelo.

El runtime v3 introduce tres innovaciones tecnicas: el Zero-Bubble Mega-Graph (`FusedSpecStepGraph`), que fusiona drafting, verificacion, proyeccion de contexto del drafter, aceptacion de prefijo en GPU con clamping de EOS y rollback perezoso de Gated DeltaNet y conv1d en un unico CUDA Graph con una sola lectura fijada por paso especulativo; el WY Chunked Parallel Gated DeltaNet (`triton_gdn_wy_chunk`), que sustituye la verificacion secuencial token a token por una inversa triangular exacta de duplicacion de bloques que lee el estado recurrente una vez por chunk; y kernels W4A16-K32 con stride 32 y una tabla de autotuning especifica para RTX 4090 (`v55_autotune_table_rtx4090.json`). Todo el runtime es PyTorch y Triton puro, sin necesidad de compilar `flash-linear-attention` ni `causal_conv1d`.

## Capacidades

- Generacion de texto autoregresiva con decodificacion especulativa acelerada (drafter D-REAL con K=11 o K=15).
- Razonamiento matematico y de sentido comun evaluado en GSM8K y ARC-Challenge (hasta 0,9688 y 0,5000 de precision respectivamente en la variante Hybrid W4A16 All-Head).
- Verificacion de vocabulario completo en el modelo objetivo, con opcion de vocabulario dinamico de borrador sin perdida (`DynamicDraftHeadV4`, 65536 slots).
- Ejecucion en un unico grafo CUDA con rollback perezoso de estado recurrente (Gated DeltaNet y conv1d).
- Compatibilidad con cuatro niveles de cuantizacion (BF16, FP8, Hybrid W4A16+FP8, Hybrid W4A16 All-Head) con precision y VRAM distintos.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de generacion de texto de baja latencia en una unica RTX 4090: la variante Hybrid W4A16 All-Head alcanza 318,32 tok/s con 8,08 GiB de VRAM, lo que permite servir un modelo de 9B en una GPU de consumo con margen para el resto del sistema.
- Evaluacion de tecnicas de decodificacion especulativa: el repo incluye comparativas controladas entre drafter nativo, DFlash2 K=7, D-REAL K=11 y D-REAL K=15 sobre el mismo conjunto held-out, util para investigar el compromiso entre tasa de aceptacion (tau) y precision.
- Despliegue en entornos con VRAM limitada: la variante Hybrid W4A16+FP8 cabe en 8,99 GiB y la All-Head en 8,08 GiB, lo que permite ejecutar el modelo junto con otros procesos en GPUs de 16 o 24 GB.
- Reproduccion de resultados de investigacion: el runtime es PyTorch y Triton puro, sin dependencias de `flash-linear-attention` ni `causal_conv1d`, lo que simplifica la reproduccion en entornos limpios.
- Prototipado de asistentes conversacionales de un solo turno o multi-turno corto: la latencia de decodificacion de 200-300 tok/s hace viable la interaccion en tiempo real, aunque la longitud de contexto no esta documentada.
- Integracion en pipelines de inferencia con CUDA Graphs: el grafo unico fusionado reduce el overhead de lanzamiento de kernels y la sincronizacion host-GPU, adecuado para servicios con batch size 1.
- Benchmarking de cuantizacion hibrida: las cuatro variantes publicadas permiten medir el impacto de cuantizar el LM head objetivo, los MLP y las capas GDN en INT4-G128 frente a mantenerlos en FP8.

## Benchmarks y rendimiento

Resultados medidos de extremo a extremo (incluyendo prefill) sobre 48 prompts sellados held-out (32 de test GSM8K y 16 de test ARC-Challenge), hasta 256 tokens generados por prompt, batch size 1, decodificacion greedy, una RTX 4090, ejecucion `LP-085-sensenova-dflash2-v3-turbo-release`.

| Tier | Arm | Decode tok/s | vs Native | Mean tau | Held-out Acc | GSM8K Acc | ARC Acc | Peak VRAM |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 Turbo | Native | 32,99 | 1,0000x | - | 0,7500 | 0,8750 | 0,5000 | 19,22 GiB |
| BF16 Turbo | Stock DFlash2 K=7 | 110,46 | 3,3312x | 3,8561 | 0,7292 | 0,8750 | 0,4375 | 19,22 GiB |
| BF16 Turbo | D-REAL K=11 | 117,70 | 3,5423x | 4,2444 | 0,7292 | 0,8750 | 0,4375 | 19,22 GiB |
| BF16 Turbo | D-REAL K=15 | 117,96 | 3,5485x | 4,2722 | 0,7292 | 0,8750 | 0,4375 | 19,22 GiB |
| FP8 Turbo | Native | 58,60 | 1,0000x | - | 0,7500 | 0,9375 | 0,3750 | 11,87 GiB |
| FP8 Turbo | Stock DFlash2 K=7 | 187,65 | 3,1662x | 3,9085 | 0,7292 | 0,9062 | 0,3750 | 11,87 GiB |
| FP8 Turbo | D-REAL K=11 | 204,92 | 3,4611x | 4,2900 | 0,7500 | 0,9375 | 0,3750 | 11,87 GiB |
| FP8 Turbo | D-REAL K=15 | 204,76 | 3,4595x | 4,3403 | 0,7500 | 0,9375 | 0,3750 | 11,87 GiB |
| FP8 Turbo | D-REAL K=11 (V_draft) | 203,59 | 3,4355x | 4,1830 | 0,7292 | 0,9062 | 0,3750 | 11,87 GiB |
| Hybrid W4A16+FP8 Turbo | Native | 91,38 | 1,0000x | - | 0,7917 | 0,9688 | 0,4375 | 8,99 GiB |
| Hybrid W4A16+FP8 Turbo | Stock DFlash2 K=7 | 272,90 | 2,9847x | 3,8290 | 0,7917 | 0,9688 | 0,4375 | 8,99 GiB |
| Hybrid W4A16+FP8 Turbo | D-REAL K=11 | 291,50 | 3,1888x | 4,1917 | 0,7917 | 0,9688 | 0,4375 | 8,99 GiB |
| Hybrid W4A16+FP8 Turbo | D-REAL K=15 | 291,99 | 3,1819x | 4,2117 | 0,7917 | 0,9688 | 0,4375 | 8,99 GiB |
| Hybrid W4A16+FP8 Turbo | D-REAL K=11 (V_draft) | 295,26 | 3,2178x | 4,1683 | 0,7917 | 0,9688 | 0,4375 | 8,99 GiB |

La model card menciona ademas un resultado de 318,32 tok/s (8,7326x frente a BF16 nativo 32,99 tok/s) y 0,8125 de precision global (0,9688 GSM8K, 0,5000 ARC-Challenge) con 8,08 GiB de VRAM para la variante Hybrid W4A16 All-Head, pero la tabla de resultados held-out esta truncada en la informacion proporcionada y no incluye esa fila completa. La progresion de versiones reportada es: v1 (33,16 tok/s, eager Triton), v2 (103,10 tok/s BF16 sin perdida, 220,20 tok/s Hybrid W4A16+FP8, 224,00 tok/s INT4 W4A16) y v3 (117,96 tok/s BF16, 204,92 tok/s FP8, 295,26 tok/s Hybrid W4A16+FP8, 318,32 tok/s Hybrid W4A16 All-Head).

## Requisitos de hardware

- VRAM pico medida en una RTX 4090: 19,22 GiB en BF16, 11,87 GiB en FP8, 8,99 GiB en Hybrid W4A16+FP8 y 8,08 GiB en Hybrid W4A16 All-Head.
- GPU recomendada: NVIDIA RTX 4090 (unica GPU validada en la model card; la tabla de autotuning `v55_autotune_table_rtx4090.json` es especifica para ese modelo).
- Cabe en GPU de consumo: si, en RTX 4090 con las variantes FP8 y cuantizadas; la variante BF16 (19,22 GiB) no cabe en GPUs de 16 GB y requiere una GPU de 24 GB o superior.
- Opciones de despliegue: runtime propio en PyTorch y Triton con CUDA Graphs; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Throughput medido: de 32,99 tok/s (BF16 nativo) a 318,32 tok/s (Hybrid W4A16 All-Head) en RTX 4090, batch size 1, decodificacion greedy.
- Latencia: no se reportan tiempos de primer token ni latencias por prompt en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en RTX 4090 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-DFlash2-DREAL (Hybrid W4A16 All-Head) | 967.264.768 segun Hub | no disponible | 318,32 tok/s, 8,08 GiB | Apache-2.0 | Hugging Face (75 descargas) |
| SenseNova-Loop-9B-DFlash2 (stock K=7, Hybrid W4A16+FP8) | no disponible | no disponible | 272,90 tok/s, 8,99 GiB | Apache-2.0 (segun base) | Hugging Face |
| SenseNova-Loop-9B (nativo BF16) | no disponible | no disponible | 32,99 tok/s, 19,22 GiB | Apache-2.0 (segun base) | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia de parametros: los metadatos del Hub indican 967.264.768 parametros mientras el nombre del modelo indica 9B; la model card no aclara si el conteo corresponde solo al drafter o a otro subconjunto.
- Longitud de contexto no documentada: no se puede asumir una ventana concreta para cargas de trabajo de contexto largo.
- Idiomas soportados no documentados: no hay garantia de cobertura multilingue.
- El runtime esta optimizado y validado exclusivamente para RTX 4090; el rendimiento en otras GPU (A100, H100, RTX 3090) no esta medido.
- La tabla de autotuning `v55_autotune_table_rtx4090.json` es especifica de RTX 4090; en otras GPU el rendimiento puede degradarse.
- Riesgo de alucinacion no cuantificado en la model card; la precision en ARC-Challenge es de 0,3750-0,5000 segun variante, lo que indica margen de mejora en razonamiento de sentido comun.
- La cuantizacion W4A16 All-Head reduce la precision global de 0,7500 (BF16 nativo) a 0,8125 en el mejor caso reportado, pero las variantes FP8 bajan a 0,7500 y 0,7292 en algunos brazos.
- El repositorio tiene 75 descargas y 0 likes: proyecto reciente sin validacion comunitaria extensa.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el drafter deben verificarse por separado para confirmar compatibilidad de licencias en produccion.
- El contenido de la model card esta parcialmente truncado en la informacion proporcionada (la tabla de resultados held-out se corta en la fila "Hybri"), por lo que faltan datos de la variante Hybrid W4A16 All-Head en la tabla completa.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/SenseNova-Loop-9B-DFlash2-DREAL
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B-DFlash2
- Modelo SenseNova-Loop-9B: https://huggingface.co/sensenova/SenseNova-Loop-9B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
