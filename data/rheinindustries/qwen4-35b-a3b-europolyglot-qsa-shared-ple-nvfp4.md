# RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE-NVFP4

## Resumen

Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE-NVFP4 es un checkpoint cuantizado en NVFP4 del modelo Qwen4-35B-A3B de Alibaba, especializado en correccion gramatical y traduccion entre las 12 lenguas europeas principales (cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk). Lo desarrolla RheinIndustries mediante una tecnica de "surgical merge" que fusiona los adaptadores PEFT del modelo EuroPolyglot sobre la base NVFP4 de RadixArk, preservando intactos los bloques de expertos enrutados y la tabla N-gram de 20,5B en FP8.

El modelo parte de la arquitectura MoE de Qwen4-35B-A3B (35B parametros nominales, 3B activos por token) y anade pesos MTP (Multi-Token Prediction) oficiales para decodificacion especulativa. El resultado es un checkpoint de 56,8B parametros almacenados (por la tabla N-gram y los tensores PLE) que cabe en una unica RTX 5090 de 32 GiB con 29,9 GiB de VRAM en inferencia, alcanzando 341,5 tok/s a concurrencia 16.

Su relevancia radica en que demuestra que un modelo especializado en tareas linguisticas europeas puede servirse en hardware consumer Blackwell (SM120) sin perder calidad respecto a la version BF16 completa (96 GB), con una F0.5 de 0,7319 en correccion gramatical de 12 lenguas y un 99,2% de validez JSON en modo explicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con MTP y PLE (Per-Layer Embedding), base Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (safetensors) |
| Parametros activos | 3B (nominal, A3B); 20,5B en tabla N-gram FP8 |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 (tabla N-gram), BF16 (QSA, shared expert, router, PLE layer-1) |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (ModelOpt, 11 shards, 53,3 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE basado en Qwen4-35B-A3B, con expertos enrutados cuantizados a NVFP4 y una tabla N-gram de 20,5B parametros en FP8 que actua como memoria de n-gramas. Incorpora modulos PLE (Per-Layer Embedding) con tres streams, de los cuales solo el Stream 1 se co-adapta durante el fine-tuning; el Stream 0 permanece sellado (0,0006) y el Stream 2 sin secuestrar (0,0150). Los tensores QSA, shared expert, router y las puertas/convoluciones PLE de layer 1 se mantienen en BF16 puro, lo que garantiza cero error de cuantizacion en los 256 tensores adaptados.

El entrenamiento parte del adaptador PEFT EuroPolyglot-QSA-Shared-PLE, entrenado sobre los datasets EuroGEC-Real-12L (correccion gramatical) y EuroMT-Clean-12L (traduccion de 66 pares / 132 direcciones). La fusion quirurgica integra 170 tensores LoRA BF16 y reemplaza 86 modulos BF16 completos, dejando 6 de 11 shards byte-identicos (SHA-256) respecto a la base NVFP4. Los pesos MTP oficiales de Alibaba (31 tensores `mtp.*`) se injertan desde RadixArk para habilitar decodificacion especulativa, con un 15-20% de aceleracion. No se especifican en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta del dataset, ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto multilingue en 12 lenguas europeas (cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk).
- Correccion gramatical (GEC) con modo explicado en JSON: F0.5 de 0,7319 y 99,2% de validez JSON.
- Traduccion directa entre pares no ingleses (X↔Y) con chrF++ de 60,89 y EN↔X de 68,88.
- Razonamiento general retenido: 95,0% de precision en Code/Fact/Logic/Math (100% en Fact/Logic).
- Capacidades de vision (pipeline image-text-to-text, heredadas de la base Qwen4).
- Decodificacion especulativa via MTP (NEXTN) con 3 pasos y 4 tokens draft.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidad de "thinking mode": no disponible en la informacion proporcionada.

## Casos de uso

- Correccion gramatical en produccion editorial: el modelo procesa textos en 12 lenguas europeas con una tasa de sobre-edicion del 6,1% (0,0% en FR/IT/NL/PT/SV), lo que lo hace adecuado para pipelines de revision automatica donde los falsos positivos son costosos.
- Traduccion directa entre lenguas no inglesas: con chrF++ de 60,89 en pares X↔Y, puede sustituir cascadas pivot-en-ingles en flujos de localizacion europea, reduciendo latencia y perdida de matices.
- Servicio de traduccion y GEC en una sola RTX 5090: a 341,5 tok/s con C=16 y 29,9 GiB de VRAM, es viable para desplegar un endpoint multilingue en hardware consumer Blackwell sin cluster.
- Generacion de JSON explicado para correccion asistida: el 99,2% de validez JSON permite integrar el modelo en APIs que devuelven correcciones estructuradas con justificacion, aptas para interfaces de edicion.
- Atencion al cliente multilingue en Europa: la cobertura de 12 idiomas y la retencion general del 95% permiten gestionar conversaciones multi-turno en el idioma del usuario sin cambiar de modelo.
- Preprocesado de corpus para investigacion linguistica: la tabla N-gram de 20,5B y el modo GEC permiten normalizar y traducir datasets europeos a gran escala con un solo checkpoint.
- Despliegue en entornos con restricciones de VRAM: al caber en 32 GiB, es adecuado para estaciones de trabajo con RTX 5090 y para inferencia on-premise en organizaciones sin acceso a A100/H100.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index y model card), no verificados de forma independiente.

