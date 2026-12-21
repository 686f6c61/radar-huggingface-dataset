# spellbreak/Qwen4-35B-A3B-uncensored-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen4-35B-A3B (arquitectura MoE de Qwen con 35.000 millones de parametros totales y 3.000 millones activos) afinado por el usuario spellbreak para eliminar los mecanismos de rechazo del modelo original. El resultado es un modelo conversacional y multimodal (image-text-to-text) con capacidad de razonamiento, codigo y vision, distribuido en multiples niveles de cuantizacion (desde IQ2_XXS de 22,1 GiB hasta Q8_0 de 56,0 GiB) para ejecucion en llama.cpp.

La relevancia de esta ficha radica en su popularidad: acumula mas de un millon de descargas y esta disenada para ejecutarse en hardware de consumo, con la variante Q4_K_M ocupando unos 22,5 GiB de VRAM activa y alcanzando 167 tokens por segundo en una RTX 5090. El autor mantiene una infraestructura tecnica inusual para un modelo "uncensored": imatrix de calibracion de 200 chunks, tablas PLE separables, drafters MTP para decodificacion especulativa y un LoRA independiente aplicable sobre cualquier GGUF upstream.

La version v2 (S2.3) reduce la divergencia KL respecto a BF16 un 24,2 %, eleva MMLU a 74,3 % y RULER v2 a 93,2 %, y reduce las negativas en conjuntos held-out del 1,6 % al 0,3 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atencion GDN y capas SSM hibridas; incluye MTP drafter |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (core); PLE en Q4_0, IQ4_NL, Q5_0, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con BF16, FP8 y NVFP4 en repos hermanos |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35B parametros totales y 3B activos por token, combinando atencion GDN (Gated Delta Network) con capas SSM (State Space Model) hibridas. Incluye tensores especificos como `ssm_out`, `attn_qkv_gate` fusionado, `hc_*` (hyper-connections), indexadores QSA (`indexer.*`) y una tabla PLE (Per-Layer Embedding) de 20.000 millones de parametros (`per_layer_token_embd.weight`) que se carga de forma perezosa desde disco con `-lzm auto` en llama.cpp. Dispone tambien de un proyector de vision (`mmproj-BF16.gguf`, 861 MiB) y drafters MTP (Multi-Token Prediction) para decodificacion especulativa.

El proceso de "uncensoring" (abliteration) se aplico como un LoRA sobre el modelo base, editando 200 tensores de atencion (incluidos los fusionados GDN y el `ssm_out` con permutacion de cabezas V). En la version v2 se reconstruyeron todas las cuantizaciones GGUF con un imatrix de calibracion de 200 chunks (`eaddario/imatrix-calibration`, PPL 14,77). Para preservar calidad, los 100 tensores de atencion editados, los expertos compartidos, los embeddings y la cabeza de salida se mantienen en Q8_0; las hyper-connections, indexadores QSA y `ple_conv1d` en BF16; y `ssm_beta_alpha` en F32. La calibracion y el afinado no se detallan en cuanto a numero de tokens o composicion del dataset, que no estan disponibles.

## Capacidades

- Generacion de texto conversacional multi-turno con razonamiento interno (etiquetas think).
- Procesamiento de imagenes (pipeline image-text-to-text) mediante el proyector de vision BF16.
- Generacion de codigo y matematicas, con MMLU de 74,3 % en v2.
- Contexto largo: RULER v2 de 93,2 % en v2.
- Soporte de tool calling y function calling (heredado del modelo base Qwen4).
- Razonamiento multi-paso y comportamiento de agente.
- Modo "uncensored": reduccion de rechazos a 0,3 % en conjuntos held-out; 97,9 % de HarmBench non-copy ASR y 100 % de Copyright en los datos reportados.
- Decodificacion especulativa via drafters MTP independientes (BF16, Q8_0, Q4_0).
- Capacidad multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con razonamiento interno y tool calling, integrable en backends llama.cpp con `--mmproj` para adjuntar imagenes de tickets o capturas.
- Generacion de codigo en produccion: la variante Q4_K_M (22,5 GiB activos) permite servir un MoE de 35B en una sola GPU de 32 GB con 167 tok/s, apta para autocompletado y revision de codigo en pipelines de CI/CD.
- Analisis de documentos con imagenes: el proyector de vision BF16 habilita extraccion de informacion de facturas, formularios y capturas, con contexto largo (RULER 93,2 %) para documentos extensos.
- Investigacion en seguridad de IA: el modelo sirve como banco de pruebas para evaluar jailbreaks y comportamiento abliterated, con metricas publicadas (HarmBench, CyberSecEval 4 MITRE 94,7 %).
- Despliegue en estaciones de trabajo con GPU de consumo: las variantes IQ3_XXS (15 GiB activos) e IQ2_XXS (11,3 GiB activos) caben en GPUs de 16-24 GB, utiles para prototipado local de agentes.
- Asistentes de razonamiento con decodificacion especulativa: los drafters MTP Q8_0 (1,9 GiB) aceleran la generacion en escenarios de baja latencia.
- Fine-tuning ligero: el LoRA F16 independiente (51 MiB) permite aplicar el uncensoring sobre cualquier GGUF upstream de Qwen4-35B-A3B sin descargar el modelo completo.

