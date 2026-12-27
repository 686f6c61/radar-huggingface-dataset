# Xylolabs/Qwen3.8-27B-tt-model

## Resumen

Xylolabs/Qwen3.8-27B-tt-model es un paquete de despliegue (bundle) que ejecuta el modelo Qwen/Qwen3.8-27B sobre aceleradores Tenstorrent Blackhole, concretamente en una configuracion de un chip P150. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y combina el servidor OpenAI-compatible de tensix-runner con los kernels de tensix-kernels sobre `ttnn==0.83.0`.

El problema que resuelve es la inferencia de un modelo de 27.000 millones de parametros en hardware no-GPU con una pila software reproducible: el bundle fija commits de herramientas y usa pesos ya cuantizados en formato `bfp4-packed` (19,41 GB) alojados en el repositorio Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix. La relevancia es practica: elimina la necesidad de compilar manualmente kernels TT-NN y ofrece un endpoint HTTP compatible con la API de OpenAI, con soporte de tool calling.

La arquitectura subyacente, los parametros activos, la longitud de contexto nativa y los idiomas del modelo base no se detallan en la informacion proporcionada; el bundle restringe la longitud de contexto por defecto a 4.224 tokens y opera en modo de un solo usuario (`max_num_seqs: 1`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.8-27B; el bundle usa tensix-runner y tensix-kernels sobre ttnn 0.83.0) |
| Parametros totales | no disponible (27B segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens por defecto en el bundle; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | bfp4-packed (pesos empaquetados de 19,41 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y servidor del bundle; pesos mantienen licencia upstream apache-2.0) |
| Formato de pesos | no disponible (pesos en `bfp4-packed/`, repo Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix, commit 651f6e300213) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura ni el proceso de entrenamiento del modelo base Qwen/Qwen3.8-27B. El bundle es una capa de ejecucion: usa tensix-runner y tensix-kernels con commits fijados en `install.sh` sobre `ttnn==0.83.0`, y carga pesos cuantizados en `bfp4-packed/` (19,41 GB) procedentes del repositorio Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix. El servidor expuesto es un servidor HTTP compatible con OpenAI.

No se indica en la informacion disponible si hubo RLHF, DPO, numero de tokens de entrenamiento, composicion del dataset ni innovaciones tecnicas del modelo base (decodificacion especulativa, attention lineal, etc.). El bundle si documenta una peculiaridad operativa: la primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, y el modo thinking esta desactivado por defecto (se activa con `enable_thinking: true` en el request; la model card menciona etiquetas think).

## Capacidades

- Generacion de texto en modo text-only: la model card indica que las entradas de imagen y audio no se enrutan por el endpoint HTTP.
- Soporte de tool calling: el quickstart incluye `tt-model check --tools`, y el changelog del 27 de diciembre de 2026 menciona que los resultados de herramientas se devuelven en el formato propio del modelo y que se conservan las etiquetas de herramienta en las respuestas.
- Modo thinking opcional: desactivado por defecto, activable via `"chat_template_kwargs": {"enable_thinking": true}`.
- Servidor OpenAI-compatible: permite integrar el modelo como backend en clientes y frameworks que hablan la API de OpenAI.
- Capacidades multilingues: no disponible.
- Capacidades de razonamiento, codigo o matematicas especificas: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de texto en hardware Tenstorrent: desplegar un modelo de 27B en un chip Blackhole P150 (32 GB GDDR6) mediante `tt-model pull` y `tt-model serve`, evitando compilar kernels TT-NN a mano.
- Prototipado con API de OpenAI: el servidor compatible con OpenAI permite apuntar clientes existentes (port 20000) a un backend local sobre Blackhole sin cambios de codigo.
- Agentes de codigo que consumen el endpoint: la model card incluye un prompt de quickstart para agentes de codigo; el endpoint responde a peticiones de chat y tools.
- Automatizacion de tool calling en flujos internos: `tt-model check --tools` valida el ciclo de llamada a herramientas antes de montar un pipeline de agentes.
- Evaluacion de rendimiento por perfil de acelerador: la tabla de performance (TTFT, prefill y decode) permite dimensionar la solucion para p150, p300 o p300x2 antes de invertir en mas chips.
- Entorno aislado o de bajo consumo: el despliegue sobre TT-QuietBox 2 (180 W TDP) con bfp4-packed ofrece un perfil energetico recogido en la tabla como J/tok (3,550 a 4,781 J/token segun configuracion).
- Benchmark de rendimiento entre configuraciones: medir TTFT y token/s por perfil (por ejemplo, 508,1 ms y 21,26 tok/s en 1 chip frente a 229,5 ms y 51,56 tok/s en 4 chips) para elegir escalado.

## Benchmarks y rendimiento

No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de rendimiento del bundle, medidas sobre Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decode sin MTP, ttnn 0.83.0, telemetria hwmon a 4 Hz):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 508,1 | 1.007,7 | 21,26 | 77,8 | 3,550 | 1 chip bfp4-packed (d4096: 18,08) |
| p300 | 512 | 128 | 1 | 319,8 | 1.600,9 | 31,92 | 142,9 | 4,251 | 2 chips bfp4-packed (d4096: 31,42) |
| p300x2 | 512 | 128 | 1 | 229,5 | 2.231,0 | 51,56 | 231,6 | 4,781 | 4 chips bfp4-packed (d4096: 48,89) |

