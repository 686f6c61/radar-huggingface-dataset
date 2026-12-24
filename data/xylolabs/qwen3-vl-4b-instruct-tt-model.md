# Xylolabs/Qwen3-VL-4B-Instruct-tt-model

## Resumen

Qwen3-VL-4B-Instruct-tt-model es un bundle de despliegue publicado por Xylolabs que empaqueta los pesos cuantizados en bfp4 del modelo Qwen/Qwen3-VL-4B-Instruct para ejecutarlo sobre un chip Tenstorrent Blackhole P150. El paquete resuelve el problema de llevar un modelo multimodal de 4.000 millones de parametros a un acelerador no convencional con un servidor HTTP compatible con la API de OpenAI, usando tensix-runner y tensix-kernels sobre ttnn 0.83.0.

El bundle no incluye pesos propios: carga los pesos ya preparados desde Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix (commit 4d2644895fe2, directorio bfp4-packed, 4,14 GB), derivados del modelo base de Qwen y liberados con licencia Apache-2.0. La cuantizacion bfp4 y el empaquetado han sido preparados con el proyecto tensix-bfp-gptq.

Su relevancia practica es acotada pero concreta: ofrece un camino reproducible (tt-model pull y tt-model serve) para ejecutar inferencia de texto en hardware Blackhole de consumo, con metricas publicadas de TTFT, throughput y consumo energetico, pero con restricciones explicitas de un solo usuario y sin enrutado de imagen ni audio por el endpoint HTTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-VL-4B-Instruct; bundle de despliegue para Tenstorrent Blackhole) |
| Parametros totales | 4B (heredados del modelo base) |
| Parametros activos | no disponible (no es un MoE segun la informacion disponible) |
| Longitud de contexto | 4.224 tokens por defecto en este bundle (max_num_seqs: 1) |
| Tipos de cuantizacion | bfp4 (bfp4-packed) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (scripts y servidor: Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos con licencia upstream apache-2.0) |
| Formato de pesos | bfp4-packed, cargados desde Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix (4,14 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3-VL-4B-Instruct, un transformer de 4.000 millones de parametros con capacidad multimodal original. Este repositorio no ha entrenado ni afinado el modelo: es un paquete de inferencia que prepara los pesos en formato bfp4 (packed) y los ejecuta mediante tensix-runner y tensix-kernels sobre ttnn 0.83.0, con commits fijados en install.sh.

La cuantizacion en bfp4 probablemente se ha generado con tensix-bfp-gptq (el repositorio del proyecto contiene esos assets), aunque la model card no detalla el esquema GPTQ, los datos de calibracion, el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original recibio RLHF o DPO. Tampoco se describe ninguna innovacion de decodificacion especulativa: las mediciones indican explicitamente "plain decode without MTP".

## Capacidades

- Generacion de texto en un servidor HTTP compatible con OpenAI (pipeline text-generation).
- Razonamiento y conversacion multi-turno, limitados a una sola secuencia simultanea.
- Soporte de tool calling: el quickstart incluye la comprobacion `tt-model check --tools`.
- Gestion del ciclo de vida del modelo con tt-model (pull, serve, check, stop).
- Inferencia sobre hardware Tenstorrent Blackhole (un chip P150 de 32 GB GDDR6), con perfiles p150, p300 y p300x2.
- Vision y audio: el modelo base es multimodal, pero en este bundle no estan disponibles; el endpoint HTTP solo sirve texto.
- Multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat local con API compatible con OpenAI: se lanza con `tt-model serve ... --port 20000` y el cliente apunta al endpoint, util para prototipos que no quieren depender de GPU NVIDIA.
- Asistentes con tool calling en un entorno controlado: el comando `tt-model check --tools` valida el soporte de funciones, lo que permite integrar el modelo en agentes sencillos de un solo hilo.
- Evaluacion de hardware Blackhole para equipos de infraestructura: las metricas publicadas (TTFT, pp, tg, vatios y J/tok) permiten comparar p150, p300 y p300x2 antes de comprar o desplegar equipos.
- Prototipado en laboratorio de investigacion: con 4.224 tokens de contexto por defecto y batch 1, sirve para experimentos de generacion de texto con memoria corta y un unico usuario.
- Generacion de texto en entornos con limite de potencia: el perfil p150 reporta 75,3 W en la medicion, lo que resulta relevante donde el consumo es una restriccion.
- Servicio interno de bajo trafico: al fijar max_num_seqs a 1, el despliegue es adecuado para colas de una peticion simultanea, por ejemplo un asistente personal o un generador de resumentes por lotes.

## Benchmarks y rendimiento

La model card publica metricas de rendimiento, no de calidad de los benchmarks habituales (MMLU, HumanEval, GSM8K). Los datos de rendimiento son los siguientes:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 97,3 | 5.264,8 | 98,00 | 75,3 | 0,765 | 1 chip bfp4-packed (d4096: 81,92) |
| p300 | 512 | 128 | 1 | 102,8 | 4.980,5 | 109,39 | 118,7 | 0,960 | 2 chips bfp4-packed (d4096: 95,80) |
| p300x2 | 512 | 128 | 1 | 88,4 | 5.789,3 | 125,93 | 204,7 | 1,403 | 4 chips bfp4-packed (d4096: 113,82) |

Mediciones realizadas en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion simple sin MTP, ttnn 0.83.0, telemetria hwmon a 4 Hz).

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Un chip Tenstorrent Blackhole de 32 GB GDDR6 (perfiles p150 con 1 chip, p300 con 2 chips y p300x2 con 4 chips).
- Linux x86_64, TT-KMD >= 2.11 y tt-model-manager.
- SFPI 7.96.0, provisionado en el venv del bundle por install.sh si no esta presente.
- Pesos: 4,14 GB en bfp4-packed.
- No compatible con GPU NVIDIA ni AMD en este bundle: el stack es especifico de Tenstorrent.
- Compilacion inicial: el primer arranque compila kernels TT-NN por longitud de prompt en .tt-cache, por lo que la primera respuesta de cada longitud tiene coste adicional.
- Despliegue: tt-model (pull, serve, check, stop), con servidor HTTP OpenAI-compatible; las etiquetas mencionan vllm pero la model card describe el servidor de tt-model.
- Latencia y throughput: TTFT de 88,4 a 102,8 ms y tg de 98 a 125,93 tok/s con ISL 512 y OSL 128, batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-tt-model | 4B | 4.224 tokens (bundle) | Blackhole P150/P300 | apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3-VL-4B-Instruct | 4B | no disponible | GPU NVIDIA/AMD (formato original) | apache-2.0 | Hugging Face, modelo base |
| Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix | 4B | no disponible | Blackhole (bfp4-packed, 4,14 GB) | apache-2.0 | Hugging Face, pesos consumidos por este bundle |
| Alternativas de 4B en Tenstorrent | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se sirve texto: la imagen y el audio del modelo base no se enrutan a traves del endpoint HTTP.
- Atendimiento de un solo usuario (max_num_seqs: 1) y contexto por defecto de 4.224 tokens; no es adecuado para cargas concurrentes ni documentos largos.
- El primer arranque compila kernels TT-NN por longitud de prompt en .tt-cache, lo que anade latencia inicial.
- Requiere obligatoriamente Linux x86_64, un chip Tenstorrent Blackhole de 32 GB y TT-KMD >= 2.11; no hay soporte para GPU comercial en este bundle.
- Riesgo de alucinacion: no se documentan evaluaciones de calidad ni mitigaiones especificas; al ser un modelo de 4B cuantizado en bfp4, debe esperarse mayor degradacion frente al original en tareas de razonamiento y matematicas.
- Sesgos y comportamiento multilingue: no documentados en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Proyecto con muy poca traccion publica (0 descargas y 0 likes al consultar): debe evaluarse con cautela cualquier despliegue en produccion.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-tt-model
- Pesos utilizados: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
