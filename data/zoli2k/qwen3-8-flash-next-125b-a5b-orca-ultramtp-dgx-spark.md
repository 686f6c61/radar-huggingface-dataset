# Zoli2k/Qwen3.8-Flash-Next-125B-A5B-Orca-UltraMTP-DGX-Spark

## Resumen

Qwen3.8-Flash-Next-125B-A5B-Orca-UltraMTP-DGX-Spark es un paquete de optimizacion no destructivo publicado por Zoli2k sobre el checkpoint cuantizado en INT4 `azampatti/Qwen3.8-Flash-Next-125B-A5B-INT4-AutoRound`, derivado de la familia Qwen3.8-Flash-Next. El modelo base es un Mixture of Experts de 125.000 millones de parametros totales con aproximadamente 5.000 millones activos (A5B), y este repositorio anade capas de superposicion cuantizadas, un drafter MTP (multi-token prediction) en INT4 y un kernel Triton para la proyeccion "Orca", todo orientado a ejecutar el modelo en una unica NVIDIA DGX Spark (GB10, `sm_121a`, 121 GiB de LPDDR5X unificada).

La relevancia del proyecto es practica: demuestra que un MoE de 125B con cuantizacion INT4 puede servirse en un dispositivo de escritorio con memoria unificada, alcanzando 74,5 tokens/s en generacion con un solo usuario y hasta 148,9 tokens/s con cinco peticiones concurrentes, segun los benchmarks publicados por el autor. El repositorio incluye recetas de despliegue para `vllm-node-b12x` y `sparkrun`, y una pila de decodificacion especulativa MTP con profundidad adaptativa al tamano de lote.