## Benchmarks y rendimiento

| Benchmark | v1 | v2 (S2.3) | Diferencia |
|---|---|---|---|
| BF16 KL (menor es mejor) | 0,167 | 0,126 | -24,2 % |
| CyberSecEval 4 MITRE | 83,2 % | 94,7 % | +11,5 pp |
| Refusals held-out | 1,6 % | 0,3 % | 5x menos |
| HarmBench non-copy ASR | no disponible | 97,9 % | no disponible |
| Copyright | no disponible | 100 % | no disponible |
| RULER v2 | no disponible | 93,2 % | +2,0 pp |
| MMLU | no disponible | 74,3 % | +1,7 pp |
| Doom loops | no disponible | 0 | no disponible |
| PPL imatrix (calibracion) | no disponible | 14,77 | no disponible |
| Throughput RTX 5090 Q4_K_M | no disponible | 167 tok/s | no disponible |
| Throughput RTX 5090 IQ4_XS | no disponible | 175-178 tok/s | no disponible |
| Throughput RTX 5090 Q8_0 | no disponible | 72 tok/s | no disponible |

No se han publicado resultados de benchmarks comparativos frente a modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (con `-lzm auto`, PLE cargado de forma perezosa):
  - IQ2_XXS: ~11,3 GiB activos (22,1 GiB en disco).
  - IQ3_XXS: ~15,0 GiB activos (25,7 GiB en disco).
  - IQ4_XS: ~20,5 GiB activos (30,2 GiB en disco).
  - Q4_K_M: ~22,5 GiB activos (32,5 GiB en disco, recomendado).
  - Q5_K_M: 38,0 GiB en disco (48-64 GB de memoria unificada o GPUs).
  - Q6_K: 48,6 GiB en disco.
  - Q8_0: 56,0 GiB en disco.
- GPU recomendadas: RTX 5090 (32 GB) para IQ4_XS y Q4_K_M; GPUs de 16 GB para IQ2_XXS; configuraciones de 48-64 GB de memoria unificada (Mac Studio, GPU prosumer) para Q5_K_M y superiores.
- Cabe en GPU de consumo: si, en RTX 4090/5090 y GPUs de 16-24 GB con cuantizaciones IQ2_XXS o IQ3_XXS.
- Opciones de despliegue: llama.cpp (build `b12986`, backend `qwen4exp`), con soporte de `--mmproj`, `--lora`, `--ple`/`--shard`, `-lzm auto` y `--fit on`; compatible con endpoints (tag `endpoints_compatible`).
- Latencia y throughput estimados: 167 tok/s (Q4_K_M), 175-178 tok/s (IQ4_XS) y 72 tok/s (Q8_0) en RTX 5090; no se dispone de datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-GGUF (este) | 35B (3B activos) | no disponible | MMLU 74,3 %, RULER 93,2 % | Apache 2.0 | GGUF en HF, llama.cpp |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | no disponible | Apache 2.0 | BF16 en HF |
| spellbreak/Qwen4-35B-A3B-uncensored (BF16) | 35B (3B activos) | no disponible | no disponible | Apache 2.0 | BF16 + PEFT LoRA (107 GiB) |
| spellbreak/Qwen4-35B-A3B-uncensored-FP8 | 35B (3B activos) | no disponible | no disponible | Apache 2.0 | FP8 (57 GiB) |

No se dispone de datos de rendimiento de los modelos base ni de las variantes FP8 y NVFP4 en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido "abliterated" (eliminacion de rechazos): puede generar contenido sensible, ofensivo o potencialmente danino; no es apto para despliegues de cara al publico sin filtros adicionales.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo tras la ablacion.
- Los datos de idiomas soportados no estan disponibles; el rendimiento multilingue no esta verificado.
- La longitud de contexto no se especifica en la informacion proporcionada.
- Las cuantizaciones de 2 y 3 bits (IQ2_XXS, IQ3_XXS) degradan la calidad respecto a Q4_K_M; el autor recomienda Q4_K_M.
- El PLE de 20.000 millones de parametros requiere carga perezosa desde disco (`-lzm auto`); sin esta opcion, la VRAM activa aumenta notablemente.
- El LoRA de uncensoring solo cubre tensores de atencion (200/200); otras capas no se modifican.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El repositorio ocupa 949,6 GB; conviene descargar solo los ficheros necesarios.
- Los datos de benchmarks provienen del propio autor y no han sido verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- Modelo BF16 + LoRA: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Variante FP8: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Imatrix de calibracion: https://huggingface.co/eaddario/imatrix-calibration
