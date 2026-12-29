# Xylolabs/hydra-1-flash-Strata-tt-model

## Resumen

Hydra-1-Flash Strata TT-model es un artefacto de despliegue para el acelerador Tenstorrent Blackhole P300x2 que empaqueta el modelo base Perplexity AI hydra-1-flash (arquitectura MoE de 321.000 millones de parámetros) cuantizado a 2 y 3 bits mediante una calibración propia de Xylolabs. El artefacto ocupa 128,02 GB e incluye los pesos, los kernels compilados y la configuración necesaria para ejecutarse con `tt-model` sobre Linux x86_64 con dos tarjetas P300c en anillo 1x4 y 128 GB de GDDR6.

El problema que resuelve es ejecutar un modelo MoE de escala frontera fuera de GPUs convencionales, sobre hardware Tenstorrent, con un presupuesto de memoria de 30,4 GiB por chip y un consumo de 191,5 W de media. Con sharding de expertos tipo tensor-parallel sobre 4 chips (`STRATA_MOE_SHARDING=tp4_i`) alcanza 29,86 tok/s con 6,74 J/tok; con expertos enteros, 25,83 tok/s con 7,41 J/tok. La divergencia media KL frente a los pesos FP8 originales es de 0,251 (rango 95 %: 0,164-0,338) y el acuerdo top-1 es del 81,7 %.

Es relevante porque demuestra un flujo completo de cuantización calibrada sub-4 bits y despliegue estrecho (un solo usuario, texto únicamente, 4.224 tokens combinados de prompt más respuesta) para hardware de inferencia alternativo, reproducible con cuatro comandos de `tt-model`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) del modelo base hydra-1-flash; despliegue en Tenstorrent Blackhole P300x2 (4 chips, anillo 1x4) |
| Parametros totales | 321B (modelo base); 128,02 GB de pesos cuantizados en el artefacto |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens en total (prompt + respuesta) |
| Tipos de cuantizacion | pesos calibrados de 2 y 3 bits (derivados de FP8) |
| Idiomas soportados | no disponibles; la model card indica solo texto y pruebas en prosa en ingles |
| Licencia | MIT (pesos, Copyright 2026 Perplexity AI, Inc.); scripts Apache-2.0 (Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.) |
| Formato de pesos | artefacto `tt-model` (caché tt-model-cache con kernels compilados); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto hereda la arquitectura MoE del modelo base `perplexity-ai/hydra-1-flash` de Perplexity AI, de 321B parámetros, y la especializa para el acelerador Blackhole de Tenstorrent. Xylolabs aporta una cuantización calibrada de 2 y 3 bits (Tensix BFP-GPTQ) cuyos pesos se publican en el repositorio hermano `Xylolabs/hydra-1-flash-Strata`. El despliegue ocupa 30,4 GiB por chip en el perfil de expertos enteros; la variante `tp4_i` reparte los expertos por los cuatro chips.

No hay información sobre la composición del dataset de entrenamiento, el número de tokens vistos, ni si hubo RLHF o DPO en el modelo base. En el entrenamiento posterior, la cuantización se obtiene por calibración frente a los pesos FP8 originales, con evaluación de KL en 180 posiciones precedidas de entre 272 y 496 tokens. El artefacto incorpora kernels compilados por tt-strata y tt-model-manager, y desde el 28 de diciembre de 2026 los pesos calibrados se descargan en lugar de empaquetarse en el primer arranque.

## Capacidades

- Generación de texto en inglés en modo unicamente textual.
- Inferencia MoE de 321B parámetros de escala base, ejecutada sobre 4 chips Blackhole.
- Sharding de expertos configurable: expertos enteros o reparto tensor-parallel sobre los cuatro chips (`STRATA_MOE_SHARDING=tp4_i`).
- Servidor local compatible con el flujo de `tt-model`: `pull`, `serve`, `check` y `stop`, con puerto configurable.
- Modo de un solo usuario (`max_num_seqs: 1`), sin batching concurrente.
- No se indica soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Inferencia local de modelos frontera en hardware Tenstorrent: equipos que ya disponen de un TT-QuietBox 2 o un chasis P300x2 pueden servir el modelo sin adquirir GPUs de datacenter, con 191,5 W de consumo medio en el perfil completo.
- Evaluación de cuantización sub-4 bits: el artefacto permite reproducir sobre chip las métricas frente a FP8 (KL media 0,251 y top-1 del 81,7 %), útil para proyectos de investigación en compresión de modelos MoE.
- Generación interactiva de texto por un único usuario: el límite de 4.224 tokens admite turnos únicos o cadenas cortas en un asistente personal o interno, con 25,83-29,86 tok/s de decodificación.
- Benchmarking de inferencia sobre Blackhole: los perfiles publicados (ISL 512, OSL 128) ofrecen una línea base reproducible de TTFT (2,43-3,52 s), throughput de prompt (145,7-210,3 tok/s) y energía por token (6,74-7,41 J/tok).
- Prototipado de routing de expertos: la configuración `STRATA_MOE_SHARDING=tp4_i` frente al modo de expertos enteros permite medir el compromiso entre throughput y uso de memoria en topologías multipersona de Tenstorrent.
- Pipelines de automatización con agentes: la model card propone entregar la URL del modelo a un agente de programación para ejecutar el despliegue con `tt-model`, lo que sirve como escenario de despliegue automatizado desde cero en máquinas x86_64 Linux.

