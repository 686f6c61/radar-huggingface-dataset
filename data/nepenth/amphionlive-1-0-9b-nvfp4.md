# nepenth/AmphionLive-1.0-9B-NVFP4

## Resumen

AmphionLive-1.0-9B-NVFP4 es una cuantizacion mixta NVFP4 + FP8 del modelo AmphionLive-1.0-9B, desarrollada por el usuario nepenth sobre el checkpoint base de AmphionLive. El modelo esta disenado para ejecutar voz full-duplex en tiempo real con tramas de 80 ms (menos de 65 ms por trama en regimen estable) en GPU NVIDIA Blackwell con ancho de banda de memoria limitado, como la DGX Spark / ASUS Ascent GX10 (GB10, SM121, 273 GB/s).

El problema que resuelve es concreto: el checkpoint FP8 upstream lee unos 11,4 GiB por paso del Thinker en una GB10, lo que situa la ejecucion full-duplex en unos 91,5 ms por trama, por encima del presupuesto de 80 ms. Al cuantizar las 32 capas del decodificador Qwen3.5 a NVFP4 (group_size=16) y el `lm_head` a FP8 (E4M3), el bundle baja a 6,93 GiB (unos 8,5 GiB residentes en GPU con CUDA graphs) y la ejecucion baja a 61,8 ms por trama p50 sin backlog.

La relevancia actual es que permite mantener la calidad de un 9B Qwen3.5 en un pipeline de voz en tiempo real sobre hardware Blackwell de gama compacta, con tiempos de primer texto y primer audio mejores que los del modelo 4B-FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer hibrido con Gated DeltaNet y atencion lineal), 32 capas de decodificador |
| Parametros totales | 5.497.696.768 (segun metadatos del Hub; el nombre comercial indica 9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (group_size=16) en proyecciones del decodificador; FP8 E4M3 per-tensor en `lm_head`; BF16/FP32 en proyecciones sensibles de Gated DeltaNet, `embed_tokens` y `DuplexHeads` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 7,4 GB) |

## Arquitectura y entrenamiento

El checkpoint deriva de AmphionLive/AmphionLive-1.0-9B (BF16), un modelo de la familia Qwen3.5 con 32 capas de decodificador. La arquitectura combina proyecciones de atencion estandar (`self_attn.{q,k,v,o}_proj`), proyecciones MLP (`mlp.{gate,up,down}_proj`) y modulos de atencion lineal Gated DeltaNet (`linear_attn.{in_proj_qkv,in_proj_z,out_proj}`), ademas de proyecciones de control sensibles (`linear_attn.conv1d`, `linear_attn.in_proj_a`, `linear_attn.in_proj_b`) que se mantienen en BF16/FP32. El vocabulario del `lm_head` es de 248.320 tokens con dimension 4096.

No se ha entrenado ni alterado ningun peso del modelo base: la unica transformacion es cuantizacion post-entrenamiento (PTQ) con NVIDIA ModelOpt 0.47.0 en modo `MIXED_PRECISION`, calibrada con 32 prompts de conversacion, resumen de voz y delegacion de herramientas del dominio. Las 32 capas del decodificador se cuantizan a NVFP4 con group_size=16 usando el backend FlashInfer CUTLASS SM121, mientras que el `lm_head` pasa a FP8 E4M3 por tensor (4,62 ms frente a 11,50 ms en BF16 con batch size 1 en GB10). Los `DuplexHeads` se conservan intactos en `duplex_heads.safetensors` con un contrato de frontend verificado por hash SHA-256.

## Capacidades

- Generacion de texto y razonamiento dentro de un pipeline de voz full-duplex.
- Salida de voz en tiempo real a 48 kHz mediante el componente Talker emparejado.
- Ejecucion full-duplex con tramas de 80 ms y sin backlog en regimen estable.
- Delegacion de herramientas mediante la etiqueta `<function=delegate>` (566 ms en QA).
- Modo de razonamiento integrado en el Thinker del pipeline AmphionLive.
- Soporte de cuantizacion mixta NVFP4/FP8 con backend `modelopt_mixed` en sglang.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo actua como Thinker en un pipeline full-duplex con tramas de 80 ms, manteniendo conversaciones fluidas con 61,8 ms por trama p50 y sin acumulacion de backlog, lo que permite interacciones naturales sin cortes.
- Agentes de voz con delegacion de herramientas: la ruta `<function=delegate>` (566 ms) permite que el asistente derive tareas a funciones externas durante una llamada, util en soporte telefonico automatizado.
- Despliegue en DGX Spark / ASUS Ascent GX10: con 8,53 GiB de huella en GPU y 273 GB/s de ancho de banda, el modelo cabe en un nodo GB10 y deja margen para el Talker y el ASR en streaming en un esquema de dos nodos.
- Atencion al cliente automatizada: el pipeline combina ASR en streaming (nemotron-3.5-asr-streaming-0.6b), Thinker y Talker, permitiendo conversaciones multi-turno con baja latencia de primer texto (469 ms) y primer audio (1.154 ms).
- Generacion de resumenes de voz y notas de reunion: la calibracion incluye prompts de resumen de voz, y el modelo conserva la calidad de un 9B Qwen3.5 frente a alternativas 4B.
- Evaluacion de cuantizacion en produccion: sirve como referencia para medir el impacto de NVFP4 + FP8 en tareas de voz frente al checkpoint FP8 upstream, con metricas comparadas publicadas.
- Prototipado de interfaces conversacionales en hardware Blackwell compacto: permite validar pipelines full-duplex sin necesidad de GPUs de datacenter como H100.

