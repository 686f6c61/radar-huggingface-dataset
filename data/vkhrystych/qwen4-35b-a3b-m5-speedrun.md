# vkhrystych/Qwen4-35B-A3B-M5-Speedrun

## Resumen

Qwen4-35B-A3B-M5-Speedrun es una release optimizada para Apple Silicon del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen (Alibaba). El checkpoint, publicado por el usuario vkhrystych, no entrena el backbone desde cero ni lo modifica: parte de la cuantizacion 4-bit Q4_K_M de lmstudio-community y aplica una pila de optimizaciones de inferencia (kernels Metal 4, decodificacion especulativa con cabeza MTP autodestilada y compresion de la tabla Engram/PLE) para maximizar el rendimiento en un Mac Studio con M5 Max de 48 GB de memoria unificada.

El objetivo declarado es que el modelo completo (46.136 millones de parametros segun safetensors, aunque la model card cita 56.38B totales con 3B activos) quepa al 100% en la VRAM de GPU de un Mac de 48 GB, superando el umbral de working-set de Metal de 30.15 GB. Para ello reduce el repositorio a 28.87 GB (26.89 GiB) mediante cuantizacion 4-bit del backbone y compresion 2-bit de la tabla PLE, manteniendo la perplexity en 4.9966 y una tasa de acierto del 100% en una suite automatizada de 16 tareas.

