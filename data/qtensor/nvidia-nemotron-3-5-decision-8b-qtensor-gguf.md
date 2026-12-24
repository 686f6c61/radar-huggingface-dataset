# Qtensor/NVIDIA-Nemotron-3.5-Decision-8B-qtensor-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B-qtensor-GGUF es una cuantizacion post-entrenamiento (PTQ) en formato GGUF del modelo nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16, publicada por QTensor (Trent Ian Parsons). El modelo base es un modelo de decision tipado y no conversacional (`NemotronForDecision`) con 34 capas, atencion bidireccional y 8.489.553.920 parametros, disenado para emitir decisiones tipadas con probabilidades asociadas en lugar de generar texto de chat.

La publicacion es relevante porque demuestra que una asignacion de precision guiada por roles (cabezal de decision `output.weight` y 69 normalizaciones fijados en BF16/F32, KV de atencion en Q8_0 o superior y capas de frontera L00-L02 y L31-L33 protegidas) permite reducir el peso de 15,82 GiB a 6,09 GiB manteniendo exactamente la precision del modelo BF16 en el conjunto de test de 400 casos.

El artefacto se ejecuta nativamente en `llama.cpp >= b13263` mediante el endpoint `POST /v1/systemone`, no a traves de `/v1/chat/completions`, y su uso previsto es la evaluacion y ejecucion de decisiones estructuradas en entornos con recursos limitados (edge AI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `NemotronForDecision` de 34 capas con atencion bidireccional (modelo de decision tipado, no chat) |
| Parametros totales | 8.489.553.920 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 16.384 tokens (configuracion de referencia `--ctx-size 16384`) |
| Tipos de cuantizacion | GGUF mixto: `BF16`/`F32` (cabezal `output.weight` y 69 normas), `Q8_0` o `>= Q6_K` (KV de atencion y capas L00-L02, L31-L33); metodo Role-Constrained Fisher-MILP con `imatrix` |
| Idiomas soportados | no disponible |
| Licencia | open-mdw-1.1 (NVIDIA OpenMDW-1.1) |
| Formato de pesos | GGUF (6,09 GiB / 6,54 GB; 6.536.742.368 bytes) |

## Arquitectura y entrenamiento

El modelo base `NemotronForDecision` emplea atencion bidireccional, lo que implica que el prompt completo debe procesarse en un unico `--ubatch-size` para que la atencion funcione correctamente. No es un modelo conversacional: la salida se obtiene en el endpoint `POST /v1/systemone` con una estructura `{ model, state, questions }` y es de tipo clasificacion/decision, tal como indica el `pipeline_tag: text-classification`.

Esta publicacion no entrena ni ajusta el modelo: es PTQ puro, sin forks en tiempo de ejecucion. El asignador Role-Constrained Fisher-MILP de QTensor decide la precision por tensor usando importancia Fisher y un problema MILP con restricciones de rol; el presupuesto liberado en el interior de las capas se reinvierte en mantener a `BF16` el cabezal de decision (`output.weight`) y las 69 normalizaciones, que son los tensores que mas afectan a la estabilidad de las decisiones. El modelo base requiere etiquetas `think` y etiquetas de modo de razonamiento segun su model card original de NVIDIA, aunque esta publicacion no documenta el modo de conversacion.

## Capacidades

- Emision de decisiones tipadas con probabilidades por pregunta a traves de `POST /v1/systemone`, recibiendo `state` y hasta 5 `questions` por peticion.
- Clasificacion y puntuacion con conjuntos de preguntas tipadas (dataset de referencia `LocalLLaMA/typed-decisions`, 2.000 decisiones por 400 casos).
- Atencion bidireccional sobre el prompt completo, adecuada para evaluar una situacion con contexto global en lugar de generacion autoregresiva.
- Ejecucion local en CPU/GPU con GGUF y `llama.cpp >= b13263`; no requiere servicios externos.
- Capacidades de chat: no disponibles por diseno (el endpoint de conversacion no es el previsto).
- Tool calling, agentes y razonamiento multi-paso: no disponibles declarados; el pipeline es `text-classification`.
- Vision y audio: no disponibles.
- Idiomas: no disponibles (no declarados en la informacion).

## Casos de uso

- Enrutamiento y triaje de peticiones en edge: el modelo permite emitir una decision tipada por solicitud (por ejemplo, prioridad o categoria) dentro de `POST /v1/systemone` con 16.384 tokens de contexto, util cuando no se necesita texto generativo y se busca un artefacto de 6,09 GiB en una GPU de 16 GB.
- Control de calidad automatizado en pipelines: se le pasa un `state` (artefacto, registro, fragmento) y preguntas de validacion, y devuelve decisiones con probabilidad; al conservar la cabecera en BF16 la cuantizacion no altera la decision exacta en el 97 % de los casos frente a BF16.
- Sistemas de clasificacion de documentos regulatorios o contractuales: la ventana de 16.384 tokens permite codificar secciones completas y un banco de preguntas tipadas, con una tasa bajo de falsos router de decision (3,00 % de flip rate medido) y un ECE 10-bin de 0,09718.
- Despliegue de agentes ligeros con decision previa: integrar el endpoint `/v1/systemone` como paso de criba antes de invocar un modelo generativo mayor evita costes de GPU y reduce el numero de generaciones.
- Investigacion sobre cuantizacion: el repositorio publica una ablation (`qtensor_compact`, 4,79 GiB) junto a `stock_q8_0` y `stock_q4_k_m`, de modo que sirve como banco reproducible de evaluacion de PTQ en un modelo de decision real.
- Servicio local en una RTX 5080 (16 GB) con latencia media de 64,33 ms por decision y pico de VRAM de 12,67 GiB, apto para servidores de una sola GPU en entornos self-hosted.
- Prototipado de decision basada en preguntas (catedra, riesgo, aceptacion): la estructura `state` + 5 `questions` acota la tarea y evita el coste de prompt engineering de chat.

## Benchmarks y rendimiento

Evaluacion sobre `LocalLLaMA/typed-decisions`, split `all/test` (SHA `1820d0db672ae8e97b09812870415ab624bd18ec`, 400 casos / 2.000 decisiones), con `llama.cpp b13559`, `POST /v1/systemone`, `--ctx-size 16384 --parallel 1 --batch-size 16384 --ubatch-size 16384`, en RTX 5080 (16 GB). Calibracion en split `train` disjunto (1.200 casos, sin solapamiento con los 400 de test).

| Modelo / Tier | Tamano (GiB / GB) | Acc | KL vs. Gold | Brier | ECE 10-bin | Exact vs. BF16 | Flip rate | Med ms/dec | Peak VRAM (GiB) |
|---|---|---|---|---|---|---|---|---|---|
| `bf16_ref` (-ngl 22) | 15,82 / 16,99 | 0,5915 | 0,62891 | 0,22447 | 0,10270 | 100,0 % | 0,00 % | 609,37 | 15,49 |
| `stock_q8_0` | 8,41 / 9,03 | 0,5910 | 0,62865 | 0,22446 | 0,10481 | 99,40 % | 0,60 % | 57,32 | 14,79 |
| **`qtensor_balanced` (entregado)** | **6,09 / 6,54** | **0,5915** | **0,62451** | **0,22134** | **0,09718** | 97,00 % | 3,00 % | 64,33 | **12,67** |
| `stock_q4_k_m` | 4,84 / 5,20 | 0,5810 | 0,62773 | 0,22394 | 0,10839 | 95,75 % | 4,25 % | 61,89 | 11,44 |
| `qtensor_compact` (ablation) | 4,79 / 5,14 | 0,5810 | 0,64646 | 0,22571 | 0,11206 | 92,75 % | 7,25 % | 62,72 | 11,47 |

## Requisitos de hardware

- VRAM pico medida con la build entregada: 12,67 GiB en RTX 5080 (16 GB) a 16.384 tokens de contexto y un solo slot (`--parallel 1`).
- Inferencia con BF16 de referencia: 15,82 GiB de pesos (pico 15,49 GiB con offload parcial `-ngl 22`); no cabe completa en GPU de 16 GB.
- GPUs verificadas: NVIDIA RTX 5080 de 16 GB. Para tarjetas de 12 GB o menos no hay datos publicados de ejecucion completa.
- Recomendaciones no verificadas para este modelo: no disponibles.
- Despliegue: `llama-server` (llama.cpp >= b13263 con soporte `/v1/systemone`), invocado con `-ngl 999`, `-fa on`, `--batch-size 16384` y `--ubatch-size 16384` (obligatorio por atencion bidireccional). No se soportan Ollama, vLLM ni TGI segun la informacion disponible.
- Latencia media: 64,33 ms por decision con `qtensor_balanced`; 57,32 ms con `stock_q8_0`; 609,37 ms con BF16 parcialmente descargado.
- Tamano de archivo: `Nemotron-3.5-Decision-8B-qtensor_balanced.gguf`, 6.536.742.368 bytes, SHA-256 `2efe36a8536212666b4ab65edc888237f19fff765f6d83d624fc5b1a9413ec1a`.

## Comparativa con modelos similares

| Build | Tamano | Acc | KL | Brier | ECE 10-bin | Ms/dec | VRAM pico | Licencia |
|---|---|---|---|---|---|---|---|---|
| `bf16_ref` (nvidia, BF16) | 15,82 GiB | 0,5915 | 0,62891 | 0,22447 | 0,10270 | 609,37 | 15,49 GiB | OpenMDW-1.1 |
| `qtensor_balanced` (esta) | 6,09 GiB | 0,5915 | 0,62451 | 0,22134 | 0,09718 | 64,33 | 12,67 GiB | OpenMDW-1.1 |
| `stock_q8_0` | 8,41 GiB | 0,5910 | 0,62865 | 0,22446 | 0,10481 | 57,32 | 14,79 GiB | OpenMDW-1.1 |
| `stock_q4_k_m` | 4,84 GiB | 0,5810 | 0,62773 | 0,22394 | 0,10839 | 61,89 | 14,79 GiB | OpenMDW-1.1 |
| `qtensor_compact` | 4,79 GiB | 0,5810 | 0,64646 | 0,22571 | 0,11206 | 62,72 | 11,47 GiB | OpenMDW-1.1 |

Otras referencias citadas en la carta (no medidas en esta tabla): los modelos base `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`, `Nemotron-Labs-Diffusion-8B` y `Ministral-3-8B-Instruct-2512`, cuyas licencias se preservan en el `NOTICE`.

## Limitaciones y advertencias

- No es un modelo de chat: el endpoint valido es `POST /v1/systemone`; usar `/v1/chat/completions` no es el flujo previsto.
- Requiere `llama.cpp >= b13263` (builds de la carta usan b13559) y un `--ubatch-size` igual o superior al prompt completo por la atencion bidireccional; con contexto truncado o fragmentado el comportamiento no esta garantizado.
- Las probabilidades brutas no estan garantizadas como probabilidades calibradas de correccion en todos los entornos de uso (segun la model card de NVIDIA citada por el autor).
- Riesgo de deriva en cuantizaciones mas agresivas: `qtensor_compact` sube el flip rate al 7,25 % y el KL a 0,64646; solo se distribuye la version `qtensor_balanced`.
- Frente a BF16, `qtensor_balanced` cambia la decision exacta en un 3,00 % de los casos y tiene un desplazamiento maximo de probabilidad de 0,2918.
- Licencia NVIDIA OpenMDW-1.1 con `LICENSE` y `NOTICE` obligatorios; revisar las restricciones de uso comercial antes de produccion (no se detallan en la informacion disponible).
- Idiomas: no declarados, por lo que no se puede asumir soporte multilingue.
- Contexto maximo 16.384 tokens en la configuracion verificada; no hay datos sobre ventanas mayores.
- Sesgos: no disponibles.
- La evaluacion se realizo con 400 casos y 2.000 decisiones; la precision de 0,5915 no es una garantia de rendimiento en dominios distintos al del dataset.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Qtensor/NVIDIA-Nemotron-3.5-Decision-8B-qtensor-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Dataset de evaluacion: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Web de QTensor y precios: https://qtensor.com.au/#pricing
- Contacto (consultoria y pilotos): consult@qtensor.com.au
- Licencia: archivo `LICENSE` en el repositorio (NVIDIA OpenMDW-1.1)
