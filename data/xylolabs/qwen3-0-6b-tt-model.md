# Xylolabs/Qwen3-0.6B-tt-model

## Resumen

Xylolabs/Qwen3-0.6B-tt-model es un paquete de despliegue ("bundle") que permite ejecutar el modelo base Qwen/Qwen3-0.6B sobre aceleradores Tenstorrent Blackhole (perfil P150, un chip por tarjeta). Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y no es un modelo nuevo: es una receta reproducible —scripts de instalacion, servidor HTTP compatible con la API de OpenAI y pesos empaquetados— para cargar Qwen3-0.6B en hardware Tensix usando `tensix-runner`, `tensix-kernels` y `ttnn==0.83.0`.

El problema que resuelve es la falta de soporte "listo para usar" de modelos LLM habituales en hardware Tenstorrent: el bundle fija versiones de commits, provisiona SFPI 7.96.0 en un entorno virtual y expone comandos `tt-model pull/serve/check` que dejan un endpoint de inferencia escuchando en el puerto 20000. Los pesos se descargan de un repositorio hermano (Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix) en formato `bfp4-packed` (block floating point de 4 bits), unos 0.88 GB.

Es relevante ahora porque demuestra que un modelo Qwen3 de 0,6 B de parametros puede servirse en un chip Blackhole de 32 GB GDDR6 con cuantizacion bloque de 4 bits y rendimiento medido (285 tok/s de generacion en un chip a 48,6 W, con TTFT de 37,4 ms para 512 tokens de entrada). La ficha documenta la licencia Apache-2.0 del bundle y del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only del modelo base Qwen/Qwen3-0.6B; empaquetado y acelerado en hardware Tenstorrent Tensix (Blackhole) mediante ttnn 0.83.0 |
| Parametros totales | 0,6 B (heredados del modelo base Qwen/Qwen3-0.6B) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | 4.224 tokens por defecto en este bundle (ventana de servicio configurada con `max_num_seqs: 1`) |
| Tipos de cuantizacion | `bfp4-packed` (block floating point 4 bits), 0,88 GB de pesos |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 (bundle y pesos; los pesos conservan la licencia upstream apache-2.0) |
| Formato de pesos | Pesos binarios empaquetados `bfp4-packed/` distribuidos en Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix (commit `4c5d5db4b87b`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3-0.6B, un transformer decoder-only de 0,6 B de parametros de la familia Qwen3 de Alibaba. Este repositorio no aporta entrenamiento propio: es un `finetune`/derivado del base indicado en los metadatos (`base_model:finetune:Qwen/Qwen3-0.6B`), orientado exclusivamente a la ejecucion en hardware.

La innovacion tecnica esta en la capa de ejecucion: los pesos se almacenan en `bfp4-packed` (block floating point de 4 bits), un formato de cuantizacion por bloques que reduce el peso a 0,88 GB y se mapea eficientemente a las unidades Tensix. El bundle integra `tensix-runner` y `tensix-kernels` con commits fijados en `install.sh`, sobre `ttnn==0.83.0`, y ofrece un servidor HTTP compatible con OpenAI. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de RLHF o DPO; esos datos corresponden al modelo base publicado por Qwen y no aparecen en esta ficha.

## Capacidades

- Generacion de texto en formato autoregresivo, servida por un endpoint HTTP compatible con la API de OpenAI.
- Modo de razonamiento (thinking mode) y soporte de tool calling del Qwen3 base: el bundle incluye un comando de verificacion especifico, `tt-model check --tools`.
- Inferencia por lotes de un solo usuario (`max_num_seqs: 1`) con prompt de hasta 4.224 tokens por defecto.
- Ejecucion en aceleradores Tenstorrent Blackhole con varios perfiles: un chip (P150), dos chips (P300) y cuatro chips (P300x2).
- Sistema de cache de kernels TT-NN (`.tt-cache`) que compila por longitud de prompt en el primer arranque.
- Gestionado mediante `tt-model` (tt-model-manager), con subcomandos `pull`, `serve`, `check` y `stop`.
- Idiomas soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat local sobre hardware Tenstorrent: con `tt-model serve` se levanta un endpoint compatible con OpenAI en el puerto 20000; cualquier cliente que hable con la API de OpenAI (por ejemplo, un cliente Python con `base_url` reemplazada) consume el modelo sin cambios de codigo.
- Asistentes con razonamiento corto en el borde: el Qwen3 base soporta thinking mode y este bundle computa a 285 tok/s de generacion en P150 con 48,6 W de consumo, por lo que encaja en despliegues de baja potencia para tareas de clasificacion y resumen.
- Prototipos de agentes con tool calling: el comando `tt-model check --tools` valida el soporte de herramientas; el modelo puede encadenar llamadas cortas dentro de su ventana de 4.224 tokens.
- Evaluacion comparativa de hardware: los perfiles P150, P300 y P300x2 permiten medir escalado multi-chip con las metricas publicadas (TTFT, pp, tg, W, J/tok) y comparar frente a GPU.
- Integracion en pipelines de CI para la propia carga del modelo: `tt-model pull Xylolabs/Qwen3-0.6B-tt-model --with-weights` y `tt-model check` permiten validar que el bundle instala y responde antes de desplegar.
- Generacion de codigo asistida o autocompletado en entornos con hardware Tenstorrent donde no hay GPU NVIDIA, aprovechando que el modelo base Qwen3-0.6B esta orientado a generacion de texto y codigo.
- Documentacion y pruebas de migracion a `bfp4`: el bundle sirve como referencia para validar el flujo de pesos `bfp4-packed` y los kernels Tensix antes de portar modelos mas grandes.

## Benchmarks y rendimiento

| Profile | ISL | OSL | Users | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 37,4 | 13.696,2 | 285,47 | 48,6 | 0,154 | 1 chip bfp4-packed (d4096: 194,30) |
| p300 | 512 | 128 | 1 | 40,6 | 12.600,2 | 297,98 | 82,4 | 0,255 | 2 chips bfp4-packed (d4096: 228,08) |
| p300x2 | 512 | 128 | 1 | 40,0 | 12.788,9 | 297,73 | 157,2 | 0,479 | 4 chips bfp4-packed (d4096: 223,53) |

Las cifras se midieron en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion simple sin MTP, ttnn 0.83.0, telemetria hwmon a 4 Hz). No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad.

