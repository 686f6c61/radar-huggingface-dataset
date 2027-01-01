# rpxlabs/GLM-5.4-PhaetonQ-3.5bpw

## Resumen

GLM-5.4-PhaetonQ-3.5bpw es una cuantizacion pre-fragmentada en tensor parallelism (TP=4) del modelo base zai-org/GLM-5.4, publicada por rpxlabs. El checkpoint reduce el modelo original a 3,5 bits por peso (bpw) mediante el esquema PhaetonQ, que combina rotacion de Hadamard por bloques de 128 con cuantizacion PQ3/PQ4 y asignacion mixta de bits guiada por informacion de Fisher. El resultado ocupa 351,75 GB en total (81,90 GiB por rango), repartidos en cuatro ficheros `.pqw` autocontenidos.

La arquitectura subyacente es `glm_loop`: una variante MoE de 78 capas con atencion MLA y DSA que alcanza 106 capas efectivas mediante bucle, e incluye un drafter especulativo MTP nativo en la capa 78. El objetivo declarado del checkpoint es ejecutarse sobre cuatro nodos NVIDIA DGX Spark (GB10, sm_121a) conectados mediante un anillo RoCEv2 dual-rail sin conmutador, usando el servidor Phaeton. Es relevante porque demuestra despliegue multi-nodo de un modelo MoE de gran escala en hardware de escritorio/estacion de trabajo, con perfiles documentados de 16 x 8K y 2 x 64K de contexto.

