# thalientlabs/Muse-Glimmer-1.5-30B-SubFP4

## Resumen

Muse-Glimmer-1.5-30B-SubFP4 es una cuantizacion agresiva (~2 bits efectivos) del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario ThalientLabs. El objetivo es servir un modelo de 30B de parametros con contexto de hasta 1M de tokens en una unica GPU NVIDIA Blackwell de gama profesional (RTX PRO 6000 de 96 GB) o, teoricamente, en tarjetas de consumo de 12-16 GB, reduciendo el peso en GPU a unos 7,48 GB (7,16-7,34 GiB cargados en vLLM) frente a los 57,82 GiB de la version BF16 densa.

La cuantizacion combina varios codecs: una tabla E8 con E4M3 de 16 bytes, un trellis ciclico 16x8 de 2 bits con L=14, residuos E8 escalados a 24 bits, cache K/V en Q8_0 con modos `e8_k4v2` y `e8_k2v2_qjl`, una cabeza E8+NVFP4+r64 de 461 MB y una cache E8-KV sin colisiones para 1M de tokens. Requiere el paquete `subfp4==0.7.0` sobre vLLM 0.36.0 y GPU Blackwell (`sm_120a` o `sm_103a`). Es relevante ahora porque demuestra que un modelo de 30B con ventana de 262K-1M puede servirse con menos de 14 GiB de VRAM activa y a ~65-75 tok/s, algo impensable con pesos BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base `meta-models/Muse-Glimmer-1.5-30B`; cuantizacion mixta SubFP4 (E8 + trellis 2-bit + residuos E8) |
| Parametros totales | 30B en el modelo base; 6.886.361.968 parametros en los pesos completos publicados en el Hub |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) sin truncamiento; 262.144 (262K) en configuracion de servicio estandar |
| Tipos de cuantizacion | SubFP4 E8 (~2 bits efectivos), trellis ciclico 2-bit L=14, residuos E8 de 24 bits, Q8_0 para K/V, cache E8-KV (`e8_k4v2` y `e8_k2v2_qjl`), cabeza E8+NVFP4+r64, embeddings BF16 sin perdida, tensores de vision BF16 preservados |
| Idiomas soportados | Ingles y multilingue (segun etiquetas del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards, 2.692 tensores, ~14,01 GB totales en repositorio) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento (con etiqueta QAT en los tags, aunque la model card no detalla el procedimiento de cuantizacion consciente del entrenamiento) del modelo base Muse-Glimmer-1.5-30B de Meta. La innovacion principal esta en el esquema de compresion: pesos representados sobre una retícula E8 con tabla E4M3, un trellis ciclico de 2 bits con vector de estado L=14 sobre bloques 16x8, y residuos E8 escalados a 24 bits. Solo los embeddings (2,69 GB) permanecen en BF16 sin perdida, y los 809 tensores del codificador de vision (3,84 GB) se conservan intactos en disco aunque la inferencia multimodal no se ha probado.

La cache KV utiliza modos propios (`e8_k4v2`, `e8_k2v2_qjl`) con un esquema E8-KV sin colisiones que permite mantener atencion sobre 1M de tokens con un consumo de memoria de 13,55 GiB o 12,90 GiB segun el modo. No se dispone de informacion sobre los tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base. El soporte de razonamiento se implementa mediante un parser `muse` en vLLM y el parametro `reasoning_effort`.

## Capacidades

- Generacion de texto en ingles y multilingue.
- Razonamiento en modo thinking, con niveles de esfuerzo configurables (`reasoning_effort="medium"` en las pruebas publicadas).
- Generacion de codigo con evaluacion en LiveCodeBench v6.
- Matematicas y razonamiento cientifico (AIME 24/25, GPQA Diamond).
- Tool calling y function calling nativo mediante `--enable-auto-tool-choice --tool-call-parser muse`; las pruebas reportan 12/12 en checks de herramientas OpenAI.
- Razonamiento multi-paso y uso agente, con parser de razonamiento dedicado.
- Contexto largo: recuperacion verificada (passkey NIAH) a 32K, 128K, 250K y 1M de tokens.
- Atencion sobre ventanas deslizantes parciales (`sliding_window` excluida de la cache KV).
- Vision: los tensores del codificador de vision se conservan en el checkpoint, pero la inferencia multimodal no esta verificada.

