# saddestmartian/Qwen4-35B-A3B-MDD

## Resumen

Qwen4-35B-A3B-MDD es un paquete de ejecución (contenedor `.jane`) publicado por saddestmartian para el runtime Phylotic, orientado a inferencia de un solo GPU en arquitecturas Blackwell (`sm_120a`, como la RTX 5090). No es un modelo entrenado desde cero: empaqueta los pesos de un transformer derivado de Qwen/Qwen4-35B-A3B (vía la variante `Qwen4-35B-A3B-Abliterated-v3`, Apache-2.0) en precisión mixta NVFP4 + FP8, junto con embeddings PLE en DFloat11 sin pérdida.

Su relevancia está en la gestión de contexto y la velocidad de decodificación: el bundle implementa tres modos de KV cache (512K K8V8 sin pérdida por defecto, 1M K4V4 con cola rodante FP16 y 2,09M en modo DEFECT Track 2) y un borrador especulativo propio de 5 capas (`5L DMTP B=16`) con TVD=0. Según la model card, sobre una única RTX 5090 de 32 GB alcanza 1.058–1.213 tokens/s en decodificación especulativa exacta y 30,41 GiB de pico de VRAM con 2.089.689 tokens de contexto.

El repositorio ocupa 38,2 GB y consta de tres artefactos verificados: el contenedor `.jane` (19,559 GiB), la tabla PLE DF11 (16,048 GiB) y el tokenizador (0,012 GiB). Tanto autor como repositorio tienen 0 descargas y 0 likes en el momento de redactar esta ficha, por lo que se trata de un artefacto experimental recién publicado (17 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (base Qwen4-35B-A3B); runtime bundle con pesos NVFP4 + FP8 y embebidos PLE en DFloat11 |
| Parametros totales | 35B (según nombre del modelo; no se detalla desglose) |
| Parametros activos | 3B (según nombre del modelo; no se detalla desglose) |
| Longitud de contexto | 512K por defecto (K8V8); 1M (K4V4 + Rolling FP16 Tail); 2,09M en modo DEFECT Track 2 |
| Tipos de cuantizacion | NVFP4 + FP8 (pesos); KV cache K8V8 y K4V4; DFloat11 en embeddings PLE |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.jane` (contenedor propio de Phylotic) + `ple-df11.bin` + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de Qwen (Qwen/Qwen4-35B-A3B), empaquetado por el autor en una variante "abliterated" v3 y comprimido a NVFP4 + FP8 para kernels Blackwell (`sm_120a`). La innovación del bundle no está en el entrenamiento sino en el runtime: un contenedor cero-repack, una tabla PLE (per-layer embeddings) en DFloat11 bit-exacta sin pérdida, y un borrador especulativo on-policy de 5 capas y 16 niveles (`5L DMTP B=16`) con distribución de salida idéntica a la del modelo objetivo (TVD=0).

La gestión de contexto se apoya en tres tracks de KV: K8V8 a 512K (sin pérdida, valor por defecto para el preset de 32 GB), K4V4 más una cola rodante en FP16 hasta 1M, y el modo DEFECT Track 2 hasta 2.089.689 tokens con residencia completa en GPU. También incorpora un gate dinámico Loop-2 por token (`--loop-gate`) y continuous batching hasta `c=64`. No se detallan datos de preentrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto autoregresiva con decodificación especulativa exacta (TVD=0) mediante borrador DMTP de 5 capas.
- Razonamiento de largo alcance y recuperación de agujas en contexto muy extenso: la model card reporta 11/11 aciertos en pruebas needle de 1K a 2,09M tokens.
- Continuous batching hasta 64 peticiones simultáneas con decodificación en streaming.
- Gestión de prefijos en caliente (warm prefix TTFT de 2,7–4,4 ms en dos turnos), apto para diálogo multi-turno.
- Modo de contexto extensible hasta 2,09M tokens íntegramente en GPU (preset `--preset 2m`).
- Gate dinámico Loop-2 para controlar el coste computacional por token.
- Soporte de tool calling / agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking explícito y modalidades vision/audio: no disponibles.

## Casos de uso

- Análisis de repositorios y documentos largos: con 2,09M tokens de contexto gestionados por DEFECT Track 2, caben bases de código completas o expedientes extensos y el modelo puede responder preguntas sobre cualquier parte del texto (needles verificados 11/11 hasta 2,09M).
- Agentes de programación multi-turno: el TTFT en caliente de 2,7–4,4 ms y el descodificador especulativo (1.058–1.213 t/s) mantienen la latencia baja entre pasos de agente sobre una única GPU.
- Edición de código masiva: la card reporta 4.067 t/s con `SAM K=63` en edición de código, adecuado para tareas de refactor de ficheros completos.
- Servicio de chat con batching: continuous batching hasta `c=64` alcanzando 3.439,1 tokens/s end-to-end y 3.572,8 en estado estacionario con 25,65 GiB de VRAM, permite atender decenas de sesiones simultáneas en una RTX 5090.
- Recuperación documental de tipo RAG con contexto completo: en lugar de fragmentar en chunks, se pueden introducir manuales o informes de cientos de miles de tokens y consultar resultados con K8V8 por defecto sin pérdida.
- Evaluación de técnicas de cuantización KV: las tres modes (K8V8, K4V4 y DEFECT) con resultados de calidad comparativos sirven para estudiar el impacto de la cuantización de caché (85,1 % frente a 83,8 % en un ledger de 154 ítems).
- Prototipado de inferencia en Blackwell: el preset 2m consume 30,41 GiB pico en una sola RTX 5090, útil para desarrolladores que experimentan con `sm_120a` sin clúster multi-GPU.

## Benchmarks y rendimiento

Datos publicados por el autor sobre una RTX 5090 de 32 GB con Phylotic v3:

| Metrica | Resultado |
|---|---|
| Decodificacion especulativa exacta (TVD=0) | 1.058–1.213 t/s; pico 1.464 t/s (`5L DMTP B=16`) |
| Edicion de codigo (`SAM K=63`) | 4.067 t/s |
| Decodificacion sin especulacion (`T=1`) | 416,6 t/s |
| Loop-2 Gate | 410,1 t/s plano; 843,4 t/s con DMTP |
| Contexto 512K K8V8 | 851,0 t/s media; 1.128,9 t/s maxima (4,93 ms/req) |
| Contexto 1M K4V4 | 600,8–758,9 t/s (5,10 ms/req) |
| Contexto 2,09M DEFECT | 651,5 t/s media; 824,1 t/s maxima (5,81 ms/req, 30,41 GiB pico) |
| Prefill en frio | 66,1K t/s a 64K y 128K; 64,1K a 256K; 61,0K a 512K; 49,4–53,5K a 1M; 36,1K a 2,09M |
| TTFT en caliente (2 turnos) | 2,7–4,4 ms |
| TTFT multi-turno agentico | 46,8–58,9 ms (1K–128K); 66,1 ms (512K); 86,7–96,7 ms (1M); 156,4 ms (2,09M) |
| Batching continuo | c=2: 733,5 E2E; c=8: 1.888,9 estables; c=64: 3.439,1 E2E / 3.572,8 estables |
| Calidad (ledger 154 items) | 131/154 (85,1 %) con K8V8; 129/154 (83,8 %) con K4V4 + Rolling FP16 Tail |

No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~30,4 GiB en modo DEFECT 2,09M; ~25,65 GiB con batching a c=64; el preset por defecto (512K K8V8) está pensado para una GPU de 32 GB. Los pesos suman 19,559 GiB (`.jane`) y los embebidos PLE 16,048 GiB (DF11), pero el autor declara que caben dentro de los 32 GB en el preset indicado.
- GPU recomendadas: RTX 5090 (32 GB) es el objetivo declarado (arquitectura Blackwell, `sm_120a`); no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo sí, específicamente en RTX 5090; no se dan datos para GPUs con menos de 32 GB.
- Despliegue: runtime propio Phylotic (`phylotic pull`, `phylotic run --preset 32gb|1m|2m --open-ui`); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los de la tabla de benchmarks; TTFT en caliente de 2,7–4,4 ms y hasta 3.572,8 t/s con c=64 en estado estacionario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Rendimiento documentado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MDD | 35B totales / 3B activos (según nombre) | 512K / 1M / 2,09M | Apache-2.0 | Phylotic (`.jane`) | 1.058–1.213 t/s especulativo; benchmark estándar no disponible |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B (según nombre) | no disponible | Apache-2.0 | ecosistema estándar (safetensors) | no disponible |
| Qwen4-35B-A3B-Abliterated-v3 | 35B / 3B (según nombre) | no disponible | Apache-2.0 | ecosistema estándar | no disponible |
| Qwen4-35B-A3B-MDD-DMTP | no disponible | no disponible | no disponible | Phylotic | borrador DMTP publicado aparte; no se ofrecen cifras |

No se dispone de alternativas equivalentes de la categoría con datos comparables en la información disponible.

## Limitaciones y advertencias

- Repositorio experimental: 0 descargas y 0 likes, publicado pocos días antes de esta ficha; no hay validación independiente de los resultados reportados.
- Requiere hardware Blackwell específico (`sm_120a`): no se documenta compatibilidad con GPUs anteriores (A100, H100, RTX 4090), lo que limita su portabilidad.
- Dependencia del runtime propietario Phylotic: el formato `.jane` y los borradores DMTP no son estándar y no se menciona exportación a GGUF, safetensors ni integración con vLLM.
- El modelo objetivo procede de una variante "abliterated", técnica que suele alterar la alineación y la distribución de seguridad; puede aumentar la probabilidad de respuestas no deseadas.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; la calidad se mide en un ledger interno de 154 ítems (85,1 % con K8V8), no en benchmarks públicos.
- Idiomas soportados: no disponible, por lo que no se puede garantizar cobertura multilingüe.
- La decodificación especulativa viene ligada a los artefactos DMTP del autor; la exactitud (TVD=0) se afirma de forma autoinformada.
- Licencia Apache-2.0 en la metadata del repositorio: permite uso comercial, pero conviene verificar la cadena de licencias de los pesos base y de la variante abliterated.
- Tamaño del repositorio (38,2 GB): el despliegue exige disco y ancho de banda considerables además de la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saddestmartian/Qwen4-35B-A3B-MDD
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador especulativo DMTP: https://huggingface.co/saddestmartian/Qwen4-35B-A3B-MDD-DMTP
- Repositorio del runtime Phylotic: https://github.com/saddestmartian/phylotic