## Benchmarks y rendimiento

Resultados verificados en NVIDIA GB10 SM121 con despliegue en dos nodos (Thinker + Perception/Talker):

| Metrica | 9B-FP8 | 4B-FP8 | 9B-NVFP4 (este checkpoint) |
|---|---|---|---|
| Huella en GPU del Thinker | 11,97 GiB | 7,36 GiB | 8,53 GiB |
| QA `frame_ms_p50` (presupuesto 80 ms) | 91,5 ms (fuera de presupuesto) | 61,0-62,5 ms | 61,8 ms (0 backlog) |
| Tiempo hasta primer texto (QA) | 1.251 ms | 709 ms | 469 ms |
| Tiempo hasta primer audio (QA, 48 kHz) | 2.644 ms | 1.610 ms | 1.154 ms |
| Delegacion (`<function=delegate>`) | 1.583 ms | 497 ms | 566 ms |

No se han publicado resultados de benchmarks de tareas generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8,53 GiB residentes en GPU con CUDA graphs; bundle de pesos de 6,93 GiB (repo de 7,4 GB).
- GPU recomendadas: NVIDIA Blackwell SM100 / SM120 / SM121, en particular DGX Spark / ASUS Ascent GX10 (GB10, 273 GB/s). No es compatible con generaciones anteriores por el backend FP4 GEMM.
- Cabe en consumer GPU: no disponible; el requisito de SM100/SM120/SM121 restringe las opciones a Blackwell.
- Opciones de despliegue: sglang >= 0.5.22 con backend `flashinfer_cutlass` FP4 GEMM y `quantization="modelopt_mixed"`; requiere los parches sgl-project/sglang#58548 y AmphionTeam/amphionlive-sglang-omni#4. Se empareja con AmphionLive-1.0-Talker y nvidia/nemotron-3.5-asr-streaming-0.6b.
- Latencia y throughput: 61,8 ms por trama p50 en QA con 0 backlog; primer texto en 469 ms; primer audio en 1.154 ms; delegacion en 566 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Huella GPU Thinker | frame_ms_p50 | Licencia |
|---|---|---|---|---|---|
| AmphionLive-1.0-9B-FP8 | 9B (nombre comercial) | no disponible | 11,97 GiB | 91,5 ms | Apache-2.0 |
| AmphionLive-1.0-4B-FP8 | 4B (nombre comercial) | no disponible | 7,36 GiB | 61,0-62,5 ms | Apache-2.0 |
| AmphionLive-1.0-9B-NVFP4 | 5.497.696.768 (metadatos) | no disponible | 8,53 GiB | 61,8 ms | Apache-2.0 |

Frente al 9B-FP8, este checkpoint reduce la huella en 3,44 GiB y baja la latencia por trama de 91,5 ms a 61,8 ms, ademas de mejorar el primer texto (469 ms frente a 1.251 ms) y el primer audio (1.154 ms frente a 2.644 ms). Frente al 4B-FP8, iguala la latencia por trama pero mejora el primer texto (469 ms frente a 709 ms) y el primer audio (1.154 ms frente a 1.610 ms), con mayor huella (8,53 GiB frente a 7,36 GiB). La delegacion es ligeramente peor que en el 4B-FP8 (566 ms frente a 497 ms).

## Limitaciones y advertencias

- Requiere hardware NVIDIA Blackwell (SM100/SM120/SM121) y sglang >= 0.5.22 con el backend `flashinfer_cutlass`; no funciona en GPUs anteriores.
- Necesita dos parches upstream (sgl-project/sglang#58548 y AmphionTeam/amphionlive-sglang-omni#4) para cargar las escalas del `lm_head` cuantizado y habilitar `modelopt_fp4` / `modelopt_mixed`.
- Es un checkpoint cuantizado: pueden existir degradaciones de calidad frente al 9B en BF16, aunque no se han publicado metricas de calidad general en la informacion disponible.
- La cuantizacion se calibro con solo 32 prompts del dominio de voz y delegacion, por lo que el comportamiento fuera de ese dominio no esta verificado.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- El pipeline completo requiere componentes adicionales (Talker y ASR en streaming) y un contrato de frontend con hash verificado (`frontend_contract_sha256`); un desajuste de version puede romper la integracion.
- Licencia Apache-2.0 permisiva para uso comercial, con atribucion segun los ficheros LICENSE, NOTICE, LICENSE-MIMO.txt y NOTICE-BASE.txt.

## Enlaces

- Hugging Face: https://huggingface.co/nepenth/AmphionLive-1.0-9B-NVFP4
- Modelo base: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Checkpoint FP8 de referencia: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B-FP8
- Componente Talker: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Parche sglang: https://github.com/sgl-project/sglang/pull/58548
- Parche amphionlive-sglang-omni: https://github.com/AmphionTeam/amphionlive-sglang-omni/pull/4