La relevancia actual reside en que demuestra que un MoE de esta escala puede alcanzar 268-294 tokens por segundo en hardware de consumo Apple, con prefill de 4.849 tok/s en contexto de 4K, sin necesidad de GPUs de datacenter. Es un artefacto muy especializado en rendimiento para MLX, no un modelo generalista nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa y capas GDN (Gated DeltaNet), cabeza MTP integrada y tabla Engram/PLE |
| Parametros totales | 46.136.461.219 (safetensors); la model card cita 56,38B totales |
| Parametros activos | 3B (MoE con 256 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Backbone 4-bit g32; tabla Engram/PLE 2-bit g64 (ALS); versiones GGUF Q4_K_M disponibles en el modelo base |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (17 shards, libreria MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas, de las cuales 30 son GDN (Gated DeltaNet) y 10 son de atencion dispersa, con 256 expertos enrutados y solo 3B parametros activos por token. Incluye una tabla Engram/PLE de 160M x 128 entradas y una cabeza MTP (multi-token prediction) integrada en el bloque `blk.40`, que actua como drafter para decodificacion especulativa.

Este checkpoint concreto no reentrena el backbone: los shards 1 a 8 contienen los pesos 4-bit g32 exactos con la correccion de permutacion `perm32` en las value-heads GDN (fix R04). El shard 9 contiene la cabeza MTP autodestilada (R16 v3): solo los 52,01M parametros densos de `mtp.*` se destilaron durante 2 minutos en M5 Max con BPTT de atencion desplazada K=5, KL forward pura y QAT 4-bit con STE, sin tocar los 256 expertos enrutados de la MTP. La aceptacion condicional paso de 85/55/33/23/8% a 86/79/76/78/75/71% en k=1..6. Los shards 10 a 17 contienen la tabla Engram/PLE comprimida de 12,80 GB a 6,40 GB mediante minimos cuadrados alternados multihilo (ALS), con +1,82 dB de SQNR sobre min-max y una perdida de perplexity de solo -1,08% respecto al 4-bit.

## Capacidades

- Generacion de texto conversacional y continuacion de contexto largo (probado en QA de aguja en 4K).
- Razonamiento matematico (4 tareas de matemáticas en la suite de calidad).
- Generacion de codigo con tests unitarios ejecutables en Python (4 tareas).
- Razonamiento logico y recuperacion factual de conocimiento oscuro (12/12 en recall factual Engram).
- Decodificacion especulativa nativa mediante cabeza MTP autodestilada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac Studio con M5 Max: el checkpoint esta disenado para caber integramente en los 48 GB de memoria unificada y servir a 268-294 tok/s, lo que permite desplegar un MoE de 46B en una estacion de trabajo sin GPU dedicada.
- Asistentes de codigo en el escritorio: con 255-301 tok/s en tareas de codigo y matematicas segun la suite del autor, es adecuado para autocompletado y generacion de funciones en editores locales con latencia interactiva.
- QA sobre documentos largos: el prefill de 4.849 tok/s en contexto 4K y la ventana de contexto del modelo base (no especificada) permiten procesar contratos o informes y responder preguntas con recuperacion tipo needle.
- Prototipado de pipelines de decodificacion especulativa: la cabeza MTP autodestilada y los modos B/C con top_k ajustable sirven como banco de pruebas para investigar drafters y aceptacion condicional en MLX.
- Recuperacion factual en dominios especializados: la tabla Engram/PLE comprimida mantiene 12/12 en recall factual oscuro con perplexity 4,9966, util para asistentes de nicho que requieren conocimiento enciclopedico sin fine-tuning.
- Evaluacion comparativa de stacks de inferencia: el repositorio incluye scripts y benchmarks completos (llama-server, MLX tensorfold, modos A/B/C) que permiten reproducir y comparar吞吐 en Apple Silicon frente a GGUF por USB o NVMe.
- Servicio de chat multi-turno en local: el modelo base es conversacional y el checkpoint mantiene la calidad 16/16 de la suite, adecuado para prototipos de atencion al cliente en entornos sin conectividad.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en Apple M5 Max Mac Studio, 48 GB, decodificacion determinista:

| Configuracion | Decode medio (tok/s) | Aceleracion | Calidad 16 tareas | PPL teacher-forced |
|---|---:|---:|---:|---:|
| Baseline USB GGUF (llama-server 2.86.0) | 91,37 | 1,00x | no disponible | no disponible |
| Baseline NVMe (llama-server 2.86.0) | 99,22 | 1,09x | 15/16 | no disponible |
| Mejor llama-server (draft-mtp) | 116,80 | 1,28x | 15/16 | no disponible |
| MLX tensorfold v0.6.2 stock | 157,65 | 1,73x | 16/16 | 5,0977 (ref) |
| Mode A (lossless, 4-bit PLE) | 257,83 | 2,82x | 16/16 | 5,0977 (0,00%) |
| Mode B (top_k=7, alpha=0) | 268,21 | no disponible | 100% | 4,9966 |
| Mode C (top_k=6, alpha=0) | 294,66 (pico 354) | no disponible | no disponible | no disponible |

Prefill 4K en Mode C: 4.849 tok/s. En Mode A: 4.548 tok/s (TTFT 892 ms).

## Requisitos de hardware

- VRAM estimada: 26,89 GiB (28,87 GB) para el checkpoint completo en 4-bit con PLE 2-bit; por debajo del umbral de working-set de Metal de 30,15 GB.
- GPU recomendada: Apple M5 Max con 48 GB de memoria unificada (plataforma de referencia de los benchmarks).
- Cabe en GPU consumer: si, en Apple Silicon de gama alta con 48 GB o mas; no esta pensado para GPUs NVIDIA consumer.
- Opciones de despliegue: MLX (libreria nativa del checkpoint), kernels Metal 4 del repositorio del autor; el modelo base dispone de versiones GGUF para llama.cpp/llama-server y LM Studio.
- Latencia y throughput: 268-294 tok/s de decode medio, 354 tok/s de pico, 4.849 tok/s de prefill 4K, TTFT de 892-936 ms en M5 Max 48 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-M5-Speedrun | 46,1B totales / 3B activos | no disponible | Apache-2.0 | MLX safetensors | Optimizado para M5 Max, 268-294 tok/s |
| Qwen4-35B-A3B (base) | 56,38B totales / 3B activos | no disponible | Apache-2.0 | HF, GGUF, MLX | Modelo original sin optimizar |
| Qwen4-35B-A3B-GGUF (lmstudio-community) | 56,38B totales / 3B activos | no disponible | Apache-2.0 | GGUF Q4_K_M | Base de la conversion; 91-117 tok/s en el mismo hardware |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados; la model card indica `verified: false` en todas las metricas.
- Las cifras de parametros no coinciden entre el conteo de safetensors (46,1B) y la model card (56,38B); conviene validar el conteo real antes de dimensionar despliegues.
- El checkpoint esta atado a MLX y Apple Silicon; no es portable a CUDA sin reconversion.
- La compresion 2-bit de la tabla Engram/PLE introduce una perdida de perplexity de -1,08% respecto al 4-bit, aunque el autor la presenta como mejora neta por otros ajustes.
- La cabeza MTP autodestilada se entreno solo 2 minutos; su comportamiento fuera de la suite de 16 tareas no esta caracterizado.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de este checkpoint.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones del modelo base Qwen4 deben respetarse igualmente.
- El contexto maximo no se documenta; el benchmark de contexto largo solo cubre 4K tokens.

## Enlaces

- Hugging Face: https://huggingface.co/vkhrystych/Qwen4-35B-A3B-M5-Speedrun
- Repositorio del motor y benchmarks: https://github.com/vkhrystych/qwen4-m5-speedrun
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de referencia: https://huggingface.co/lmstudio-community/Qwen4-35B-A3B-GGUF
