# superbolt-labs/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-GGUF

## Resumen

SuperBolt Dynamic GGUF es una coleccion de cuantizaciones GGUF del modelo NVIDIA Nemotron Labs Dory 2.0 4B en BF16, publicada por superbolt-labs. El modelo base es un transformer con arquitectura de bucles recurrentes ("looped transformer") desarrollado por NVIDIA bajo licencia OpenMDW-1.1, con 2.106.276 parametros de pesos completos segun los metadatos del Hub. La cuantizacion esta disenada para ejecutarse en llama.cpp y llama-server, con atencion especial a la preservacion de las capas de acondicionamiento global del bucle (`loop_*`), los adaptadores por capa y las puertas de decaimiento SSM.

El valor diferencial de esta publicacion es doble. Por un lado, aplica una precision dinamica consciente del bucle: mantiene en BF16 los tensores globales de acondicionamiento y el `loop_adapter_gate`, protege en Q8_0/Q6_K los adaptadores `loop_*`, `state_update` y las puertas `ssm_alpha`/`ssm_beta`, y promueve las 6 capas de atencion completa global (5, 13, 19, 26, 33, 42) y las proyecciones `ssm_out` del bloque recurrente (14..37). Por otro, incluye un borrador de decodificacion especulativa propio (`k=1`, IQ4_XS, 2.51 GiB) que permite decodificacion especulativa sin perdida de `k=1` a `k=3` con tasas de aceptacion de hasta el 90,1 %.