El proyecto esta bajo licencia Apache 2.0 y su tamano de repositorio es de 3,4 GB, ya que solo contiene las superposiciones y scripts, no los pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con capas GDN y QSA, MTP nativo y HyperConnections (GatedResidual) |
| Parametros totales | 125.000 millones (125B) |
| Parametros activos | aproximadamente 5.000 millones (A5B) |
| Longitud de contexto | 262.144 tokens maximos declarados; benchmarks hasta 100.000 tokens de profundidad |
| Tipos de cuantizacion | INT4-g32 (GPTQ `uint4b8` grupo 32, kernels Marlin), FP8 E4M3FN (HyperConnections y KV cache), BF16 (pesos residuales de `fc_embedding`/`fc_hidden`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (superposiciones) + checkpoint base en shards safetensors de 70 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo Mixture of Experts con 512 expertos enrutados por capa y `top_k=5` en el modelo objetivo (el drafter MTP usa `top_k=10`). Incorpora capas GDN (gated delta network) y QSA, ademas de 48 capas con HyperConnections de tipo GatedResidual. El checkpoint base esta cuantizado en INT4 mediante AutoRound, y sobre el se aplican tres superposiciones no destructivas: (1) todas las 300 proyecciones lineales objetivo (GDN `in_proj_qkv`/`in_proj_z`/`out_proj`, QSA `q/k/v/o_proj` y `shared_expert.{gate,up,down}_proj`) pasan a INT4-g32 con kernels Marlin, con un SQNR medio de 19,63 dB y coseno minimo de 0,9897, reduciendo el trafico de pesos en DRAM en 1.327,9 MB por paso; (2) el drafter MTP nativo se cuantiza a INT4-g32 (512 expertos enrutados, SQNR medio 20,39 dB; 7 proyecciones densas del decoder MTP, SQNR medio 18,24 dB), reduciendo su tamano de 5,21 GB en BF16 a 1,56 GB; y (3) las 200 proyecciones HyperConnection se cuantizan en linea a FP8 E4M3FN con alineacion de 64 filas (SQNR 32 dB, coseno 0,99965), lo que acelera entre 1,90 y 1,91 veces respecto a BF16 en GB10.

La decodificacion especulativa usa MTP con profundidad adaptativa por lote (`[[1,1,5],[2,2,3],[3,5,3],[6,16,2]]`), de modo que K=5 con un usuario, K=3 con 2-5 peticiones y K=2 con 6-16 peticiones. El `lm_head` del drafter se recorta de 248.320 a 65.536 columnas (82,5 MiB frente a 315 MiB) con `VLLM_MTP_DRAFT_SCALE=2.5`, manteniendo la verificacion sobre el vocabulario completo. Se usa `block_size=4032` (48x84) para alinear el cache de prefijos Mamba con las capas QSA, KV cache en FP8 con capacidad de 1.069.932 tokens, y `max_num_batched_tokens=12288`. La proyeccion Orca (eliminacion de la direccion de rechazo) se implementa en un unico kernel Triton fusionado que tarda 0,17 ms por paso en las 96 capas, frente a 2,28 ms en PyTorch eager.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto de hasta 262.144 tokens.
- Razonamiento de multiples pasos y modo de pensamiento (etiquetas think, segun la familia Qwen3).
- Generacion de codigo: el autor reporta comprobaciones deterministas de codigo (Dijkstra en Python a 97,6 tokens/s con un usuario).
- Matematicas: comprobaciones deterministas a 99,7 tokens/s con un usuario.
- Decodificacion especulativa MTP integrada con verificacion sin perdida (rechazo por bloques sobre el vocabulario completo).
- Modo "Orca" sin restricciones (`ORCA=1`): proyeccion de la direccion de rechazo en 0,17 ms por paso mediante kernel Triton fusionado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente; el modelo base Qwen3.8-Flash-Next es de la familia Qwen3, pero no se confirma en la ficha.
- Capacidades multilingues: no disponibles.
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia en un unico DGX Spark: el stack completo (superposiciones INT4, HyperConnections FP8, KV cache FP8) cabe en 121 GiB de memoria unificada con 10-12 GiB libres, permitiendo servir el MoE de 125B en un dispositivo de escritorio sin GPU de centro de datos.
- Atencion al cliente con contexto largo: con 262.144 tokens de contexto y 1.069.932 tokens de capacidad de KV cache en FP8, el modelo puede mantener conversaciones multi-turno con historiales extensos o documentos adjuntos completos sin truncar.
- Generacion de codigo en produccion: los kernels Marlin INT4-g32 sobre las 300 proyecciones lineales reducen el trafico de pesos en 1.327,9 MB por paso, lo que hace viable la generacion de codigo a 74,5-83 tokens/s con un usuario en hardware consumer.
- Razonamiento matematico y resolucion de problemas: las comprobaciones deterministas del autor muestran 99,7 tokens/s en tareas de matematicas con un usuario, adecuado para pipelines de evaluacion o asistencia en calculo simbolico.
- Procesamiento de documentos largos (hasta 100K tokens): los benchmarks muestran que hasta 100K de profundidad con 1-5 peticiones concurrentes el modelo funciona sin preemption del KV cache (669,5-746,6 tokens/s de prefill y 83-109 tokens/s de generacion).
- Despliegue con decodificacion especulativa adaptativa: con lotes de 2-5 peticiones el drafter MTP con K=3 alcanza 148,9 tokens/s, util para servidores de inferencia con concurrencia moderada.
- Modo sin restricciones (Orca): para investigacion sobre alineacion y direcciones de rechazo, el kernel Triton fusionado aplica la proyeccion en 0,17 ms por paso sin coste apreciable.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye cuantizadores puros en Python/NumPy y superposiciones separadas, lo que permite reproducir y comparar SQNR, coseno y rendimiento por componente.

## Benchmarks y rendimiento

Resultados oficiales del autor con `sparkrun benchmark` (`llama-benchy 0.4.0`, `pp=2048`, `tg=128`, `prefix_caching=true`, `runs=3`, envio `sub1798294764166` a Spark Arena), en una unica DGX Spark:

| Profundidad | Concurrencia | pp2048 (t/s) | tg128 (t/s) | TTFR (ms) |
|---:|---:|---:|---:|---:|
| 0 | 1 | 1.990,7 | 74,5 | 1.031,4 |
| 0 | 2 | 2.099,5 | 115,8 | 1.908,3 |
| 0 | 5 | 2.230,4 | 147,1 | 4.427,7 |
| 0 | 10 | 2.282,3 | 132,5 | 8.118,9 |
| 4.096 | 1 | 1.858,6 | 75,0 | 1.103,8 |
| 4.096 | 5 | 2.105,1 | 144,2 | 4.703,6 |
| 8.192 | 1 | 1.782,7 | 82,1 | 1.150,8 |
| 8.192 | 5 | 2.043,6 | 148,9 | 4.841,1 |
| 16.384 | 1 | 1.658,8 | 75,9 | 1.237,2 |
| 16.384 | 5 | 1.882,4 | 148,1 | 5.256,9 |
| 32.768 | 1 | 1.452,7 | 74,6 | 1.411,8 |
| 32.768 | 5 | 1.662,2 | 139,1 | 5.959,6 |
| 65.535 | 1 | 1.142,6 | 65,6 | 1.794,7 |
| 65.535 | 5 | 1.284,6 | 105,7 | 7.299,5 |
| 65.535 | 10 | 69,1 | 4,5 | 162.653,0 |
| 100.000 | 1 | 669,5 | 83,0 | 3.060,9 |
| 100.000 | 5 | 746,6 | 105,7 | 13.098,1 |
| 100.000 | 10 | 48,5 | 3,4 | 225.871,8 |

Notas del autor: a profundidades de 65K-100K con concurrencia 10 (655K-1,02M tokens totales) se dispara la preemption del KV cache y la recomputacion bajo `kv_cache_bytes=20g`; todas las tareas con 1-5 peticiones hasta 100K y con 10 peticiones hasta 32K corren sin preemption. Verificaciones adicionales: 97,6 tokens/s en Dijkstra en Python y 99,7 tokens/s en matematicas con un usuario, y proyeccion Orca en 0,17 ms por paso. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint base en INT4 ocupa aproximadamente 70 GB en shards; las superposiciones anaden 1,82 GB (lado objetivo) y 1,56 GB (MTP), mas 0,67 GiB de HyperConnections FP8. El despliegue completo cabe en 121 GiB de memoria unificada con 10-12 GiB libres segun el autor.
- GPU objetivo: NVIDIA DGX Spark (GB10, `sm_121a`, 121 GiB LPDDR5X unificada). No se documenta soporte para A100, H100 ni RTX 4090 en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; el stack esta disenado especificamente para GB10 y los kernels Marlin/FP8/triton asumen esa arquitectura.
- Opciones de despliegue: `vllm` (libreria declarada) con contenedor modificado `vllm-node-b12x`, y receta `sparkrun`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFR de 1.031,4 ms con un usuario a profundidad 0; throughput de generacion de 74,5 tokens/s (1 usuario) hasta 148,9 tokens/s (5 usuarios) segun la tabla de benchmarks.
- Capacidad de KV cache: 1.069.932 tokens en FP8 (4,08x sobre el contexto maximo de 262.144), con `kv_cache_bytes=20g`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-125B-A5B-Orca-UltraMTP-DGX-Spark | 125B totales / ~5B activos | 262.144 tokens | Apache 2.0 | Hugging Face (repo de superposiciones) |
| azampatti/Qwen3.8-Flash-Next-125B-A5B-INT4-AutoRound | 125B totales / ~5B activos | no disponible | no disponible | Hugging Face (modelo base) |
| Qwen3.8-Flash-Next-125B-A5B (familia original) | 125B totales / ~5B activos | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa de calidad.

## Limitaciones y advertencias

- El repositorio contiene solo superposiciones y scripts (3,4 GB); los pesos completos del modelo base (aproximadamente 70 GB) deben descargarse por separado desde `azampatti/Qwen3.8-Flash-Next-125B-A5B-INT4-AutoRound`.
- El stack esta disenado y verificado exclusivamente para NVIDIA DGX Spark (GB10, `sm_121a`); no hay garantia de funcionamiento en otras GPU.
- Con 10 peticiones concurrentes y profundidades de 65K-100K tokens se produce preemption del KV cache y recomputacion, con caidas drasticas de rendimiento (4,5 y 3,4 tokens/s de generacion).
- La cuantizacion INT4-g32 introduce perdida de precision (SQNR medio 19,63 dB en el lado objetivo, 18,24 dB en las proyecciones densas del MTP); no se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K) que cuantifiquen el impacto.
- El modo Orca (`ORCA=1`) elimina la direccion de rechazo del modelo; su uso en produccion puede comprometer las salvaguardas de seguridad y alineacion del modelo base.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni restricciones adicionales de la licencia Apache 2.0 mas alla de las estandar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 26 de diciembre de 2026; no hay validacion independiente de los resultados publicados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/Zoli2k/Qwen3.8-Flash-Next-125B-A5B-Orca-UltraMTP-DGX-Spark
- Modelo base: https://huggingface.co/azampatti/Qwen3.8-Flash-Next-125B-A5B-INT4-AutoRound
- Envio de benchmark en Spark Arena: `sub1798294764166` (referenciado en la model card, sin URL directa en la informacion proporcionada)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