La licencia es MIT y el repositorio esta orientado exclusivamente a ese entorno de cuatro Spark; no se proporcionan pesos en formato estandar (safetensors o GGUF) ni datos de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `glm_loop`: MLA + DSA + MoE, 78 capas en bucle (106 capas efectivas), con capa MTP 78 para decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 64K con `--kv-fp8` y anillo SWA Cycle-1; perfil documentado 16 x 8K y 2 x 64K |
| Tipos de cuantizacion | PhaetonQ 3,5 bpw: PQ3/PQ4 rotados con Hadamard (block-128, group_size=128), LDLQ ponderado por Hessiana, shrinkage empírico-bayesiano (damp_rel=0.05, shrink_mult=2.0), atencion en PQ4, capa 0 en bf16 conservada, MTP en capa 78 preservada |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.pqw` propio de PhaetonQ, pre-fragmentado en 4 rangos (`rank0.pqw`–`rank3.pqw`), 351,75 GB totales (81,90 GiB por rango) |

## Arquitectura y entrenamiento

El modelo base es GLM-5.4 de zai-org, sobre la arquitectura `glm_loop` de 78 capas con atencion multi-cabeza latente (MLA) y atencion dispersa (DSA), combinada con capas MoE y ejecutada en bucle para obtener 106 capas efectivas. Incluye una capa MTP (multi-token prediction) en la posicion 78 que actua como drafter especulativo nativo, configurable con `--mtp-k 1..3`.

La cuantizacion PhaetonQ a 3,5 bpw aplica una rotacion de Hadamard por bloques de 128 antes de cuantizar, seguida de LDLQ ponderado por la Hessiana con encogimiento empirico-bayesiano, y una asignacion mixta de bits entre PQ3 y PQ4 guiada por informacion de Fisher. Se conserva la capa 0 en bf16, la atencion se cuantiza en PQ4 y la capa MTP 78 se preserva integra para mantener la decodificacion especulativa. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en dominios de prosa, codigo y matematicas (evaluados por separado en los benchmarks del autor).
- Salida en JSON estricto y tool calling, verificados en 5/5 pruebas de Strict JSON, Tool Calling y Anthropic.
- Recuperacion de informacion en contexto largo (3/3 pruebas de needles con `--kv-fp8`).
- Decodificacion especulativa multi-token mediante MTP nativo (`--mtp-k 1..3`).
- Cache de prefijo con aciertos reportados de 99,9% a 16K.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia de gran modelo en clúster de escritorio: despliegue de un MoE de 351,75 GB repartido en 4 x DGX Spark con TP=4, apto para equipos que no disponen de nodos H100/A100 y necesitan ejecutar un modelo de esta escala en local.
- Atencion al cliente de alta concurrencia: el perfil `16 x 8K` con 16 slots simultaneos y acierto de cache de prefijo del 99,9% a 16K permite servir 16 conversaciones en paralelo con prompts de sistema reutilizados.
- Analisis de documentos extensos: el perfil `2 x 64K` con `--kv-fp8` y anillo SWA soporta dos sesiones de 64K tokens, adecuado para resumen y preguntas sobre contratos, informes o codebases completos.
- Generacion de codigo asistida: con decodificacion a 26,73 tok/s en modo coding (`c=1`) y soporte de tool calling, sirve para autocompletado y agentes de edicion de codigo en entornos con conectividad limitada a la nube.
- Pipelines de razonamiento matematico: 31,67 tok/s en modo math (`c=1`), adecuado para resolucion de problemas paso a paso con decodificacion especulativa activa.
- Servicios con salida JSON estricta: 32,28–35,07 tok/s en Strict JSON y 5/5 en pruebas de tool calling, apto para backends de agentes que requieren respuestas estructuradas verificables.
- Procesamiento batch con reutilizacion de prefijo: la cache de prefijo a 16K con 141,6x de aceleracion reduce el coste de tareas repetitivas sobre el mismo documento.

## Benchmarks y rendimiento

Mediciones verificadas por el autor sobre 4 x NVIDIA DGX Spark con Phaeton, `--kv-fp8` y `--mtp-k 3`:

| Metrica | Resultado |
|---|---:|
| Prefill en frio — 4K / 16K / 60K | 681,7 / 681,1 / 650,0 tok/s |
| Acierto de cache de prefijo a 16K | 141,6x (223,6 ms, 99,9% de acierto) |
| Decodificacion `c=1` — prosa / coding / math / JSON estricto | 22,07 / 26,73 / 31,67 / 32,28–35,07 tok/s |
| Decodificacion agregada `c=16` (batch uniforme) | 91,76 e2e / 94,93 pure decode tok/s |
| Calidad y correccion | 10/10 QA, 5/5 Strict JSON / Tool Calling / Anthropic, 3/3 needles |
| RAM libre por Spark (`16 x 8K`) | 22–23 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 351,75 GB totales en pesos (81,90 GiB por rango TP=4). Con el perfil `16 x 8K` quedan 22–23 GiB de RAM libres por Spark; el perfil `2 x 64K` requiere `--kv-fp8` y el anillo SWA Cycle-1.
- GPU objetivo: 4 x NVIDIA DGX Spark (GB10, sm_121a) con interconexion dual-rail 200G ConnectX-7 RoCEv2 sin conmutador.
- Consumer GPU: no cabe en una GPU de consumo individual; el checkpoint esta disenado para el reparto TP=4 en cuatro nodos.
- Opciones de despliegue: servidor Phaeton mediante `~/ai/phaeton/scripts/start-glm54.sh`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: prefill 681,7 tok/s a 4K y 650,0 tok/s a 60K; decodificacion `c=1` entre 22,07 y 35,07 tok/s segun el tipo de tarea; 91,76 tok/s agregados con `c=16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-PhaetonQ-3.5bpw (este) | no disponible (MoE, 78 capas en bucle) | hasta 64K en perfil `2 x 64K` | prefill 681,7 tok/s a 4K; decode 22,07–35,07 tok/s `c=1`; 91,76 tok/s `c=16` | MIT | Hugging Face, orientado a 4 x DGX Spark |
| zai-org/GLM-5.4 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint esta pre-fragmentado para exactamente cuatro nodos DGX Spark con TP=4; no es directamente utilizable en un unico nodo ni en configuraciones de tensor parallelism distintas.
- El formato `.pqw` y el servidor Phaeton son especificos del autor; la compatibilidad con otros motores de inferencia (vLLM, llama.cpp, TGI) no esta documentada.
- La cuantizacion a 3,5 bpw introduce perdida de precision respecto al modelo base; no se publican evaluaciones de calidad frente al GLM-5.4 original en tareas estandar.
- El perfil de contexto largo (64K) exige `--kv-fp8` y el anillo SWA Cycle-1, con solo dos slots concurrentes.
- El rendimiento `c=1` (22,07–35,07 tok/s) puede resultar limitado para aplicaciones interactivas de baja latencia.
- No se declaran idiomas soportados ni sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion inherente al modelo base y a la cuantizacion; las pruebas de calidad del autor (10/10 QA, 3/3 needles) son de muestra reducida.
- El numero de descargas y likes es 0 y el repositorio se creo el 2027-01-01, por lo que no hay validacion externa de la comunidad.
- La licencia es MIT segun la model card, pero se remite a `LICENSE` en el repositorio para los terminos completos de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/rpxlabs/GLM-5.4-PhaetonQ-3.5bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Paper, blog, repositorio de Phaeton o demos: no disponibles en la informacion proporcionada.