El modelo se distribuye con `dory2.num_loops = 3` por defecto (14 capas de entrada + 24 x 3 recurrentes + 14 de salida = 100 capas virtuales), pero el numero de bucles es elastico y puede sobreescribirse en tiempo de ejecucion con `--override-kv dory2.num_loops=int:1|2|3|4`. La publicacion incluye una matriz de calidad KLD sobre 5 dominios y mediciones de rendimiento en dos plataformas: DGX Spark GB10 (273 GB/s) y RTX 5090 (1.79 TB/s).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con bloques recurrentes y atencion completa global (6 capas: 5, 13, 19, 26, 33, 42) |
| Parametros totales | 2.106.276 (metadatos del Hub); modelo base de 4B en BF16 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (referencia), SB-Q8_0, SB-Q6_K_XL, SB-Q5_K_XL, SB-Q4_K_XL, SB-IQ4_XS, SB-Q3_K_XL, SB-IQ3_XXS, SB-Q2_K_XL; borrador IQ4_XS |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (etiqueta `other` en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con bucles recurrentes: en lugar de apilar capas independientes, repite un bloque recurrente un numero configurable de veces. Con `k=3`, la red virtual resultante tiene 100 capas: 14 de entrada, 24 x 3 recurrentes y 14 de salida. El bloque recurrente incorpora proyecciones `ssm_out` y puertas de decaimiento `ssm_alpha`/`ssm_beta`, lo que sugiere un componente de tipo state-space dentro del bloque recurrente. Las 6 capas de atencion completa global se mantienen fuera del bucle.

La cuantizacion SuperBolt aplica una politica de precision dinamica consciente del bucle: los tensores globales `loop_*` y `loop_adapter_gate` permanecen en BF16; los adaptadores `loop_*` por capa, `state_update` y las puertas `ssm_alpha`/`ssm_beta` se protegen en Q8_0/Q6_K; y se promueven las 6 capas de atencion global y las proyecciones `ssm_out`. La calibracion usa imatrix y cada nivel se verifica con KLD frente a la referencia BF16. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La decodificacion especulativa se implementa con un borrador companion de `k=1` (`NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-draft-k1-IQ4_XS.gguf`, 2.51 GiB, `dory2.num_loops=1`) que se empareja con cualquier nivel `k=3` mediante `--spec-type draft-simple --spec-draft-n-max 4`.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matematicas: la evaluacion KLD cubre los dominios `math_reasoning` y `deep_long_context`.
- Codigo y uso de herramientas: los dominios evaluados incluyen `agentic_coding` y `tool_use`.
- Decodificacion especulativa integrada con borrador `k=1` y aceptacion de hasta 90,1 % en SB-Q8_0.
- Numero de bucles elastico en tiempo de ejecucion (`dory2.num_loops` de 1 a 4) sin redescargar pesos.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat en DGX Spark GB10: emparejar `SB-Q8_0` con el borrador `k=1` eleva el rendimiento de 28,7 a 38,5 tok/s (+34 %) con 90,1 % de aceptacion y KLD de 0,00079 nats, lo que permite servir un modelo de 4B casi sin perdida en un equipo de banda ancha limitada (273 GB/s).
- Inferencia de baja latencia en RTX 5090: usar el nivel nativo `k=3` sin especulacion, que alcanza 114-146 tok/s de generacion y 5.400-5.939 tok/s en `pp2048`, evitando el sobrecoste de rollback del estado recurrente que introduce el borrador de dos modelos.
- Despliegue en GPU de consumo con VRAM reducida: `SB-IQ4_XS` (2,52 GiB) o `SB-Q3_K_XL` (2,36 GiB) dejan entre 4,7 y 4,8 GiB de KV disponible con 8 GB de VRAM, suficiente para contextos moderados.
- Evaluacion de agentes y tool calling: los dominios `agentic_coding` y `tool_use` de la evaluacion KLD indican que el modelo esta orientado a flujos de agente; se puede servir con llama-server y exponer herramientas mediante la API compatible con OpenAI.
- Ajuste de coste-calidad en produccion: elegir el nivel segun el presupuesto de calidad, por ejemplo `SB-Q6_K_XL` (KLD 0,00205, 98,37 % Top-1) o `SB-Q4_K_XL` (KLD 0,01153, 95,82 % Top-1) para tareas de chat general donde no se requiere la fidelidad de Q8_0.
- Prototipado y pruebas locales en CPU o GPU modesta: los niveles Q2_K_XL (1,95 GiB) e IQ3_XXS (2,01 GiB) permiten ejecutar el modelo en equipos con poca memoria, aceptando un KLD de 0,13119 y 0,09469 nats respectivamente.
- Experimentacion con profundidad adaptativa: sobreescribir `dory2.num_loops` a 1, 2 o 4 en tiempo de ejecucion permite estudiar el compromiso entre coste computacional y calidad sin cambiar de fichero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La publicacion reporta una evaluacion de divergencia KLD sobre 5 dominios disjuntos frente a la referencia BF16 (`7.68 GiB`, `k=3`):

| GGUF | Tamano | KLD medio | Top-1 % | RTX 5090 nativo (tok/s) | DGX GB10 mejor (tok/s) | Aceptacion k=1 |
|---|---:|---:|---:|---:|---:|---:|
| SB-Q8_0 | 4,09 GiB | 0,00079 | 98,82 | 114,4 | 38,5 (spec) | 90,1 % |
| SB-Q6_K_XL | 3,42 GiB | 0,00205 | 98,37 | 124,1 | 34,8 (spec) | 77,4 % |
| SB-Q5_K_XL | 3,11 GiB | 0,00432 | 97,74 | 130,5 | 36,8 (spec) | 79,8 % |
| SB-Q4_K_XL | 2,81 GiB | 0,01153 | 95,82 | 136,3 | 37,0 (base) | 78,8 % |
| SB-IQ4_XS | 2,52 GiB | 0,01864 | 95,44 | 145,7 | 42,6 (base) | 82,1 % |
| SB-Q3_K_XL | 2,36 GiB | 0,03980 | 93,20 | 136,3 | 40,3 (base) | 75,8 % |
| SB-IQ3_XXS | 2,01 GiB | 0,09469 | 89,69 | 142,5 | 45,7 (base) | 71,9 % |
| SB-Q2_K_XL | 1,95 GiB | 0,13119 | 87,36 | 143,1 | 46,1 (base) | 76,8 % |

Rendimiento de prompt processing (`pp2048`) en RTX 5090: 5.400-5.939 tok/s segun el nivel. En DGX Spark GB10: 1.648-1.872 tok/s.

## Requisitos de hardware

- VRAM estimada para los pesos: de 1,95 GiB (SB-Q2_K_XL) a 4,09 GiB (SB-Q8_0); el borrador `k=1` anade 2,51 GiB.
- KV disponible con 8 GB de VRAM: 3,1 GiB con SB-Q8_0, 4,4 GiB con SB-Q4_K_XL, 5,2 GiB con SB-Q2_K_XL. Con 32 GB y borrador: entre 24,4 y 26,5 GiB.
- GPU recomendadas: DGX Spark GB10 (273 GB/s) y RTX 5090 (1.79 TB/s) son las plataformas medidas. No se han publicado mediciones para A100, H100 ni otras RTX.
- Cabe en GPU de consumo: si, todos los niveles caben en 8 GB de VRAM; el borrador adicional requiere margen extra.
- Opciones de despliegue: llama.cpp y llama-server (libreria declarada `llama.cpp`); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: en RTX 5090, 114-146 tok/s nativos y 55-86 tok/s con especulacion (el rollback del estado recurrente penaliza en GPU de alta banda); en DGX Spark GB10, 28,7-46,1 tok/s base y hasta 38,5 tok/s con especulacion en SB-Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA Nemotron Labs Dory 2.0 4B BF16 (referencia) | 4B | No disponible | Referencia KLD 0 | OpenMDW-1.1 | Hugging Face (nvidia) |
| SuperBolt Dory 2.0 4B SB-Q8_0 | 4B | No disponible | KLD 0,00079; 114,4 tok/s en RTX 5090 | OpenMDW-1.1 | Hugging Face (superbolt-labs) |
| SuperBolt Dory 2.0 4B SB-Q4_K_XL | 4B | No disponible | KLD 0,01153; 136,3 tok/s en RTX 5090 | OpenMDW-1.1 | Hugging Face (superbolt-labs) |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion de calidad se basa en KLD y Top-1 frente a la referencia BF16, no en benchmarks de tareas; no hay datos de MMLU, HumanEval ni GSM8K.
- Los niveles bajos (SB-IQ3_XXS, SB-Q2_K_XL) presentan KLD de 0,09469 y 0,13119 nats y Top-1 de 89,69 % y 87,36 %, con degradacion apreciable.
- La decodificacion especulativa con dos modelos penaliza en GPU de alta banda (RTX 5090: 55-86 tok/s frente a 114-146 nativos) por el rollback del estado recurrente; el autor recomienda usarla solo en equipos limitados por banda.
- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial; el Hub la etiqueta como `other`.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo es 0,0 GB en los metadatos, lo que sugiere que los ficheros pueden no estar subidos o ser recientes.
- El modelo base es un transformer con bucles recurrentes; el estado recurrente debe gestionarse correctamente en despliegues con batching o peticiones concurrentes.

## Enlaces

- Hugging Face (cuantizacion): https://huggingface.co/superbolt-labs/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Coleccion SuperBolt Labs Dory 2.0: https://huggingface.co/collections/superbolt-labs/nvidia-nemotron-labs-dory20-4b-6b2afc74a8f48b1cb26d6a37
- Recetas y lanzadores: https://github.com/superbolt-labs/recipes
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
