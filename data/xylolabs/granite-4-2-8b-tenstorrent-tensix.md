# Xylolabs/granite-4.2-8b-Tenstorrent-Tensix

## Resumen

`Xylolabs/granite-4.2-8b-Tenstorrent-Tensix` es una redistribucion cuantizada del modelo base `ibm-granite/granite-4.2-8b` de IBM, adaptada especificamente para la ejecucion en aceleradores NPU Tensix de Tenstorrent (chips Blackhole). Publicada por Xylolabs como proyecto comunitario independiente, la release no modifica el modelo original: ofrece pesos preempaquetados en formatos de punto flotante por bloques (`bfloat8_b` y `bfloat4_b`) que la pila de software `tt-metal`/`ttnn` y `tt-forge` consumen de forma nativa, evitando al desarrollador el paso de cuantizacion manual.

El modelo conserva las capacidades de `granite-4.2-8b`: generacion de texto en 12 idiomas (ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino), con foco en casos de uso empresariales como RAG, resumen, clasificacion e instrucciones. La cuantizacion se limita a las capas de atencion y MLP, manteniendo el resto en BF16, con dos niveles de compresion: BFP8 (10,1 GB empaquetados, KL media de 0,00487) y BFP4 (6,1 GB, KL media de 0,13995).

Su relevancia radica en que habilita la inferencia de un LLM de 8B en hardware Tenstorrent con precios de energia muy bajos: la medicion con `bfp4-packed` en un solo chip Blackhole p300c reporta 30,27 tok/s sostenidos con 67,1 W de consumo (2,22 J/token), y con `bfp8-packed` en 4 chips se alcanzan 34,09 tok/s sostenidos con 180,9 W, ademas de un prefill de 5.357 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de `ibm-granite/granite-4.2-8b`); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | ~8B (indicado por el nombre del modelo base); desglose exacto no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block floating point: `bfloat8_b` (BFP8) y `bfloat4_b` (BFP4) en capas de atencion y MLP; resto en BF16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados por formato (`bfp8-packed/`, `bfp4-packed/`); tamano total del repo 14,6 GB |
| Hardware objetivo | Tenstorrent Tensix (Blackhole p300c, TT-QuietBox 2) |
| Runtime requerido | `tensix-runner` >= v0.4.0, `ttnn` 0.83.0, `tt-metal`, `tt-forge` |

## Arquitectura y entrenamiento

La release no aporta entrenamiento nuevo: es una cuantizacion post-entrenamiento (GPTQ con precision de punto flotante por bloques) de `ibm-granite/granite-4.2-8b`. El esquema de compresion usa bloques con exponente compartido (`bfloat8_b` = 8 bits por valor, `bfloat4_b` = 4 bits por valor) que coinciden con las unidades de computo de los nucleos Tensix, de modo que la deconvolucion a BF16 se hace via `python -m tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`.

Los parametros que no pertenecen a atencion ni MLP se conservan en BF16 sin cuantizar. Las metricas de fidelidad reportadas por el autor son KL divergence media de 0,00487 (BFP8) y 0,13995 (BFP4) sobre 16.216 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano, en modo plano y con plantilla de chat). En Blackhole p300c con `bfp8-packed` en 4 chips se midio paridad greedy de 30+2 sobre 32 posiciones y PCC minimo por capa de 0,999865.

No se detallan en la informacion disponible los datos de preentrenamiento del modelo base (tokens, composicion del dataset, si hubo RLHF/DPO) ni el numero de parametros exactos.

## Capacidades