## Requisitos de hardware

- Un chip Tenstorrent Blackhole (32 GB GDDR6); en el quickstart se indica P150.
- Linux x86_64, TT-KMD >= 2.11.
- Pesos precuantizados `bfp4-packed` de 19,41 GB descargados desde Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix.
- No cabe en GPUs de consumo: el bundle esta orientado a Blackhole y no documenta soporte para CUDA ni Metal.
- Opciones de despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`), tensix-runner y tensix-kernels fijados en `install.sh`, sobre ttnn 0.83.0.
- Throughput y latencia estimados segun la tabla del autor: 21,26 tok/s (1 chip), 31,92 tok/s (2 chips) y 51,56 tok/s (4 chips), con TTFT entre 508,1 ms y 229,5 ms segun configuracion.
- Primera ejecucion: compilacion de kernels TT-NN por longitud de prompt en `.tt-cache`.

## Comparativa con modelos similares

| Aspecto | Qwen3.8-27B-tt-model | Qwen3.8-27B (upstream) | Alternativas en hardware no-GPU |
|---|---|---|---|
| Parametros | no disponible (27B por nombre) | no disponible | no disponible |
| Contexto | 4.224 tokens por defecto en el bundle | no disponible | no disponible |
| Cuantizacion | bfp4-packed (19,41 GB) | no disponible | no disponible |
| Licencia | Apache-2.0 (scripts y servidor) | Apache-2.0 (upstream, segun el bundle) | no disponible |
| Hardware | Tenstorrent Blackhole P150, p300, p300x2 | GPU u otro | no disponible |
| Rendimiento publicado | Tabla de TTFT/tok/s por perfil | no disponible | no disponible |

No se dispone en la informacion proporcionada de otros modelos de la misma categoria (mismo tamano o misma tarea) para una comparativa detallada mas alla del modelo base declarado.

## Limitaciones y advertencias

- Servicio text-only: las entradas de imagen y audio no se enrutan por el endpoint HTTP.
- Serving de un solo usuario (`max_num_seqs: 1`) y contexto por defecto de 4.224 tokens: no apto para cargas concurrentes ni conversaciones largas sin ajustar.
- La primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia inicial.
- Requiere Linux x86_64, un chip Blackhole (32 GB GDDR6) y TT-KMD >= 2.11; no hay soporte documentado para GPU o macOS.
- Proyecto comunitario independiente no afiliado a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinacion, sesgos e idiomas soportados: no evaluados en la informacion disponible, al igual que las metricas de calidad del modelo base.
- Licencia: los scripts y el servidor son Apache-2.0 (Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.); los pesos mantienen la licencia upstream `apache-2.0`, por lo que el uso comercial esta permitido sujeto a esa licencia.
- No se detallan limites de prompt distintos de la longitud de contexto por defecto; conviene validar el comportamiento con tool calling, ya que el changelog del 27 de diciembre de 2026 corrige el formato de los resultados de herramientas.

## Enlaces

- [Repositorio Hugging Face del bundle](https://huggingface.co/Xylolabs/Qwen3.8-27B-tt-model)
- [Repositorio de pesos: Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix](https://huggingface.co/Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix)
- [Modelo base: Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- [tensix-runner](https://github.com/XylolabsInc/tensix-runner)
- [tensix-kernels](https://github.com/XylolabsInc/tensix-kernels)
- [Proyecto relacionado: tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Tenstorrent tt-model-manager](https://github.com/tenstorrent/tt-model-manager)
