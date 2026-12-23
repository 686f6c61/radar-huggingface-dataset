# tomsarihan/dsv41-sparks-playbook-test

## Resumen

DeepSeek-V4.1-Flash-1214 es un modelo de lenguaje de tipo Mixture of Experts (MoE) de aproximadamente 255.000 millones de parametros desarrollado por DeepSeek, publicado en diciembre de 2026. La ficha disponible no documenta el modelo original, sino un despliegue comunitario concreto: la cuantizacion EXL3 v3 (`mul1`) a 2,92 bits por peso realizada por Mia-AiLab, servida sobre dos nodos NVIDIA DGX Spark (GB10, 128 GB de memoria unificada cada uno) mediante el motor TensorFold en modo tensor-parallel (TP=2).

El despliegue resulta relevante porque demuestra que un MoE de ~255B puede servirse en hardware de escritorio de gama alta (dos DGX Spark) con decodificacion especulativa DSpark, tablas Engram FP8 transmitidas desde NVMe con `O_DIRECT` y una API compatible con OpenAI y Anthropic en `http://<head>:8888/v1`. El autor del repositorio reporta 55,4-57,5 tok/s por stream a concurrencia 1, 130,2 tok/s agregados a concurrencia 4 y un 92,5 % (37/40) en una porcion de SWE-bench Pro.

La informacion disponible procede integramente de la model card del repositorio `tomsarihan/dsv41-sparks-playbook-test`, que actua como guia de despliegue y banco de pruebas, no como ficha oficial del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con tablas Engram FP8; motor TensorFold (Zig, `sm_121`) con tensor-parallel TP=2 |
| Parametros totales | ~255.000 millones |
| Parametros activos | no disponible |
| Longitud de contexto | 1 M tokens por stream (pool KV FP8 MLA de 1,5 M tokens compartidos, 4 streams) |
| Tipos de cuantizacion | EXL3 v3 (`mul1`) a 2,92 bpw; tablas Engram en FP8; KV en FP8 MLA |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | 41 shards EXL3 (checkpoint ~199 GiB); shards 47-48 oficiales en FP8 para Engram; cache AOT `prepared` de ~101 GiB |

## Arquitectura y entrenamiento

El modelo base es un MoE de ~255.000 millones de parametros con tablas Engram en FP8. La model card no detalla el numero de expertos, los parametros activos por token, el volumen de tokens de entrenamiento ni si hubo RLHF o DPO; todos esos datos figuran como no disponibles. Si se documenta que las tablas Engram oficiales ocupan ~189 GiB en FP8 y se transmiten por streaming desde NVMe con `O_DIRECT`, empaquetadas por rango mediante `tf-dsv41-engram-pack` a partir de los shards 47-48 de `deepseek-ai/DeepSeek-V4.1-Flash-1214` (revision `1589ebaa`).