- Generacion de texto autoregresiva con plantilla de chat (chat template) verificada en las mediciones de fidelidad.
- Instrucciones y conversacion multiturno, heredadas del modelo base granite-4.2-8b.
- Soporte multilingue en 12 idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino.
- Ejecucion en NPU Tensix mediante trazas (`--trace`), con aceleracion de prefill y decodificacion.
- Ejecucion en paralelo multi-chip con tensor parallelism (TP4 con `FABRIC_1D_RING` en las mediciones del autor).
- Soporte de decodificacion MTP (multi-token prediction) aunque desactivado en las mediciones publicadas.
- Integracion con `tensix-runner` y con `oTensix` (nombre corto `granite4.2:8b`).
- Capacidades especificas de razonamiento, codigo, matemati- cas, tool calling o vision: no detalladas en la informacion proporcionada (propias del modelo base).

## Casos de uso

- Inferencia de bajo consumo energetico en borde o servidor: con `bfp4-packed` en un solo chip Blackhole se obtienen 30,27 tok/s sostenidos con 67,1 W, lo que permite desplegar un LLM de 8B en entornos con restricciones termicas o de energia (edge AI, laboratorios, kioscos).
- Asistentes conversacionales multilingues en produccion: la release conserva los 12 idiomas del modelo base y la plantilla de chat, por lo que puede atender usuarios en arabe, chino, coreano o checo sin modelos adicionales.
- Procesamiento de documentos en lote (RAG offline, resumen, extraccion): el prefill medido de 4.176 a 5.411 tok/s segun configuracion permite procesar prompts largos por lotes con buena relacion coste-energetico.
- Investigacion en hardware abierto: el repositorio sirve como caso reproducible para comparar fidelidad y rendimiento entre BFP4 y BFP8 sobre Tenstorrent Blackhole, con metricas detalladas de KL, PCC, TDP y J/token en `BENCHMARKS.md`.
- Pipelines de agentes con `tensix-runner`: la propia tarjeta incluye un prompt para agentes de codigo que arranca la ejecucion con un comando, orientado a desarrollo y evaluacion rapida de prototipos.
- Escalado horizontal con tensor parallelism: con `bfp8-packed` en 2 y 4 chips se mantiene la tasa de decodificacion (30,63 y 34,09 tok/s sostenidos) con consumo controlado (101,4 W y 180,9 W), util para servir varios usuarios concurrentes en un nodo TT-QuietBox 2.
- Evaluacion y ajuste de cuantizacion: los paquetes `bfp4-packed` y `bfp8-packed` permiten estudiar el compromiso compresion/fidelidad (KL 0,14 frente a 0,005) antes de decidir el formato de despliegue.

## Benchmarks y rendimiento