## Benchmarks y rendimiento

Rendimiento medido en TT-QuietBox 2 (180 W por chip), con MTP desactivado y CPU boost desactivado, sobre prosa en inglés:

| Profile | ISL | OSL | Users | TTFT | pp (tok/s) | tg (tok/s) | W | J/tok | Notes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 2,43 s | 210,3 | 25,83 | 191,5 | 7,41 | expertos enteros; d4096: 25,70 tok/s, 193,0 W; 30,4 GiB/chip |
| p300x2 | 512 | 128 | 1 | 3,52 s | 145,7 | 29,86 | 201,4 | 6,74 | `STRATA_MOE_SHARDING=tp4_i`, expertos repartidos entre 4 chips; d4096: 29,67 tok/s |

Precisión frente a los pesos FP8 originales, medida en chip en 180 posiciones con 272-496 tokens de contexto previo:

| Weights | Size | KL WikiText | KL chat | KL held-out | Mean KL (95 %) | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Calibrados, 2 y 3 bits | 128,02 GB | 0,444 | 0,174 | 0,135 | 0,251 (0,164-0,338) | 81,7 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: 128 GB de pesos descargados; 30,4 GiB por chip en el perfil p300x2 con expertos enteros.
- Tarjeta obligatoria: Blackhole P300x2, compuesto por 2× P300c en anillo 1x4, con 128 GB de GDDR6; no cabe en GPU de consumo (RTX 4090, 24 GB, es insuficiente para 128 GB de pesos).
- Plataforma: Linux x86_64 con TT-KMD ≥ 2.11.
- Opciones de despliegue: `tt-model` (tt-model-manager) con los comandos `pull`, `serve`, `check` y `stop`; el primer arranque descarga los pesos (128 GB) y compila kernels. No se listan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 2,43-3,52 s con ISL 512, generación de 25,83-29,86 tok/s, procesado de prompt de 145,7-210,3 tok/s, consumo de 191,5-201,4 W y 6,74-7,41 J/tok con 180 W por chip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| hydra-1-flash-Strata-tt-model | 321B (MoE) | 4.224 tokens | 25,83-29,86 tok/s; KL 0,251 frente a FP8 | MIT / scripts Apache-2.0 | Hugging Face y `tt-model` |
| perplexity-ai/hydra-1-flash (base, FP8) | 321B (MoE) | no disponible | referencia de precisión (KL 0) | no disponible | Hugging Face |
| Xylolabs/hydra-1-flash-Strata (pesos calibrados) | 321B (MoE) | no disponible | misma precisión que el artefacto TT, 128,02 GB | MIT (pesos) | Hugging Face |

No hay información de modelos comparables de otros proveedores sobre Blackhole en la documentación facilitada.

## Limitaciones y advertencias

- Una sola secuencia en vuelo (`max_num_seqs: 1`): no apto para servir a varios usuarios concurrentes.
- Límite de 4.224 tokens entre prompt y respuesta, muy inferior a ventanas habituales en modelos de esta escala.
- Solo texto; no hay visión, audio ni capacidades multimodales documentadas.
- La cuantización a 2 y 3 bits introduce una divergencia KL media de 0,251 (hasta 0,338 en el límite superior del intervalo del 95 %) y un acuerdo top-1 del 81,7 % respecto a FP8; el modelo base original y los pesos calibrados de Xylolabs son alternativas si se necesita mayor fidelidad.
- La model card no documenta sesgos, riesgo de alucinación ni comportamiento fuera del inglés; las pruebas se hicieron con prosa en inglés.
- Requiere TT-KMD ≥ 2.11 y un chasis Blackhole P300x2; no es ejecutable en GPUs estándar ni consumer con los datos disponibles.
- Los pesos publicados durante el cambio del 28 de diciembre de 2026 requieren volver a hacer `pull` y sustituyen el `store` anterior en el siguiente arranque.
- No hay integración con runtimes de propósito general (vLLM, llama.cpp, Ollama, TGI) descrita; el despliegue depende de tt-model y del proyecto tt-strata.
- Los scripts son Apache-2.0 y los pesos MIT, sin restricción de uso comercial declarada, pero conviene confirmar la licencia del modelo base con su propio repositorio.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc. Blackhole, Tensix y Wormhole son marcas de Tenstorrent.

## Enlaces

- Modelo: https://huggingface.co/Xylolabs/hydra-1-flash-Strata-tt-model
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Pesos calibrados: https://huggingface.co/Xylolabs/hydra-1-flash-Strata
- Runtime tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Proyecto Tensix BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Logotipos de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg y https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup-dark.svg
- Metodología de benchmarks: BENCHMARKS.md (referenciado en la model card; no se proporciona URL directa)