## Casos de uso

- Atencion al cliente con historial extenso: el modelo soporta 262K tokens de contexto con 9,85 GiB de VRAM activa, lo que permite incorporar transcripciones completas y documentacion de producto en una unica sesion multi-turno.
- Analisis de repositorios de codigo: con 1M de tokens de contexto y 67,36 tok/s de decodificacion, se puede cargar un proyecto completo y responder preguntas transversales sin trocear el contexto.
- Agentes con tool calling en produccion: vLLM con `--enable-auto-tool-choice` y parser `muse` permite integrar el modelo en pipelines de agentes con llamadas a funciones, y el servidor pasa 12/12 checks nativos de herramientas OpenAI.
- Evaluacion cientifica y razonamiento: las puntuaciones medidas (GPQA Diamond 81,31%, AIME 24/25 86,67%) lo hacen util para asistencia en investigacion y resolucion de problemas matematicos en entornos con GPU Blackwell.
- Generacion de codigo asistida: LiveCodeBench v6 73,33% en la configuracion cuantizada, suficiente para autocompletado y revision en entornos de desarrollo con 12-16 GiB de VRAM.
- Recuperacion aumentada de documentos legales o tecnicos: los resultados de RULER-18 (14/18) y NIAH a 250K indican capacidad de localizar datos en corpus muy largos, aplicable a analisis contractual o normativo.
- Cuantizacion como referencia de despliegue: sirve como ejemplo tecnico para desarrolladores que necesiten comparar schemes de cuantizacion 2-bit y disenos de cache KV comprimida sobre Blackwell.

## Benchmarks y rendimiento

Resultados medidos en vivo con vLLM 0.36.0 + subfp4 0.7.0 sobre 1x NVIDIA RTX PRO 6000, modo texto (`--language-model-only`), `e8_k4v2`, T=0.0 y `reasoning_effort="medium"`:

| Benchmark | Resultado SubFP4 v0.7.0 | Comparativa |
|---|---|---|
| GPQA Diamond | 81,31% (161/198) | — |
| AIME 24/25 | 86,67% (52/60) | — |
| LiveCodeBench v6 | 73,33% (110/150) | — |
| Macro 3-bench | 80,44% ± 2,11% (323/408) | +10,85 pp sobre v0.6.2 (69,58%); +0,94 pp vs ISTA IQ2_XS (79,49%); -2,24 pp vs Ora 2.5bpw (82,67%); +22,78 pp vs Ternary-Bonsai-2.5; +59,50 pp vs Bonsai-27B Q1_0 |
| RULER-18 (64K/128K/250K) | 14/18 (77,8%) | 15/18 en BF16 denso; 17/18 en Ora e ISTA; 18/18 en UD-IQ2_XXS y NVFP4 |
| NIAH 1M | PASS (1.048.448 tokens reales, sin truncamiento) | — |

Rendimiento de servicio en RTX PRO 6000:

| Configuracion | VRAM activa | Velocidad | TTFT |
|---|---|---|---|
| 262K, `e8_k4v2` | 9,85 GiB pico (9,22 GiB nvidia-smi) | 74,34 tok/s | 97,8 s |
| 262K, `e8_k2v2_qjl` | 9,70 GiB (9,08 GiB smi) | 64,22 tok/s | 100,1 s |
| 1M, `e8_k4v2` | 13,55 GiB (12,93 GiB smi) | 67,36 tok/s | 627,6 s |
| 1M, `e8_k2v2_qjl` | 12,90 GiB (12,28 GiB smi) | 56,71 tok/s | 626,0 s |
| BF16 denso (referencia) | 57,82 GiB | 24,32 tok/s | — |

Frente a BF16 denso, v0.7.0 consume 5,87x menos VRAM pico (-83,0%), decodifica 3,06x mas rapido y reduce la energia por token de decodificacion en un 70,0%.

## Requisitos de hardware

