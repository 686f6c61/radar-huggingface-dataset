# Xylolabs/Ministral-3-14B-Instruct-2512-tt-model

## Resumen

`Xylolabs/Ministral-3-14B-Instruct-2512-tt-model` es un paquete de despliegue (bundle) que permite ejecutar el modelo `mistralai/Ministral-3-14B-Instruct-2512-BF16` sobre hardware Tenstorrent Blackhole, concretamente sobre una o varias chips P150/P300, mediante el runtime `tensix-runner` y el servidor HTTP compatible con la API de OpenAI que expone `tt-model`. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y combina scripts, manifiesto de configuracion y pesos cuantizados en formato `text-bfp8-packed` (15,63 GB) alojados en el repositorio hermano `Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix`.

El modelo subyacente es un Mistral de 14.000 millones de parametros en variante Instruct (fecha 2512), orientado a generacion de texto y con soporte de tool calling, que aqui se sirve en bloques de punto flotante de 8 bits (bfp8) optimizados para los nucleos Tensix. El bundle esta pensado para despliegues en QuietBox 2 con cuatro chips Blackhole `p300c` (180 W TDP), y reporta un throughput de generacion de entre 20,77 y 28,72 tokens/s segun el perfil de chips utilizado.

Su relevancia ahora es doble: por un lado, demuestra que un modelo de 14B puede servirse en aceleradores Tenstorrent con una unica peticion concurrente y latencias de primer token de 121-161 ms; por otro, ofrece una via reproducible (pull, serve, check) para evaluar stack TT-NN (`ttnn==0.83.0`) sin depender de GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mistral (base `mistralai/Ministral-3-14B-Instruct-2512-BF16`); empaquetado para Tenstorrent Tensix |
| Parametros totales | 14B (segun designacion del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | bfp8 (bloques floating point de 8 bits empacados, `text-bfp8-packed`, 15,63 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y manifiesto: Apache-2.0, (c) 2026 Jiyong Youn y Xylolabs Inc.; pesos: Apache-2.0, siguiendo al modelo base) |
| Formato de pesos | `text-bfp8-packed/` empaquetado para Tenstorrent; base original en BF16 |

Notas adicionales del manifiesto: pipeline `text-generation`, tags `blackhole`, `p150`, `quietbox2`, `tenstorrent`, `thin`, `tt-model-cache`, `tt-model-catalog`, `tt-model-manager`, `vllm`. El bundle carga pesos del repo `Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix` (commit `c4564449c628`).

## Arquitectura y entrenamiento

El modelo base sigue la familia Mistral de 14B en su variante Instruct de diciembre de 2025, con decodificacion autoregresiva sobre una arquitectura transformer densa. El bundle no reentrena el modelo: el aporte tecnico de Xylolabs es el empaquetado en bloques `bfp8` para los nucleos Tensix de Blackhole y la integracion con `tensix-runner` sobre `ttnn==0.83.0`, que ejecuta el grafo TT-NN de serie (stock TT-NN path) y expone un servidor HTTP compatible con la API de OpenAI.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no se documentan en la informacion proporcionada. En cuanto a innovaciones del paquete: la cuantizacion bfp8 reduce los pesos a 15,63 GB, el primer arranque compila los kernels TT-NN (un segundo arranque tardo 57 s en 4 cores de un Ryzen 9 9950X), y el servidor devuelve errores explicitos para peticiones invalidas manteniendo las etiquetas de tool tags en las respuestas.

## Capacidades

- Generacion de texto en modo Instruct (`pipeline_tag: text-generation`).
- Soporte de tool calling / function calling: la model card incluye `tt-model check --tools` y menciona explicitamente que las tool tags se conservan en las respuestas (`tool tags in answers kept`).
- Capacidad de razonamiento y follow-up de instrucciones propia de la variante Instruct de Mistral (no detallada en la card).
- No se documentan capacidades de vision, audio ni thinking mode especifico en la informacion disponible.
- No se documenta soporte multilingue especifico (idiomas no disponibles).
- Restriccion operativa relevante: el servidor es de peticion unica (`max_num_seqs = 1`) y contexto maximo de 4.224 tokens.

## Casos de uso

- Asistente local en una QuietBox 2: el bundle permite levantar un endpoint OpenAI-compatible dentro de un nodo con 4 chips Blackhole `p300c` y servir chat con contexto de hasta 4.224 tokens sin GPU NVIDIA, con TTFT de 121,6 ms en configuracion `p300x2`.
- Prototipado de tool calling en agentes: `tt-model check --tools` y la conservacion de tool tags permiten validar llamadas a funciones en pipelines experimentales de agentes antes de llevarlos a produccion.
- Inferencia deterministicamente acotada por hardware: con `max_num_seqs = 1` y un modelo de 14B empaquetado en 15,63 GB, encaja en escenarios de servidor de documento unico o turnos de chat de un solo usuario en laboratorios con aceleradores Tenstorrent.
- Evaluacion de stack TT-NN y tensix-runner: el bundle sirve como banco de pruebas reproducible (pull, serve, check, stop) para medir throughput y latencia sobre `ttnn==0.83.0`, con perfiles documentados para `p150`, `p300` y `p300x2`.
- Flujos de codigo y texto con contexto medio (hasta 4.224 tokens): generacion de respuestas instructivas, resumenes y asistencia de codigo en entornos con limite de hardware pero requisito de licencia Apache-2.0.
- Despliegue en entornos de baja potencia: los perfiles medidos consumen 70,6 W (1 chip), 120,2 W (2 chips) y 203,3 W (4 chips) con 3,4 a 7,1 J/token, util para evaluaciones de eficiencia energetica y despliegues en borde con presupuesto termico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (ni MMLU, HumanEval ni GSM8K). La model card si aporta metricas de inferencia del bundle:

| Profile | ISL | OSL | Users | TTFT (ms) | pp (t/s) | tg (t/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 (1 chip) | 512 | 128 | 1 | 161,3 | 3.173,3 | 20,77 | 70,6 | 3,420 |
| p300 (2 chips) | 512 | 128 | 1 | 130,3 | 3.929,3 | 25,03 | 120,2 | 4,826 |
| p300x2 (4 chips) | 512 | 128 | 1 | 121,6 | 4.211,8 | 28,72 | 203,3 | 7,123 |

Medido en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`). Las notas de perfil indican tambien valores para `d4096` de 19,78, 23,65 y 26,89 t/s respectivamente. La card remite al repo `Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix` para divergencia KL y precision de answer-check.

## Requisitos de hardware

- Hardware requerido: chip Tenstorrent Blackhole `P150` (perfil minimo), `p300` o 4x `p300c` (QuietBox 2). No es desplegable en GPU consumer.
- Sistema: Linux x86_64, TT-KMD >= 2.11 y `tt-model` (tt-model-manager); `install.sh` aprovisiona SFPI 7.96.0 en el venv del bundle si es necesario.
- Pesos: 15,63 GB en `text-bfp8-packed/`, el dato de memoria que fija el perfil de chips.
- Despliegue: `tensix-runner` (stock TT-NN path) sobre `ttnn==0.83.0`, con servidor HTTP OpenAI-compatible (`tt-model serve ... --port 20000`).
- Latencia y throughput: TTFT 121,6-161,3 ms, prefill 3.173-4.212 t/s y generacion 20,77-28,72 t/s segun perfil (ISL 512, OSL 128, 1 usuario).
- Arranque: primera ejecucion compila kernels TT-NN; segundo arranque medido en 57 s (Ryzen 9 9950X, 4 cores).
- No soportado: GPU NVIDIA/AMD, vLLM fuera del stack Tenstorrent, concurrencia mayor que 1 peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ministral-3-14B-Instruct-2512-tt-model | 14B | 4.224 tokens | 20,77-28,72 t/s en Blackhole (perfiles p150/p300/p300x2) | Apache-2.0 | HF, bundle para tt-model |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 14B | No disponible | No disponible en la info | Apache-2.0 | HF (modelo base, BF16) |
| Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix | 14B | No disponible | KL y answer-check referenciados, no en esta info | Apache-2.0 | HF (pesos bfp8) |

No se dispone en la informacion proporcionada de otros modelos de 14B con despliegue en Tenstorrent ni de benchmarks de calidad que permitan comparacion numerica.

## Limitaciones y advertencias

- Servidor de una sola peticion concurrente (`max_num_seqs = 1`): no apto para produccion con usuarios simultaneos.
- Ventana de contexto limitada a 4.224 tokens (`max_model_len = 4224`), notablemente inferior a la de modelos contemporaneos que superan 32k.
- Primera ejecucion lenta por compilacion de kernels TT-NN; tiempos de arranque no triviales en cada reinstalacion.
- Riesgo de alucinacion no evaluado en la informacion disponible; los datos de KL y answer-check se remiten a otro repositorio.
- Idioma no declarado: el soporte multilingue no esta garantizado.
- Atado a hardware Tenstorrent Blackhole (P150/P300) y a versiones especificas del stack (`ttnn==0.83.0`, TT-KMD >= 2.11, SFPI 7.96.0); no hay ruta GPU estandar.
- Licencia Apache-2.0 permisiva para uso comercial, pero el proyecto es comunitario y no cuenta con respaldo de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni soporte de terceros.
- El README menciona que las tool tags se mantienen en las respuestas; los clientes pueden necesitar post-procesado para interpretarlas.

## Enlaces

- Bundle en Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-tt-model
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Pesos bfp8 empaquetados: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor de modelos tt-model: https://github.com/tenstorrent/tt-model-manager
