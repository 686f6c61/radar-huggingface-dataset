# Xylolabs/InternVL3.5-8B-tt-model

## Resumen

InternVL3.5-8B-tt-model es un bundle de despliegue empaquetado por Xylolabs para ejecutar el modelo multimodal de código abierto OpenGVLab/InternVL3_5-8B sobre aceleradores Tenstorrent Blackhole. El paquete no modifica la arquitectura del modelo base: proporciona scripts de instalación, manifiesto, kernels Tensix y pesos cuantizados en bfp4-packed (6,41 GB) listos para servirse mediante un servidor HTTP compatible con la API de OpenAI sobre `ttnn==0.83.0`.

La relevancia de esta publicación es de infraestructura: permite ejecutar un modelo de 8.000 millones de parámetros en una única chip Blackhole P150 con 83 W de consumo y 77,74 tokens por segundo en decodificación, y escalar a 2 o 4 chips (P300 y P300x2) alcanzando 118,38 y 114,95 tokens por segundo respectivamente. El contenido publicado corresponde únicamente a la rama de texto (`text-bfp4-packed`), por lo que las capacidades de visión del modelo base no están cubiertas en este bundle.

El proyecto se distribuye bajo Apache-2.0, con pesos derivados de InternVL3_5-8B (también Apache-2.0), y se posiciona como un caso de despliegue alternativo a GPU para entornos con hardware Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base InternVL3.5-8B; bundle cuantizado en bfp4-packed para Tensix/Blackhole) |
| Parametros totales | ~8.000 millones (modelo base InternVL3_5-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.224 tokens (`max_model_len = 4224` en el servidor publicado) |
| Tipos de cuantizacion | bfp4 (bfp4-packed), formato propio de Tensix |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos propios bfp4-packed (`text-bfp4-packed/`, 6,41 GB) en el repo de pesos Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix |
| Runtime | `ttnn==0.83.0`, `tt-model-manager`, OpenAI-compatible HTTP server |
| Hardware objetivo | Tenstorrent Blackhole P150 (1 chip), P300 (2 chips), P300x2 (4 chips) |
| Requisitos de sistema | Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 (provisto por `install.sh`) |

## Arquitectura y entrenamiento

El modelo subyacente es OpenGVLab/InternVL3_5-8B, un transformer denso de aproximadamente 8.000 millones de parámetros de la familia InternVL 3.5 desarrollada por OpenGVLab. La contribución de Xylolabs consiste en la cuantización de los pesos de la torre de texto a bfp4-packed y la compilación de kernels Tensix específicos para la microarquitectura Blackhole, junto con un manifiesto de despliegue y scripts de provisión. No se ha publicado en la información disponible información sobre datos de entrenamiento, número de tokens, composición del dataset ni proceso de alineación (RLHF/DPO); esos detalles corresponden al modelo base y no aparecen en la model card del bundle.

La innovación técnica destacable de este paquete es el pipeline de ejecución sobre TT-NN: los kernels se compilan per prompt length en `.tt-cache` en el primer arranque, lo que introduce un coste inicial de compilación a cambio de latencia reducida en ejecuciones posteriores. El servidor expone un único request concurrente (`max_num_seqs = 1`) con una longitud máxima de modelo de 4.224 tokens. Los pesos bfp4-packed reducen la huella a 6,41 GB frente a los ~16 GB que ocuparía el modelo en bf16, habilitando la ejecución en una sola chip Blackhole.

## Capacidades

- Generación de texto autoregresiva en inglés y otros idiomas del modelo base (idiomas exactos no disponibles).
- Razonamiento, código y matemáticas heredados de InternVL3_5-8B.
- Tool calling / function calling mediante el servidor HTTP compatible con OpenAI; el changelog del 2026-12-30 indica que las llamadas a herramientas conservan los tipos de los argumentos.
- Streaming de respuestas en el servidor, con soporte para listas y ocultación de stop strings (según changelog).
- Capacidades multimodales (visión) del modelo base no están expuestas en este bundle, que solo publica la rama `text-bfp4-packed`.
- Modo de pensamiento (thinking) del modelo base no documentado en la información disponible.
- Soporte de agentes multi-paso limitado por `max_num_seqs = 1` y `max_model_len = 4224`.

## Casos de uso

- Servicio de texto compatible con OpenAI en hardware Tenstorrent: sustituir un endpoint de GPU por una chip Blackhole P150 con 83 W de consumo para atender peticiones de generación de texto mediante `tt-model serve`, integrándose con clientes que hablan la API de OpenAI sin cambios de código.
- Copiloto de programación en entornos con hardware restringido: las llamadas a herramientas conservan tipos de argumentos, lo que permite conectar el modelo a herramientas de edición de archivos y ejecución de tests desde un agente local.
- Despliegue en rack de bajo consumo: con P300 (2 chips, 141,8 W) se alcanzan 118,38 tokens/s de decodificación, adecuado para entornos edge con restricción térmica o energética.
- Evaluación comparativa de cuantización bfp4: el bundle permite medir KL divergence y answer-check accuracy frente al modelo base, útil para equipos que validan la pérdida de calidad de bfp4 antes de adoptar la plataforma.
- Prototipado de agentes con streaming: el servidor soporta streaming con listas y ocultación de stop strings, permitiendo construir demos de asistentes conversacionales con respuestas incrementales.
- Batch de baja concurrencia con TTFT controlado: con TTFT de 64,9 ms en P300x2 (4 chips) para ISL 512 y OSL 128, es viable en tareas interactivas de una sola sesión simultánea, como asistencia técnica interna con usuarios secuenciales.

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 122,6 | 4.176,8 | 77,74 | 83,0 | 0,997 | 1 chip; d4096: 67,74 tok/s |
| p300 | 512 | 128 | 1 | 87,0 | 5.881,9 | 118,38 | 141,8 | 1,115 | 2 chips; d4096: 101,30 tok/s |
| p300x2 | 512 | 128 | 1 | 64,9 | 7.892,1 | 114,95 | 228,6 | 1,852 | 4 chips; d4096: 101,45 tok/s |

Medidas realizadas en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`). No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; la model card remite a Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix para KL divergence y answer-check accuracy.

## Requisitos de hardware

- Memoria requerida: pesos bfp4-packed de 6,41 GB; cabe en la memoria de una única chip Blackhole P150.
- GPU/accelerador recomendado: Tenstorrent Blackhole P150 (1 chip), P300 (2 chips) o P300x2 (4 chips, QuietBox 2).
- No compatible con GPU NVIDIA/AMD consumer ni de datacenter; el despliegue necesita hardware Tenstorrent.
- Sistema: Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0.
- Opciones de despliegue: `tt-model-manager` (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`) con servidor HTTP compatible con OpenAI en el puerto configurado (ejemplo: 20000).
- Concurrencia: `max_num_seqs = 1` (un request simultáneo); `max_model_len = 4224`.
- Latencia y throughput: ver tabla de benchmarks; tg entre 77,74 y 118,38 tok/s según configuración de chips; TTFT de 64,9 a 122,6 ms para ISL 512 / OSL 128.
- Eficiencia: 0,997 J/tok en P150, 1,115 J/tok en P300, 1,852 J/tok en P300x2.
- Primer arranque: compilación de kernels TT-NN por longitud de prompt en `.tt-cache`, con coste inicial no cuantificado en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware / runtime | Notas |
|---|---|---|---|---|---|
| InternVL3.5-8B-tt-model (este) | ~8B | 4.224 tokens | Apache-2.0 | Tenstorrent Blackhole + ttnn 0.83.0 | Solo rama de texto bfp4 |
| OpenGVLab/InternVL3_5-8B | ~8B | no disponible en la info | Apache-2.0 | GPU NVIDIA/AMD, transformers/vLLM | Modelo base multimodal completo |
| Qwen2.5-7B-Instruct | ~7,6B | 32.768+ tokens | Apache-2.0 | GPU NVIDIA/AMD, vLLM/llama.cpp | Alternativa densa de tamaño similar; sin bundle Tenstorrent documentado en la info |
| Llama 3.1 8B Instruct | ~8B | 128.000 tokens | Llama 3.1 Community License | GPU NVIDIA/AMD, vLLM/llama.cpp | Contexto mucho mayor; licencia con restricciones de uso |