- GPU obligatoria: NVIDIA Blackwell (`sm_120a` o `sm_103a`). Hopper, Ada y Ampere no estan soportados. B200 (`sm_100a`) es experimental.
- VRAM estimada: ~7,5 GB de pesos en GPU (7,16 GiB a 262K, 7,34 GiB a 1M); pico activo de 9,70-9,85 GiB a 262K y 12,90-13,55 GiB a 1M.
- GPU recomendada: 1x RTX PRO 6000 (96 GB) es el entorno probado; tarjetas de 12 GB (262K) y 16 GB (1M) son el objetivo teorico, pero no se han ejecutado fisicamente en v0.7.0.
- No cabe en consumer GPUs no Blackwell; las pruebas fisicas en RTX 5070 / 5070 Ti estan pendientes.
- Despliegue: exclusivamente vLLM 0.36.0 con `subfp4==0.7.0` y backend `TRITON_ATTN`; no se mencionan llama.cpp, Ollama ni TGI. Stack de referencia: CUDA 13.2, PyTorch 2.14.0+cu132, imagen `vllm/vllm-openai:v0.36.0`.
- Throughput y latencia: 67-74 tok/s en 262K y 1M segun modo de cache; TTFT de ~98-100 s a 262K y ~626-628 s a 1M. Energia por token: 4.867 mJ/tok (`e8_k4v2`) y 5.248 mJ/tok (`e8_k2v2_qjl`).

## Comparativa con modelos similares

| Modelo | Tamano / cuantizacion | VRAM pico | Macro 3-bench | RULER-18 | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-SubFP4 v0.7.0 | 30B, ~2 bits SubFP4 | 9,7-9,85 GiB (262K) | 80,44% | 14/18 | Apache 2.0 |
| ISTA IQ2_XS | Cuantizacion IQ2_XS del mismo tipo de base | 11,62 GiB | 79,49% | 17/18 | no disponible |
| Ora 2.5bpw | Cuantizacion 2,5 bits | 11,68 GiB | 82,67% | 17/18 | no disponible |
| Ternary-Bonsai-2.5 | Cuantizacion ternaria | 16,51 GiB | 57,66% | no disponible | no disponible |
| Bonsai-27B Q1_0 | 27B, cuantizacion 1 bit | 9,68 GiB | 20,94% | no disponible | no disponible |
| Muse-Glimmer-1.5-30B BF16 denso | 30B, BF16 | 57,82 GiB | no detallado | 15/18 | Apache 2.0 |

Muse-SubFP4 usa menos VRAM que ISTA y Ora y decodifica un 27,5% mas rapido, con una diferencia de calidad de +0,94 pp y -2,24 pp respectivamente (intervalos de confianza que no permiten descartar equivalencia con Ora).

## Limitaciones y advertencias

- Requiere hardware Blackwell; no funciona en Ampere, Ada ni Hopper, lo que restringe el despliegue a un parque de GPU muy reducido.
- La inferencia multimodal (vision) no esta verificada; se debe pasar `--language-model-only`.
- Las pruebas en tarjetas de consumo de 12 GB y 16 GB no se han ejecutado en v0.7.0; los requisitos de VRAM para esos casos son extrapolaciones.
- El TTFT a 1M de tokens es de ~10 minutos, lo que limita su uso interactivo con contextos maximos.
- RULER-18 muestra 14/18 frente a 15/18 en BF16 y 17-18/18 en otras cuantizaciones, con un rendimiento inferior en tareas de agregacion numerica o recuperacion multi-clave.
- Ligero riesgo de alucinacion en contexto muy largo; se recomienda validacion externa en tareas de recuperacion critica.
- Hay que fijar vLLM 0.36.0 y subfp4 0.7.0; versiones superiores pueden cambiar el comportamiento de bloques KV en `sm_120a`.
- El parametro `--gpu-memory-utilization 0.80`, `--max-model-len 262144` y `--max-num-seqs 1` requieren ajuste manual segun la GPU; no se ha documentado soporte multi-usuario concurrente.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del modelo base distintos de la licencia declarada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thalientlabs/Muse-Glimmer-1.5-30B-SubFP4
- Revision v0.6.2: https://huggingface.co/ThalientLabs/Muse-Glimmer-1.5-30B-SubFP4/tree/v0.6.2
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Imagen vLLM de referencia: `vllm/vllm-openai:v0.36.0` (no se proporciona enlace directo)
- No se han encontrado papers, blogs ni repositorios adicionales en la informacion disponible.