## Requisitos de hardware

- Requiere Linux x86_64, un chip Tenstorrent Blackhole (P150) con 32 GB GDDR6 y el driver TT-KMD >= 2.11.
- Perfiles soportados: un chip (P150), dos chips (P300) y cuatro chips (P300x2, TT-QuietBox 2).
- Pesos: 0,88 GB en `bfp4-packed`; consume memoria de dispositivo adicional para cache de kernels y KV cache.
- No cabe en GPU de consumo NVIDIA ni AMD: el bundle esta restringido al backend Tenstorrent `ttnn`.
- Opciones de despliegue: `tt-model pull/serve/check/stop` (envuelve un servidor HTTP compatible con OpenAI) y, por debajo, `tensix-runner`, `tensix-kernels` y `ttnn==0.83.0`; el primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`.
- Latencia y throughput medidos (un chip, batch 1, ISL 512 / OSL 128): TTFT 37,4 ms, 13.696 tok/s de prefill, 285,47 tok/s de generacion, 0,154 J/tok.
- Instalacion: `install.sh` provisiona SFPI 7.96.0 en el entorno virtual del bundle si es necesario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Rendimiento publicado |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-0.6B-tt-model | 0,6 B | 4.224 tokens (configuracion del bundle) | Apache-2.0 | Tenstorrent Blackhole | TTFT 37,4 ms, 285,47 tok/s tg en P150; metricas de calidad no disponibles |
| Qwen/Qwen3-0.6B (base) | 0,6 B | no disponible en esta ficha | Apache-2.0 | GPU/CPU genericos | no disponible en esta ficha |
| Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix | 0,6 B | no disponible | apache-2.0 (upstream) | Tenstorrent | no disponible (solo pesos) |

No se dispone de cifras de calidad ni de modelos comparables medidos en el mismo hardware dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Servicio de un solo usuario: `max_num_seqs: 1` impide servir peticiones concurrentes sin batching.
- Contexto reducido por defecto: 4.224 tokens; tareas que requieran ventanas mayores no estan soportadas con la configuracion actual.
- Primer arranque lento: compila kernels TT-NN por longitud de prompt en `.tt-cache`; es necesario precalentar o aceptar latencia inicial.
- Dependencia estricta de plataforma: Linux x86_64, chip Blackhole, TT-KMD >= 2.11 y ttnn 0.83.0; no ejecuta en GPU convencional.
- Riesgo de alucinacion propio de un modelo de 0,6 B, apreciable en tareas abiertas o de conocimiento factual extenso.
- Idiomas soportados no disponibles en la informacion proporcionada; no se puede garantizar cobertura multilingue mas alla del modelo base.
- Licencia Apache-2.0 en bundle y pesos permite uso comercial, pero los pesos provienen de un repositorio aparte y mantienen la licencia upstream; conviene verificar las condiciones de Qwen3-0.6B antes de produccion.
- Proyecto comunitario: no esta afiliado, avalado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Repositorio muy reciente (creado el 2026-12-20) y sin descargas ni likes: madurez y soporte comunitario no demostrados.

## Enlaces

- Repositorio Hugging Face del bundle: https://huggingface.co/Xylolabs/Qwen3-0.6B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Pesos en formato Tenstorrent: https://huggingface.co/Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix
- `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
