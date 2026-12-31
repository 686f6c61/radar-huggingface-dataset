# saddestmartian/Muse-Glimmer-1.5-30B-NVFP4-VAL-Uncensored

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-VAL-Uncensored es una variante "abliterated" (orthogonalizacion de pesos) del modelo meta-models/Muse-Glimmer-1.5-30B-NVFP4, publicada por el usuario saddestmartian. Se distribuye como un paquete de runtime propietario `.jane` para el motor Phylotic, empaquetado especificamente para GPUs NVIDIA Blackwell con arquitectura `sm_120a` y cuantizacion NVFP4.

El modelo mantiene los 30B parametros del base y una ventana de contexto declarada de 1M tokens, con un pico de VRAM de 21,81 GiB en modo NVFP4 segun las mediciones del autor en una RTX 5090 de 32 GB. La modificacion principal afecta a 18 capas `attn.o_proj` mediante orthogonalizacion, sin cambios en las capas MLP, lo que segun el autor mantiene el rendimiento identico al modelo original.

Su relevancia radica en la combinacion de contexto extremadamente largo en un presupuesto de memoria ajustado a GPUs de 24 GB, decodificacion especulativa exacta con un drafter Tree-DFlash2 de 5 capas y un enfoque de despliegue muy especifico (Blackwell + Phylotic). La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion Global NoPE; variante abliterated (orthogonalizacion de 18 capas `attn.o_proj`) |
| Parametros totales | 30B (segun nombre del modelo y base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (verificado con needle test 10/10) |
| Tipos de cuantizacion | NVFP4 (`NVFP4-g16`), KV cache en NVFP4; FP16-TC para compute |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.jane` (JANEv001, contenedor de runtime Phylotic); tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un transformer de 30B parametros derivado de `meta-models/Muse-Glimmer-1.5-30B-NVFP4` mediante lo que el autor denomina Oblique Ridge-LDA v2, una tecnica de ortogonalizacion de pesos aplicada a 18 capas de proyeccion de salida de atencion (`attn.o_proj`), con cero cambios en las capas MLP. Esta modificacion busca eliminar comportamientos de rechazo ("uncensored") manteniendo la estructura y el rendimiento del modelo base.

Los pesos estan cuantizados en NVFP4 con bloques de 16 (`NVFP4-g16`), con una cache KV global tambien en NVFP4 que permite mantener 1M de tokens en 21,81 GiB de VRAM. El paquete incluye un drafter especulativo `5L Tree-DFlash2` afinado on-policy con decodificacion exacta (`TVD=0`) y `SAM K=63`, ademas de soporte para continuous batching hasta `c=64` y respaldo de KV cache en NVMe con CUDA VMM. El autor reporta un rendimiento de prefill con TMA 2D y FP16-TC Global NoPE de 489,5 TF. No se detallan datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento a contexto muy largo (hasta 1M tokens).
- Capacidad de recuperacion en contexto largo: needle test 10/10 de 1K a 1M.
- Decodificacion especulativa exacta integrada mediante el drafter Tree-DFlash2 (`TVD=0`).
- Continuous batching hasta `c=64` para servir multiples peticiones concurrentes.
- Soporte de prefijos en cache (warm prefix TTFT de 23,1 ms a 64K) y restauracion de KV desde NVMe.
- Comportamiento "uncensored" (eliminacion de rechazos mediante abliteration).
- Tool calling, agentes, vision, audio y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios y documentos extensos: con 1M tokens de contexto en 21,81 GiB de VRAM, el modelo puede procesar codebases completas o libros tecnicos en una sola pasada sin chunking.
- Recuperacion en contexto largo (RAG de alta profundidad): el needle test 10/10 hasta 1M respalda su uso en tareas donde la respuesta depende de informacion enterrada en documentos muy largos.
- Servicio de inferencia de alto rendimiento en una sola GPU Blackwell: el continuous batching a `c=64` con 2.975,6 t/s sostenidos (64K) permite servir a multiples usuarios desde una RTX 5090.
- Despliegue en GPUs de 24 GB: el pico de 21,81 GiB en modo NVFP4 hace viable el contexto de 1M en hardware consumer de gama alta (serie 50, sm_120a).
- Aplicaciones que requieren baja latencia en el primer token: el warm prefix de 23,1 ms (64K en RAM) y la restauracion desde NVMe (<80 ms) son adecuados para asistentes interactivos con prompts repetidos.
- Investigacion en seguridad y alineacion: la variante abliterated permite estudiar comportamiento sin rechazos frente a la version original, dentro de los usos permitidos por la licencia Apache-2.0.
- Generacion acelerada con decodificacion especulativa: el drafter Tree-DFlash2 con 2.478,3 t/s (SAM K=63) resulta util en pipelines de generacion larga donde el throughput es critico.

## Benchmarks y rendimiento

Evaluacion del autor sobre un ledger de 154 items, KV en NVFP4, contexto 128K, temperatura 0,6, comparada con el modelo Stock (base):

| Benchmark | Resultado | Variacion vs Stock |
|---|---|---|
| Ledger total | 126/154 (81,8%) | -2 |
| MMLU-Pro | 33/42 (78,6%) | +1 |
| GPQA | 33/40 (82,5%) | empate |
| IFEval | 52/60 (86,7%) | no disponible |
| LCB v6 | 8/12 (66,7%) | empate |

Rendimiento de motor verificado en 1x RTX 5090 32 GB (sm_120a, Phylotic v3.3):

| Metrica | Valor |
|---|---|
| Decodificacion especulativa c=1 (corta / pico) | 378,4 / 503,3 t/s |
| Decodificacion a 1M NVFP4 | 217,7–253,5 t/s |
| SAM K=63 | 2.478,3 t/s |
| Prefill 16K / 64K / 256K / 1M | 17,9K / 14,4K / 7,81K / 2,85K pp/s |
| Continuous batching c=64 (64K / corta) | 2.975,6 / 6.253,2 t/s |
| TTFT warm prefix 64K | 23,1 ms |

Estos datos provienen unicamente del autor; no hay verificacion independiente ni resultados de terceros disponibles.

## Requisitos de hardware

- GPU: obligatoriamente NVIDIA Blackwell con arquitectura `sm_120a` (RTX 5090 / serie 50 u equivalente de datacenter). No compatible con Ampere, Ada ni Hopper por el uso de NVFP4.
- VRAM: 21,81 GiB de pico para contexto de 1M; el autor indica que cabe en GPUs de 24 GB. Los pesos del bundle ocupan 14,6 GiB (target) + 1,742 GiB (drafter).
- Almacenamiento: 19,4 GB de repo; conviene NVMe para el KV cache en disco.
- Consumo de memoria en contexto corto: no disponible de forma desglosada, aunque la decodificacion a 64K con K8V8 opera con presupuestos menores que el modo 1M NVFP4.
- Motor de despliegue: exclusivamente Phylotic v3.3 (repositorio GitHub del autor). No se indican soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: TTFT de 23,1 ms con prefijo cacheado a 64K; restauracion NVMe inferior a 80 ms.
- Throughput: 378,4 t/s con c=1 y hasta 6.253,2 t/s cortas en batching a c=64, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento destacado |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-VAL-Uncensored | 30B | 1M | `.jane` (NVFP4) | Apache-2.0 | Ledger 81,8%; MMLU-Pro 78,6%; GPQA 82,5% |
| Muse-Glimmer-1.5-30B-NVFP4 (Stock) | 30B | 1M (declarado) | NVFP4 | Apache-2.0 | Ledger 128/154; MMLU-Pro 32/42; GPQA empate |
| Modelos abliterated de ~30B de la comunidad | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas fiable es frente al modelo base: la variante uncensored pierde 2 items del ledger (81,8% frente a ~83,1%), con una ligera mejora en MMLU-Pro (+1) y empate en GPQA y LCB v6, manteniendo el mismo pico de rendimiento segun el autor. No hay informacion disponible sobre alternativas independientes en el mismo formato `.jane` o con la misma combinacion de 1M de contexto y NVFP4.

## Limitaciones y advertencias

- Dependencia total del ecosistema Phylotic: los pesos en formato `.jane` no son safetensors ni GGUF, y no se anuncia soporte en vLLM, llama.cpp, Ollama ni TGI.
- Restriccion de hardware severa: solo funciona en GPUs con arquitectura `sm_120a` (Blackwell). No es portable a A100, H100 ni RTX 4090.
- Naturaleza abliterated: los sesgos y el riesgo de alucinacion pueden diferir del modelo base; el autor reporta una caida de 2 items en el ledger de calidad y un rendimiento de prefill/decode que solo el propio autor ha verificado.
- Datos no disponibles: idiomas soportados, parametros activos (no se confirma si es MoE), pipeline de la tarea, y verificacion independiente de benchmarks o de la decodificacion especulativa con `TVD=0`.
- La prueba de needles 10/10 y el resto de afirmaciones de rendimiento proceden unicamente de la model card del autor; no hay resultados de terceros.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la provenance del modelo base y del drafter son declaradas por el autor; conviene revisar la licencia del modelo Stock antes de desplegar en produccion.
- El ajuste "uncensored" elimina rechazos de seguridad, lo que implica mayor responsabilidad en filtrado y moderacion por parte del desarrollador en aplicaciones publicas.
- Creado el 21 de diciembre de 2026 y con 0 descargas y 0 likes: no existe validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/saddestmartian/Muse-Glimmer-1.5-30B-NVFP4-VAL-Uncensored
- Motor Phylotic (GitHub): https://github.com/saddestmartian/phylotic
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4 (referenciado en la model card)
