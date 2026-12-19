# sfxnz/DeepSeek-V4.1-Flash-EXL3

## Resumen

DeepSeek-V4.1-Flash-EXL3 es un empaquetado cuantizado del modelo base `deepseek-ai/DeepSeek-V4.1-Flash`, publicado por el usuario sfxnz. Se trata de una cuantizacion EXL3 a 2,0 bits por peso (bpw) con codebook MCG, orientada a servir el modelo en configuraciones de memoria unificada limitada, concretamente en dos nodos NVIDIA DGX Spark (GB10) con tensor-parallel 2. El pack existe porque los pesos nativos en MXFP4/MXFP8 ocupan aproximadamente 511 GB y no caben en la memoria unificada de dos Spark.

La revision por defecto (`2.0bpw-mcg-viterbi-lmhead-mxfp8`) re-codifica los 46.080 tensores de expertos enrutados mediante Viterbi con tail-biting y ajuste de escalas (`refit_scales`), y mantiene el `lm_head` en MXFP8. El modelo base es un MoE (mezcla de expertos) de DeepSeek, aunque la model card del pack no detalla el numero total de parametros ni la longitud de contexto del modelo original.

Es relevante para desarrolladores que quieran ejecutar un modelo MoE de gran tamano en hardware local de gama alta (DGX Spark) sin recurrir a infraestructura de servidor, usando vLLM con el backend `vllm-exl3`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos); detalles completos del modelo base no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 2,0 bpw, codebook MCG (K=2); expertos enrutados en 2,0 bpw; `lm_head` en MXFP8; resto de tensores en dtypes originales |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos del modelo); `vllm-exl3` es AGPL-3.0 |
| Formato de pesos | safetensors (48 shards: `model-00001-of-00048` a `model-00048-of-00048`); tamano en disco ~357 GB (333 GiB); repo 502,3 GB |

## Arquitectura y entrenamiento

El modelo base es `deepseek-ai/DeepSeek-V4.1-Flash` (commit `dba1be0a40aa45a94ad051997016db3960a90277`), un modelo MoE de DeepSeek. La model card del pack no documenta la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica del pack reside en la cuantizacion: los 46.080 tensores de expertos enrutados se re-codifican desde el formato MXFP4 original mediante `exllamav3` 1.5.1 con Viterbi tail-biting y `refit_scales`, manteniendo el formato MCG K=2 a 2,0 bpw. Segun la model card, el error relativo medio baja de 0,378 a 0,262. El `lm_head` se codifica en MXFP8 (`model-00043`). Las tablas Engram permanecen en NVMe durante el servicio. La decodificacion especulativa (DSpark-3) se usa en configuracion de referencia para acelerar la inferencia.

## Capacidades

- Generacion de texto en modo autoregresivo con decodificacion greedy y con temperatura (la model card reporta mediciones a temperatura 0,2).
- Razonamiento y matematicas: se reportan resultados en GSM8K-100 (97/97) y MMLU (206/204 sobre 4x57).
- Soporte de tool calling / function calling: se reporta exactitud de argumentos en tool calls (88/88).
- Capacidad de vision: la configuracion de referencia indica "vision on", lo que sugiere soporte multimodal en el modelo base.
- Modo de decodificacion especulativa (DSpark-3) con capturas de cudagraph emparejadas.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Inferencia local en 2x DGX Spark: el pack esta disenado especificamente para servir el modelo con tensor-parallel 2 en dos nodos GB10, donde los pesos nativos (511 GB) no caben en la memoria unificada. Se usa con vLLM y el backend `vllm-exl3`.
- Generacion de prosa interactiva: con concurrencia 1, el pack reporta 50,41 tok/s de decodificacion en prosa y TTFT p50 de 0,23 s, adecuado para asistentes conversacionales en local.
- Generacion estructurada: con concurrencia 1 alcanza 84,20 tok/s y con concurrencia 2, 156,29 tok/s agregados, lo que lo hace apto para pipelines de salida estructurada (JSON, tool calls) en produccion local.
- Agentes con tool calling: la model card reporta 88/88 de exactitud en argumentos de tool calls, por lo que es adecuado para agentes que invocan funciones con parametros precisos.
- Evaluacion de tecnicas de cuantizacion: el pack documenta comparativas entre revisiones (Viterbi vs no Viterbi, MXFP8 en lm_head, MUL1 vs MCG), util para investigadores que estudian el impacto de la cuantizacion extrema en modelos MoE.
- Razonamiento matematico y de conocimiento: los resultados en GSM8K-100 y MMLU permiten usarlo en tareas de resolucion de problemas y preguntas de conocimiento en entornos con recursos limitados.
- Servicio con tablas Engram en NVMe: para escenarios donde la memoria es critica, las tablas Engram se mantienen en almacenamiento NVMe durante el servicio, liberando memoria unificada.

## Benchmarks y rendimiento

Resultados reportados en la model card (2x DGX Spark, ronda 36, revision `2.0bpw-mcg-viterbi-lmhead-mxfp8`):

| Metrica | Viterbi (actual) | Revision anterior (`2.0bpw-mcg-lmhead-mxfp8`) |
|---|---|---|
| NLL teacher-forced (40 pasajes fijos) | 0,139 nats/token | 0,243 nats/token (-42%, 39 de 40 pasajes mejores) |
| GSM8K-100 | 97/97 | 95/94 |
| MMLU 4x57 | 206/204 | 196/198 |
| Tool-call exact args | 88/88 | 84/88 |
| Error relativo medio (expertos) | 0,262 | 0,378 |