| Benchmark (1.036 filas de test) | Base NVFP4 | P1 Full BF16 | P1-NVFP4 (RTX 5090) |
|---|---:|---:|---:|
| EuroGEC F0.5 (over-edit) | 0,4375 (40,6%) | 0,7201 (7,2%) | 0,7319 (6,1%) |
| Explained JSON F0.5 (JSON valido) | 0,5405 (83,3%) | 0,6977 (93,3%) | 0,7260 (99,2%) |
| EuroMT chrF++ 66 pares (X↔Y / EN↔X) | 60,59 (59,59 / 65,81) | 62,50 (61,22 / 69,21) | 62,17 (60,89 / 68,88) |
| General Retention (40 items) | 77,5% | 95,0% | 95,0% |
| Velocidad RTX 5090 (NoSpec, 29,9 GiB) | 171,8 (C=8: 382,2) | 585 s eval BF16 | 177,9 / 174,5 / 176,6; C=16: 341,5 tok/s |

Metricas adicionales del model-index: Edit F0.5 de 0,7341, Clean Over-Edit Rate de 0,0556, Explained JSON Corrected F0.5 de 0,6988, 66-Pair chrF++ de 62,57 y Direct Non-English X↔Y chrF++ de 61,36 sobre los datasets EuroGEC-Real-12L y EuroMT-Clean-12L (split test).

## Requisitos de hardware

- VRAM estimada: 29,9 GiB en inferencia con SGLang en RTX 5090 (32 GiB); el checkpoint completo ocupa 53,3 GB en disco.
- GPU recomendadas: RTX 5090 (SM120, Blackwell) para NVFP4 nativo; A100/H100 no aprovechan NVFP4 de forma nativa y requeririan la version BF16 (96 GB).
- Cabe en GPU consumer: si, en RTX 5090 de 32 GiB; no cabe en GPUs de 24 GiB o menos en esta cuantizacion.
- Opciones de despliegue: SGLang con `--ple-offload-embedding --ple-offload-backend pinned`, `--mem-fraction-static 0.91`, `--mamba-full-memory-ratio 0.50`, `--speculative-algorithm NEXTN --speculative-num-steps 3 --speculative-eagle-topk 1 --speculative-num-draft-tokens 4`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: 177,9 / 174,5 / 176,6 tok/s sin especulacion; 341,5 tok/s a C=16; 265-309 tok/s por usuario a C≤4 con ~31,2 GiB de VRAM; evaluacion completa de 1.036 filas en 139,8 s.
- Advertencia de despliegue: no configurar `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` en 32 GiB con MTP3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GEC F0.5 | chrF++ 66 pares | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE-NVFP4 | 56,8B (3B activos) | no disponible | 0,7319 | 62,17 | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B (3B activos) | no disponible | 0,4375 | 60,59 | no disponible | Hugging Face |
| RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE (BF16) | 35B (3B activos) | no disponible | 0,7201 | 62,50 | apache-2.0 | Hugging Face |

La comparativa se limita a variantes del mismo linaje Qwen4-35B-A3B; no se dispone de datos de modelos alternativos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- La especializacion en GEC y traduccion europea puede degradar el rendimiento en otras tareas o idiomas no cubiertos por los 12 soportados.
- El checkpoint NVFP4 requiere hardware Blackwell (SM120) para aprovechar la cuantizacion; en GPUs anteriores se pierde la ventaja y podria requerir la version BF16.
- La tabla N-gram de 20,5B en FP8 y los tensores PLE incrementan el tamano del checkpoint a 53,3 GB, lo que limita el despliegue a GPUs de 32 GiB o superior.
- Riesgo de alucinacion y sesgos: no documentado en la informacion proporcionada; al ser un modelo derivado de Qwen4, hereda los sesgos de la base.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero deben respetarse las condiciones de la base Qwen4-35B-A3B y de los datasets EuroGEC-Real-12L y EuroMT-Clean-12L.
- El modo explicado en JSON depende de la validez del 99,2% declarada; en produccion conviene validar el esquema de salida.
- No se documentan capacidades de tool calling, agentes ni thinking mode, por lo que no deben asumirse en produccion.
- La configuracion de SGLang es sensible: el uso de `expandable_segments:True` con MTP3 en 32 GiB provoca fallos segun el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE-NVFP4
- Adaptador PEFT fuente: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE
- Base NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset EuroGEC-Real-12L: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Dataset EuroMT-Clean-12L: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L
- Informe visual interactivo: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
- Codigo, motor Rust+CUDA y benchmarks: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