La cuantizacion EXL3 v3 (`mul1`) de Mia-AiLab promedia 2,92 bpw y declara una evaluacion de calidad sobre 123 conversaciones retenidas de 4K tokens: KL 0,01014, Top-1 97,13 % y perplejidad 2,3252 frente a 2,3318 del modelo fuente, con calibracion `cal_v3.1` y `SHA256SUMS` incluidos. El motor TensorFold implementa decodificacion especulativa DSpark con una tasa de aceptacion aproximada del 55 % y genera en el primer arranque una cache AOT de programa de ~101 GiB a partir de activos de 527 MB. El transporte entre rangos es dual-rail ConnectX-7 RoCEv2 punto a punto con MTU 9000.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con etiquetas think; la model card menciona que el modo thinking viene activado por defecto.
- Resolucion de tareas de ingenieria de software en entornos de agente: el despliegue evalua mini-swe-agent sobre instancias de SWE-bench Pro y produce parches ejecutables (40/40 enviados, 0 parches vacios).
- Razonamiento de multiples pasos y uso de herramientas dentro de bucles de agente.
- Recuperacion en contexto largo: pruebas needle a 32K y 128K con resultado 1/1 PASS.
- Decodificacion especulativa DSpark integrada en el motor de servicio.
- API compatible con OpenAI y Anthropic, lo que habilita clientes y frameworks existentes.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Agentes de ingenieria de software en produccion: el modelo resuelve incidencias de repositorio y genera parches verificables; en la evaluacion SWE-bench Pro 40 obtuvo 37/40 con mini-swe-agent, por lo que encaja en pipelines de resolucion automatica de bugs con revision humana posterior.
- Asistentes de programacion con contexto de repositorio completo: la ventana de 1 M tokens por stream permite cargar arboles de codigo y ficheros de configuracion en una sola peticion sin troceado agresivo.
- Analisis de documentos extensos y auditoria normativa: la recuperacion needle a 128K con TTFT de 50,83 s y 1/1 PASS permite responder preguntas sobre contratos o informes largos.
- Servicio de inferencia multi-cliente en una organizacion pequena: a concurrencia 4 el despliegue entrega 130,2 tok/s agregados con 35,0 tok/s por stream, suficiente para un equipo interno con API compatible OpenAI.
- Evaluacion y benchmarking de cuantizaciones: el repositorio incluye JSON crudos de decodificacion, prefill, SWE-bench y parches, util para comparar EXL3 frente a otras cuantizaciones sobre el mismo modelo.
- Prototipado de agentes con tool calling: la API compatible con Anthropic y OpenAI permite conectar el modelo a frameworks existentes (litellm requiere prefijo de proveedor, `-m openai/<modelo>`).
- Despliegue en hardware no-datacenter: dos DGX Spark con 128 GB de memoria unificada sustituyen a un nodo con GPUs de centro de datos para cargas de desarrollo y pruebas.

## Benchmarks y rendimiento

Resultados medidos en este despliegue (semilla 1234, diciembre de 2026):

| Metrica | Valor |
|---|---|
| Decodificacion x1 (greedy, thinking off) | 55,4-57,5 tok/s; TTFT 0,22-0,23 s |
| Decodificacion x2 | 83,6 tok/s agregados; 42,2 tok/s por stream |
| Decodificacion x4 | 130,2 tok/s agregados; 35,0 tok/s por stream |
| Aceptacion DSpark | ~55 % |
| Prefill 8K (caliente) | 2.698 tok/s; TTFT 2,91 s |
| Prefill 64K (caliente) | 2.652 tok/s; TTFT 23,7 s |
| Needle 32K | TTFT 11,87 s; 1/1 PASS |
| Needle 128K | TTFT 50,83 s; 1/1 PASS |
| SWE-bench Pro 40 (mini-swe-agent) | 37/40 = 92,5 % |

Comparativa SWE-bench Pro 40 reportada en la model card:

| Modelo | Puntuacion |
|---|---|
| DeepSeek-V4.1-Flash-1214 (este despliegue) | 37/40 (92,5 %) |
| Qwen3.8-Flash-Next-FP8 (4x GB10) | 36/40 (90,0 %) |
| GLM-5.3-Flash (z.ai cloud) | 36/40 (90,0 %) |
| Qwen3.8-27B-fast2 (RTX 5090) | 30/40 (75,0 %) |

Los tres fallos corresponden a instancias `flipt-io__flipt-*` de una misma familia de aplicaciones Go.

## Requisitos de hardware