Los datos de los modelos alternativos no provienen de la información proporcionada en la búsqueda; se incluyen como referencia de categoría y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Contexto muy limitado: `max_model_len = 4224` tokens, inferior al del modelo base y a las alternativas habituales de 8B, lo que restringe casos de uso con documentos largos o conversaciones extensas.
- Sin concurrencia: `max_num_seqs = 1` impide servir múltiples usuarios simultáneos; el throughput agregado depende de encolar peticiones.
- Plataforma altamente específica: requiere hardware Tenstorrent Blackhole, TT-KMD >= 2.11 y Linux x86_64; no ejecutable en GPU convencional.
- Cobertura incompleta del modelo base: el bundle solo publica la rama de texto; las capacidades de visión de InternVL3.5-8B no están disponibles, pese a que el pipeline_tag declarado es `text-generation`.
- Cuantización bfp4: la cuantización a 4 bits implica pérdida de precisión frente a bf16; no se publican en la model card del bundle los valores de KL divergence ni de accuracy (remitidos a otro repositorio).
- Coste de arranque: la compilación de kernels TT-NN por longitud de prompt en `.tt-cache` añade latencia al primer uso de cada longitud.
- Idiomas no declarados: la model card no enumera idiomas soportados; el comportamiento multilingüe debe validarse.
- Riesgo de alucinación y sesgos del modelo base no documentado en la información disponible.
- Licencia: scripts y manifiesto Apache-2.0 (Copyright 2026 Jiyong Youn (hletrd) y Xylolabs Inc.); los pesos heredan la licencia Apache-2.0 de OpenGVLab/InternVL3_5-8B, compatible con uso comercial.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; Blackhole, Tensix y Wormhole son marcas registradas de Tenstorrent.
- Sin historial de uso: 0 descargas y 0 likes en el momento de la consulta; el paquete es reciente (creado el 2026-12-20) y su changelog del 2026-12-30 indica correcciones activas, por lo que la estabilidad en producción no está contrastada.

## Enlaces

- Hugging Face (bundle): https://huggingface.co/Xylolabs/InternVL3.5-8B-tt-model
- Pesos cuantizados: https://huggingface.co/Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-8B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/internvl3.5-8b-tt-model/
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (referenciado en los assets de la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