Rendimiento de decodificacion (streamed greedy, 200 tokens de completado, 9 ejecuciones de dos boots identicos):

| Fase | Concurrencia | Decode tok/s (mediana por stream) | Agregado tok/s | TTFT p50 |
|---|---:|---:|---:|---:|
| prose | 1 | 50,41 | 50,39 | 0,23 s |
| prose | 2 | 41,57 | 81,02 | 0,25 s |
| structured | 1 | 84,20 | 84,18 | 0,21 s |
| structured | 2 | 78,17 | 156,29 | 0,23 s |
| lail_prose | 1 | 42,58 | 42,58 | 0,32 s |

Medicion L.A.I.L prose (512 tokens, temperatura 0,2): 42,58 tok/s (n=20). La model card indica que el tiempo de decodificacion por paso no cambia entre revisiones; la velocidad solo varia por la aceptacion especulativa (prose_long +7,0%, L.A.I.L prose -2,4% en la comparativa).

## Requisitos de hardware

- VRAM/memoria unificada estimada: el pack ocupa ~357 GB (333 GiB) en disco; los pesos nativos MXFP4/MXFP8 ocupan ~511 GB y no caben en 2x DGX Spark UMA. El pack esta disenado para 2x NVIDIA DGX Spark (GB10) con tensor-parallel 2.
- GPU recomendadas: 2x NVIDIA DGX Spark (GB10). No se documentan otras configuraciones.
- Consumer GPU: no cabe en GPU de consumo convencionales; requiere memoria unificada de dos nodos Spark.
- Opciones de despliegue: vLLM con backend `vllm-exl3` (AGPL-3.0), mediante el recetario `sfxnz/DeepSeek-V4.1-Flash-EXL3-vLLM-2x-DGX-Spark` (clonar, construir imagen en ambos nodos, ejecutar `./run.sh`). El pool de KV configurado en las mediciones es de 8 GiB.
- Latencia y throughput: TTFT p50 entre 0,21 y 0,32 s; throughput de 42,58 a 156,29 tok/s segun fase y concurrencia (ver tabla de benchmarks).
- Almacenamiento: los dos shards Engram ocupan ~95 GiB cada uno y deben permanecer accesibles en NVMe; es necesario mantener xet de Hugging Face activado (`HF_HUB_DISABLE_XET` no debe definirse).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-EXL3 (este pack) | no disponible (MoE) | no disponible | GSM8K-100 97/97; MMLU 206/204; 50,41 tok/s prose conc. 1 | MIT (pesos); vllm-exl3 AGPL-3.0 | Hugging Face, ~357 GB en disco |
| deepseek-ai/DeepSeek-V4.1-Flash (base, MXFP4/MXFP8) | no disponible | no disponible | referencia del pack | MIT | Hugging Face, ~511 GB |
| sfxnz/DeepSeek-V4.1-Flash-1214-EXL3 | no disponible | no disponible | no disponible | MIT | Hugging Face |
| sfxnz/DeepSeek-V4.1-Flash-1017-EXL3 | no disponible | no disponible | no disponible | MIT | Hugging Face |
| sfxnz/GLM-5.3-Flash-EXL3-4bpw | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos de parametros, contexto ni benchmarks frente a modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma del modelo base.
- La longitud de contexto y el numero de parametros del modelo base no estan disponibles en la informacion proporcionada; deben consultarse en la model card de `deepseek-ai/DeepSeek-V4.1-Flash`.
- Restriccion de licencia: los pesos son MIT, pero `vllm-exl3` es AGPL-3.0 y la imagen del recetario lo clona en el build; el uso comercial debe revisar las obligaciones de AGPL-3.0.
- El pack solo esta validado para 2x DGX Spark (GB10) con tensor-parallel 2; no se documenta soporte en otras plataformas.
- Requiere mantener xet de Hugging Face activado y no definir `HF_HUB_DISABLE_XET`; los shards Engram (~95 GiB cada uno) deben residir en NVMe durante el servicio.
- La cuantizacion a 2,0 bpw es agresiva: la model card advierte de que subir bits sin calibrar (MUL1 + p2b `cb=2`) degrada la decodificacion de prosa (23,52 vs 27,98) y que un swap solo del pack sin `cb=2` pierde la ruta fusionada. Se recomienda permanecer en K=2 y calibrar antes de aumentar bits.
- El tiempo de decodificacion por paso no mejora con la revision Viterbi; las ganancias de velocidad dependen de la aceptacion especulativa y pueden ser negativas en algunos flujos (L.A.I.L prose -2,4%).
- El modelo es de generacion de texto; no se documentan capacidades de audio ni modo thinking.

## Enlaces

- Hugging Face: https://huggingface.co/sfxnz/DeepSeek-V4.1-Flash-EXL3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Recetario (GitHub): https://github.com/sfxnz/DeepSeek-V4.1-Flash-EXL3-vLLM-2x-DGX-Spark
- Todos los recetarios: https://github.com/sfxnz/spark-recipes
- Telemetria de cluster: https://github.com/sfxnz/sparkline
- Coleccion 2x DGX Spark EXL3 Packs: https://huggingface.co/collections/sfxnz/2-dgx-spark-exl3-packs-6b266bba41fe0c498ab002dd
- Otros packs EXL3: https://huggingface.co/sfxnz/DeepSeek-V4.1-Flash-1214-EXL3 · https://huggingface.co/sfxnz/DeepSeek-V4.1-Flash-1017-EXL3 · https://huggingface.co/sfxnz/GLM-5.3-Flash-EXL3-4bpw
- X: https://x.com/sfxnz