El autor publica mediciones en Tenstorrent Blackhole `p300c`, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`. La tabla original:

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.176,00 | 31,80 | 29,20 | 30,27 | 67,1 | 2,220 |
| `bfp8-packed/` | 1 | 4.348,24 | 28,00 | 26,38 | 27,92 | 69,7 | 2,497 |
| `bfp8-packed/` | 2 | 5.411,88 | 30,92 | 28,82 | 30,63 | 101,4 | 3,309 |
| `bfp8-packed/` | 4 | 5.357,07 | 34,31 | 31,75 | 34,09 | 180,9 | 5,307 |

Fidelidad de la cuantizacion (KL media sobre 16.216 posiciones de WikiText-2 test y Wikipedia en coreano, plano y con chat template):

| Carpeta | Formato | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion y MLP `bfloat4_b`, resto BF16 | 6,135 | 0,13995 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`, resto BF16 | 10,119 | 0,00487 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix de la familia Blackhole, validado en `p300c` y en TT-QuietBox 2.
- Memoria: el repo ocupa 14,6 GB; los paquetes individuales pesan 6,135 GB (BFP4) y 10,119 GB (BFP8).
- Configuracion minima: 1 chip `p300c` con `bfp4-packed` (30,27 tok/s sostenidos, 67,1 W) o con `bfp8-packed` (27,92 tok/s, 69,7 W).
- Configuracion recomendada para mayor rendimiento: `bfp8-packed` en 4 chips con TP4 y `FABRIC_1D_RING`, alcanzando 34,09 tok/s sostenidos y 5.357 tok/s de prefill.
- No se contempla GPU consumer (RTX 4090), AMD ni CUDA: el formato `bfloat4_b`/`bfloat8_b` es especifico de Tensix. Tampoco se referencia despliegue en vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Pila de software: `tensix-runner` >= v0.4.0, `ttnn` 0.83.0, `tt-metal`, `tt-forge`; runtime `oTensix` con alias `granite4.2:8b`.
- Latencia: la primera ejecucion compila los kernels y tarda mas; a partir de ahi se ejecuta con trazas (`--trace`).
- Consumo y eficiencia: de 67,1 W y 2,22 J/token (BFP4, 1 chip) a 180,9 W y 5,31 J/token (BFP8, 4 chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Rendimiento destacado | Disponibilidad |
|---|---|---|---|---|---|---|
| `Xylolabs/granite-4.2-8b-Tenstorrent-Tensix` (BFP8, 4 chips) | ~8B | No disponible | Tenstorrent Blackhole p300c | Apache 2.0 | 34,09 tok/s sostenidos, 5.357 tok/s prefill, 180,9 W | Hugging Face, repo Xylolabs |
| `Xylolabs/granite-4.2-8b-Tenstorrent-Tensix` (BFP4, 1 chip) | ~8B | No disponible | Tenstorrent Blackhole p300c | Apache 2.0 | 30,27 tok/s sostenidos, 2,22 J/token, 67,1 W | Hugging Face, repo Xylolabs |
| `ibm-granite/granite-4.2-8b` (modelo base sin cuantizar) | ~8B | No disponible | GPU NVIDIA o CPU | Apache 2.0 | Depende del hardware; no comparable directamente con las cifras de Tenstorrent | Hugging Face |
| Modelos de 7-8B sobre CUDA (Llama 3.1 8B, Qwen 2.5 7B, Mistral 7B) | 7-8B | 32K-128K (segun modelo) | GPU NVIDIA | Apache 2.0 / licencias propias | No disponibles cifras comparables en la informacion; los formatos son incompatibles con Tensix | Hugging Face |

Advertencia: las cifras de rendimiento solo son comparables entre modelos ejecutados sobre el mismo hardware; no se dispone de mediciones equiparables frente a modelos de 7-8B en GPU dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos solo se han validado para NPU Tenstorrent Tensix (Blackhole p300c con `ttnn` 0.83.0). No hay garantia ni soporte documentado para GPU NVIDIA, AMD, CPU o Apple Silicon.
- La cuantizacion BFP4 introduce una perdida notable (KL media 0,13995, aproximadamente 28 veces mayor que BFP8); puede degradar tareas sensibles a la precision como codigo o calculo.
- La fidelidad reportada se ha evaluado sobre texto en ingles y coreano; no hay mediciones publicadas para el resto de los 10 idiomas.
- No se detalla la longitud de contexto soportada en la informacion proporcionada; no debe asumirse que coincida con la del modelo base sin verificar la documentacion de IBM.
- Riesgo de alucinacion y sesgos propios del modelo base `ibm-granite/granite-4.2-8b`, no cuantificados en la informacion proporcionada.
- Requiere compilacion de kernels en la primera ejecucion, lo que incrementa el tiempo de arranque y exige versiones concretas de `tensix-runner` (>= v0.4.0) y `ttnn`.
- El proyecto es independiente y no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse avisos de la licencia y el archivo `NOTICE` con los cambios realizados respecto al modelo base.
- MTP (multi-token prediction) aparece desactivado en todas las mediciones publicadas; no hay datos de rendimiento con MTP habilitado.
- El numero de descargas (18) y los likes (0) indican una validacion comunitaria practicamente nula en la fecha de la informacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Model Zoo (guia de ejecucion): https://modelzoo.xylolabs.com/m/granite-4.2-8b-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio `oTensix`: https://github.com/XylolabsInc/oTensix
- Benchmarks (incluido en el repo): ./BENCHMARKS.md
