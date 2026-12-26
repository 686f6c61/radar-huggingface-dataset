# Xylolabs/Qwen3.8-Flash-Next-Strata-tt-model

## Resumen

Qwen3.8-Flash-Next-Strata-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo Qwen/Qwen3.8-Flash-Next (en su variante cuantizada FP8) sobre hardware Tenstorrent Blackhole, concretamente en una configuracion P300x2 de cuatro chips. No se trata de un modelo entrenado desde cero, sino de un "tt-model" empaquetado con scripts de instalacion, kernels y configuracion de servidor para el runtime Strata/tensix-runner, con relacion `quantized` respecto al modelo base de Qwen.

El interes practico es que ofrece una via reproducible para servir un modelo MoE grande sobre aceleradores no-GPU mediante un servidor HTTP compatible con OpenAI, usando tensor parallelism 4 y expert parallelism 4 (TP4+EP4). El paquete incluye la gestion del almacen de pesos en NVMe (~242 GB) y la carga en memoria GDDR6 de los cuatro chips (~25,39 GiB por chip en la configuracion medida).

La ficha se publica cuando el modelo acumula 73 descargas y 0 likes, con ultima actualizacion el 26 de diciembre de 2026, lo que indica un proyecto emergente orientado a desarrolladores con acceso a hardware Tenstorrent y a entornos Linux x86_64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) segun tags del repositorio; detalles internos del transformer no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens por defecto en el servidor incluido |
| Tipos de cuantizacion | FP8 en el modelo base upstream (`Qwen3.8-Flash-Next-FP8`); empaquetado adicional propietario de Xylolabs en formato "Strata" (tensix-bfp-gptq) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (pesos); Apache-2.0 (scripts y servidor del bundle) |
| Formato de pesos | Almacen local EP4 Strata sobre NVMe (~242 GB), construido a partir de los pesos FP8 de Qwen; no se indica safetensors ni GGUF |
| Modelo base | Qwen/Qwen3.8-Flash-Next (cuantizado) |
| Hardware objetivo | Tenstorrent Blackhole P300x2 (4 chips, anillo 1x4 FABRIC_1D_RING, TT-QuietBox 2) |
| Runtime | tt-strata (tensix-runner) con ttnn 0.83.0, servidor HTTP compatible con OpenAI |
| Paralelismo | TP4 + EP4 (tensor parallel 4, expert parallel 4) |
| Requisitos de software | Linux x86_64, TT-KMD >= 2.11, `tt-model` (tt-model-manager), SFPI 7.96.0 |
| Concurrencia | Un solo usuario (`max_num_seqs: 1`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3.8-Flash-Next, identificado en los tags del repositorio como MoE. Sin embargo, la model card no detalla el numero de parametros totales ni activos, los datos de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones arquitectonicas especificas del backbone (atencion lineal, decodificacion especulativa, etc.); la unica referencia a MTP es que la medicion de rendimiento se realizo con "MTP off".

Lo relevante de este repositorio es la capa de despliegue. Xylolabs empaqueta el modelo base FP8 de Qwen y lo adapta a un runtime propio (tt-strata / tensix-runner) que compila kernels de Tenstorrent y expone un servidor HTTP compatible con la API de OpenAI. El almacen de pesos se construye en NVMe (~242 GB) la primera vez y luego se carga en GDDR6 de los cuatro chips Blackhole (25,39 GiB por chip). El proceso de carga en frio tarda aproximadamente 136 segundos una vez empaquetado el almacen. El paquete soporta tool calling (verificado via `tt-model check --tools`), lo que sugiere integracion con flujos de agentes, aunque la model card no detalla el formato exacto de function calling.

## Capacidades

- Generacion de texto en ingles o multilingue: no disponible la lista concreta de idiomas; el modelo base Qwen suele soportar multiples idiomas, pero no se documenta aqui.
- Soporte de tool calling / function calling: si, comprobable con `tt-model check --tools`.
- Servidor HTTP compatible con OpenAI, integrable con clientes que hablen ese protocolo.
- Ejecucion local sobre hardware Tenstorrent Blackhole con TP4+EP4.
- Modo de generacion puro (batch 1, un usuario); no se documenta vision, audio, ni modo "thinking" en la model card.
- Empaquetado reproducible mediante `tt-model pull/serve/check/stop`.

## Casos de uso

- Investigacion en aceleradores Tenstorrent: evaluar el rendimiento real de un MoE grande sobre Blackhole con TP4+EP4 sin depender de GPUs NVIDIA, usando el servidor compatible con OpenAI incluido.
- Laboratorios con TT-QuietBox 2: servir el modelo en local para pruebas de inferencia en un entorno controlado, con un contexto por defecto de 4.224 tokens y un unico usuario concurrente.
- Integracion en pipelines con clientes OpenAI: al exponer un endpoint compatible, se puede enchufar en herramientas que ya hablan con la API de OpenAI sin cambiar el codigo cliente.
- Pruebas de tool calling y agentes simples: `tt-model check --tools` permite validar el formato de function calling antes de construir agentes sobre el endpoint.
- Benchmarking de cuantizacion FP8 en hardware propietario: usar el almacen Strata y las metricas de la model card (TTFT, pp, tg, W, J/tok) como referencia reproducible.
- Demostraciones tecnicas y formacion: documentar en un articulo o taller como desplegar un MoE de gran tamano en un entorno Tenstorrent con scripts reproducibles.

## Benchmarks y rendimiento

La model card publica una unica medicion de rendimiento en inferencia; no se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 1.151,2 | 444,76 | 61,34 | 196,4 | 3,202 | 4-chip TP4+EP4 d0 (d4096: 60,07; 25,39 GiB/chip) |

Medido en TT-QuietBox 2 (4 x Blackhole p300c, anillo 1x4, TDP 125 W por chip), batch 1, decodificacion trazada sin MTP, ttnn 0.83.0, potencia medida con hwmon a 4 Hz sumada en los 4 chips.

## Requisitos de hardware

- Hardware obligatorio: 4 chips Tenstorrent Blackhole en anillo 1x4 (TT-QuietBox 2 o 2 x P300c). No funciona en GPUs NVIDIA ni AMD.
- Memoria por chip: ~25,39 GiB en GDDR6 en la configuracion medida.
- Almacenamiento: ~242 GB en NVMe para el almacen EP4 Strata, mas el espacio temporal durante la primera construccion.
- Carga en frio: ~136 segundos para cargar los pesos en los 4 chips una vez empaquetado el almacen.
- Software: Linux x86_64, TT-KMD >= 2.11, `tt-model` (tt-model-manager), ttnn 0.83.0, SFPI 7.96.0 (provisto por `install.sh` en el venv del bundle).
- Despliegue: no es compatible con vLLM abierto ni con llama.cpp/Ollama; la model card menciona vLLM solo como tag del repositorio, pero el servidor efectivo es el de Strata/tensix-runner compatible con OpenAI.
- Latencia y throughput: TTFT ~1,15 s, prefill ~445 tok/s, generacion ~61 tok/s, 196,4 W totales y 3,202 J/token en batch 1.
- No cabe en GPU de consumo: no se han documentado opciones en hardware domestico.

## Comparativa con modelos similares

No hay modelos comparables documentados en la informacion disponible. El modelo base Qwen/Qwen3.8-Flash-Next y su variante Qwen/Qwen3.8-Flash-Next-FP8 son las referencias naturales del repositorio; frente a ellos, este paquete anade la capa de despliegue sobre Tenstorrent (mismo modelo, hardware distinto). Cualquier comparativa de calidad con otros MoE de la misma clase requeriria datos de benchmarks que la model card no proporciona.

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next | no disponible | no disponible | GPU (FP8) | qwen-community-1.0 | Hugging Face |
| Qwen3.8-Flash-Next-FP8 | no disponible | no disponible | GPU (FP8) | qwen-community-1.0 | Hugging Face |
| Qwen3.8-Flash-Next-Strata-tt-model | no disponible | 4.224 tokens (servidor) | Tenstorrent Blackhole P300x2 | qwen-community-1.0 + Apache-2.0 (bundle) | Hugging Face |

## Limitaciones y advertencias

- Requiere hardware Tenstorrent Blackhole P300x2 x 4 chips; no es ejecutable en GPUs ni en CPU.
- Un solo usuario concurrente (`max_num_seqs: 1`) y contexto por defecto de 4.224 tokens, lo que limita casos de conversaciones largas.
- El almacen de pesos ocupa ~242 GB en NVMe y la primera construccion puede llevar tiempo apreciable.
- Solo soporta generacion de texto; no se documenta vision, audio ni modo thinking.
- No hay datos de calidad (benchmarks MMLU/HumanEval/GSM8K) publicados en la model card; la unica metrica disponible es de rendimiento en hardware.
- La licencia de pesos es `qwen-community-1.0`, no Apache-2.0; es necesario revisar los terminos para uso comercial. El bundle (scripts y servidor) si es Apache-2.0.
- El proyecto es comunitario y no esta afiliado a Tenstorrent Inc.; las marcas mencionadas pertenecen a esa empresa.
- Riesgo de alucinacion y sesgos no documentados en la informacion disponible.
- La lista de idiomas soportados no esta en la model card.
- La configuracion del servidor y los commits de kernels estan fijados a una fecha concreta (13-12-2026); cambios en ttnn o en el runtime pueden romper la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-Flash-Next-Strata-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo base FP8: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.8-flash-next-strata-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tt-strata: https://github.com/XylolabsInc/tt-strata
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (repo de assets y empaquetado): https://github.com/XylolabsInc/tensix-bfp-gptq