- Dos nodos NVIDIA DGX Spark (GB10, 128 GB de memoria unificada cada uno); el despliegue no cabe en una sola unidad.
- Pesos EXL3: ~99 GiB cargados por Spark; checkpoint de ~199 GiB conservado en ambos nodos.
- Tablas Engram empaquetadas: ~95 GiB por nodo, transmitidas desde NVMe.
- Cache AOT `prepared`: ~101 GiB generada en el primer arranque.
- Pool KV FP8 MLA: 2,62 GiB por rango (1,5 M tokens compartidos, 1 M de contexto por stream, 4 streams).
- Memoria libre tras la carga: 5,5-8,0 GiB medidos en carga media de SWE-agent.
- Disco: ~300 GiB libres por Spark durante la preparacion; ~180 GiB tras completarla.
- Red: dual-rail ConnectX-7 RoCEv2 punto a punto (un par QSFP y su gemelo PCIe), GID 3, MTU 9000.
- Relojes: `nvidia-smi -lgc 0,2200` en ambos nodos antes del arranque.
- No cabe en GPU de consumo: el modelo cuantizado requiere ~99 GiB de pesos por rango, muy por encima de los 24-32 GB de una RTX 4090 o RTX 5090.
- Despliegue: motor TensorFold (Zig, `sm_121`) mediante `scripts/prepare.sh`, `start.sh` y `stop.sh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Throughput y latencia: los valores de la tabla de benchmarks corresponden a este despliegue concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Pro 40 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (EXL3, 2x DGX Spark) | ~255B MoE | 1 M por stream | 37/40 (92,5 %) | no disponible | cuantizacion comunitaria Mia-AiLab; pesos base en `deepseek-ai/DeepSeek-V4.1-Flash-1214` |
| Qwen3.8-Flash-Next-FP8 (4x GB10) | no disponible | no disponible | 36/40 (90,0 %) | no disponible | no disponible |
| GLM-5.3-Flash (z.ai cloud) | no disponible | no disponible | 36/40 (90,0 %) | no disponible | servicio en la nube |
| Qwen3.8-27B-fast2 (RTX 5090) | no disponible | no disponible | 30/40 (75,0 %) | no disponible | no disponible |

## Limitaciones y advertencias

- La ficha del repositorio `tomsarihan/dsv41-sparks-playbook-test` no declara licencia, idiomas ni pipeline; no debe asumirse permiso de uso comercial sin verificar la licencia del modelo base y de la cuantizacion.
- Los datos de arquitectura interna (parametros activos, numero de expertos, dataset de entrenamiento) no estan disponibles.
- El despliegue exige hardware muy especifico: dos DGX Spark, interconexion RoCEv2 con ConnectX-7 y ~300 GiB de disco libres por nodo durante la preparacion.
- El orden de descarga importa: si se descarga el checkpoint de 199 GiB antes de empaquetar Engram, el pico transitorio de disco sube de ~300 GiB a ~600 GiB.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la evaluacion se limita a SWE-bench Pro y pruebas needle.
- La puntuacion SWE-bench Pro se obtiene sobre una porcion de 40 instancias, no sobre el conjunto completo, y con un agente concreto (mini-swe-agent); no es directamente comparable con resultados de otros arneses.
- Los TTFT en contexto largo son elevados (50,83 s a 128K), lo que limita su uso interactivo con prompts muy extensos.
- El despliegue depende de una cuantizacion comunitaria (EXL3 v3) y de un motor no estandar (TensorFold); la model card reporta una perdida de calidad minima (KL 0,01014, Top-1 97,13 %), pero sobre solo 123 conversaciones de 4K tokens.
- Problemas conocidos documentados: `AccessDenied` al empaquetar Engram por directorios creados por Docker como root; autocoincidencia de `pgrep -f`; `wsl --mount` de VHDX ligado al usuario por defecto; litellm exige prefijo de proveedor (`-m openai/<modelo>`); el modo thinking viene activado por defecto.
- La fecha de creacion del repositorio (2026-12-23) y los resultados declarados (diciembre de 2026) no han sido verificados de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tomsarihan/dsv41-sparks-playbook-test
- Repositorio de despliegue: https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks
- Cuantizacion EXL3: `Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw`
- Pesos oficiales: `deepseek-ai/DeepSeek-V4.1-Flash-1214` (revision `1589ebaa`)
- Datos crudos y documentacion dentro del repositorio: `data/bench-first.json`, `data/bench-prefill-warm.json`, `data/bench-full.json`, `data/bench-multi2.json`, `data/swe40-summary.json`, `data/swe40-eval-results.json`, `data/swe40-patches-dsv41-1214-exl3.json`, `docs/JOURNEY.md`, `scripts/deploy-2x-spark.sh`
