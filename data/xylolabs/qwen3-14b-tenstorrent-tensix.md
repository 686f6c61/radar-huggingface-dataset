# Xylolabs/Qwen3-14B-Tenstorrent-Tensix

## Resumen

Qwen3-14B-Tenstorrent-Tensix es una exportacion cuantizada en `bfloat4_b` (block floating point de 4 bits, formato propietario de Tenstorrent basado en `bfloat16_b`) del modelo Qwen/Qwen3-14B, publicada por Xylolabs y empaquetada en teselas (tiles) para aceleradores Tenstorrent Tensix, en concreto Blackhole. El objetivo es ejecutar un modelo de 14.000 millones de parametros sobre NPUs Tenstorrent con `ttnn`/`tt-metal` y un runtime propio, `tensix-runner`, sin pasar por GPUs NVIDIA.

El repositorio ocupa 10,6 GB en disco, con una unica carpeta `bfp4-packed/` que codifica atencion y MLP en `bfloat4_b` y mantiene el resto en `bf16`. Segun la model card, la cuantizacion preserva un 92,40 % de top-1 y una divergencia KL media de 0,0327 medida sobre 16.240 posiciones en ingles y coreano (WikiText-2 y Wikipedia coreana), lo que sugiere una perdida de fidelidad moderada frente al modelo base en precision completa.

Es relevante para desarrolladores que trabajan con hardware alternativo a GPU: convierte Qwen3-14B en un artefacto reproducible y ejecutable en Blackhole p300c con cifras documentadas de decodificacion (hasta 59,51 tok/s con TP2 y 149,6 W), lo que permite evaluar coste energetico por token (en torno a 2 J/tok) frente a despliegues convencionales. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Qwen3-14B, no disponible el detalle interno en esta ficha) |
| Parametros totales | ~14.000 millones (modelo base Qwen3-14B); no disponible el recuento exacto del checkpoint exportado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-14B; no se documenta en la ficha) |
| Tipos de cuantizacion | `bfloat4_b` (block floating point 4 bits) en atencion y MLP; resto en `bf16`; formato empaquetado en teselas propio de Tensix |
| Idiomas soportados | no disponible explicitamente; la evaluacion de fidelidad usa ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en `bfp4-packed/` (teselas Tensix); descompresion a `bf16` para Transformers mediante `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El checkpoint no es un modelo entrenado desde cero, sino una exportacion cuantizada con GPTQ de Qwen/Qwen3-14B (el nombre del repositorio de herramientas, `tensix-bfp-gptq`, indica que la cuantizacion se hizo por GPTQ en formato block floating point). La arquitectura subyacente es la de Qwen3-14B, un transformer decoder-only denso de unos 14.000 millones de parametros; la model card no detalla datos de entrenamiento, tokens, composicion del dataset ni si hubo RLHF o DPO, por lo que esa informacion no esta disponible en esta ficha.

La innovacion tecnica reside en el formato de pesos: `bfloat4_b` es una representacion de punto flotante en bloques de 4 bits que compartir exponente por bloque, adaptada a las unidades de calculo Tensix. Los pesos se almacenan en teselas (`bfp4-packed/`) para evitar reordenaciones en tiempo de ejecucion sobre la NPU. La evaluacion reportada (KL media 0,0327, top-1 92,40 % sobre 16.240 posiciones) es un test de fidelidad frente al modelo en `bf16`, no un benchmark de tareas; para el resto de evaluaciones, la card remite a `BENCHMARKS.md` del repositorio.

## Capacidades

- Generacion de texto autoregresiva en ingles (capacidad verificada por la evaluacion de fidelidad); capacidades multilingues completas no documentadas, aunque la evaluacion cubre coreano.
- Razonamiento y generacion de codigo heredados de Qwen3-14B; la model card no documenta evaluaciones de codigo, matematicas o razonamiento para esta exportacion.
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta soporte explicito de agentes o razonamiento multi-paso en la card; si el modelo base Qwen3-14B usa etiquetas think para modos de pensamiento, la card no lo indica para este checkpoint.
- No se documenta vision ni audio: el pipeline es `text-generation`.
- Ejecucion en NPU Tenstorrent Blackhole mediante `tensix-runner` v0.2.0 o superior; paridad greedy 32/32 sobre 1 chip y con TP2 segun la card.

## Casos de uso

- Inferencia en hardware alternativo a GPU: ejecutar Qwen3-14B en Blackhole p300c con `tensix-runner run` para comparar throughput y consumo (47,47 tok/s y 90,9 W en un chip) frente a despliegues con GPU en entornos de investigacion de eficiencia energetica.
- Servicio de generacion de texto en servidores con aceleradores Tenstorrent: el checkpoint en teselas evita conversion en tiempo de carga y permite un despliegue con `bfp4-packed/` directamente sobre `ttnn 0.83.0`, con latencias de prefill de 2.595 tok/s (pp512, un chip).
- Experimentos de cuantizacion: usar la pareja (modelo base en `bf16` frente a este export en `bfloat4_b`) para medir degradacion de calidad con KL y top-1 sobre corpus propios en ingles y coreano.
- Evaluacion de tensor paralelo (TP2): servir el modelo repartido en dos chips Blackhole para maximizar la decodificacion (59,51 tok/s a d4096) en una TT-QuietBox 2 con 180 W TDP.
- Investigacion de formatos block floating point: reproducir la cadena `tensix-bfp-gptq` + `tensix-runner` y estudiar el efecto de `bfloat4_b` en atencion y MLP frente al resto en `bf16`.
- Prototipado de integraciones con Transformers: descomprimir con `python -m tensix_bfp.packed unpack` a `bf16` y conectar el modelo con herramientas de la libreria de Hugging Face para validar respuestas antes de pasar a la NPU.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros). Si publica una metrica de fidelidad de cuantizacion y decisiones de codificacion sobre hardware.

Fidelidad frente al modelo base:

| Carpeta | Precision | Tamano (GB) | KL media | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-packed/` | Atencion y MLP `bfloat4_b`; resto `bf16` | 10,556 | 0,0327 | 92,40 |

KL y top-1 sobre 16.240 posiciones en ingles y coreano (WikiText-2 y Wikipedia coreana).

Rendimiento en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion simple, `--kernels` trazados, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.595 | 47,47 | 42,83 | 90,9 | 1,874 |
| `bfp4-packed/` | 2 (TP2) | 2.189 | 58,86 | 59,51 | 149,6 | 2,059 |

No se proporcionan comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica (no es GPU). El checkpoint empaquetado ocupa 10,556 GB en disco, por lo que el requisito de memoria de la NPU es del orden de esa cifra mas buffers de activaciones; la model card no detalla el uso pico de memoria del dispositivo.
- GPU recomendadas: no disponibles; el modelo esta orientado a NPUs Tenstorrent Blackhole (p300c en las pruebas). No se documenta ejecucion en NVIDIA, AMD u otras GPU en formato nativo.
- Consumer GPU: no disponible; para ejecutar en GPU habria que descomprimir a `bf16` con `tensix_bfp.packed unpack` y disponer de memoria suficiente para un modelo de ~14B en 16 bits, dato que la card no cuantifica.
- Opciones de despliegue: `tensix-runner` v0.2.0 o superior (via `ttnn`/`tt-metal`) sobre Blackhole; descompresion a `bf16` para Transformers mediante `python -m tensix_bfp.packed unpack`, con herramientas del repositorio `tensix-bfp-gptq`.
- Latencia y throughput: 2.595 tok/s en pp512, 47,47 tok/s en tg128 con contexto 0 y 42,83 tok/s con contexto 4096 en un chip; 58,86 y 59,51 tok/s respectivamente con TP2 en dos chips. Consumo medido: 90,9 W (1 chip) y 149,6 W (2 chips); 1,874 y 2,059 J por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / tamano | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-14B-Tenstorrent-Tensix | ~14B | no disponible | `bfloat4_b` + `bf16`, 10,556 GB | KL 0,0327, top-1 92,40 %; 47,47 tok/s (1 chip) | Apache 2.0 | Hugging Face, runtime `tensix-runner` |
| Qwen/Qwen3-14B | ~14B | no disponible | `bf16` completo (tamano no disponible) | no disponible en esta ficha | Apache 2.0 | Hugging Face, Transformers/vLLM |
| Otros checkpoints cuantizados de Qwen3-14B (GGUF, AWQ, etc.) | ~14B | no disponible | 4-8 bits en formatos GPU | no disponible en esta ficha | Apache 2.0 (heredada) | Hugging Face y runtimes GPU |

La comparativa con alternativas de la misma categoria se limita a lo anterior: la informacion disponible no incluye cifras de los otros checkpoints, por lo que no se puede cuantificar la diferencia de rendimiento, solo la de precisión, tamano y hardware objetivo.

## Limitaciones y advertencias

- Perdida de fidelidad frente al modelo base: KL media 0,0327 y top-1 92,40 % sobre 16.240 posiciones; implica que aproximadamente un 7,6 % de las predicciones de token de mayor probabilidad cambian respecto a `bf16`. Apto para generacion, pero no garantiza paridad exacta en tareas sensibles.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; las limitaciones habituales de un modelo de 14B siguen presentes.
- Contexto e idiomas: la card no documenta la longitud de contexto soportada ni la lista completa de idiomas; la evaluacion de fidelidad solo cubre ingles y coreano.
- Dependencia fuerte de hardware y software: requiere Blackhole y `tensix-runner` v0.2.0 o superior, con `ttnn 0.83.0` en las pruebas; no es un checkpoint portable a GPU sin descomprimir a `bf16`.
- Licencia: Apache 2.0, igual que el modelo base; el repositorio incluye `NOTICE` con los cambios realizados y pide citar Qwen/Qwen3-14B.
- Marcas registradas: proyecto comunitario independiente, no afiliado a Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- En produccion, el formato de pesos empaquetado en teselas y la version concreta de `ttnn` pueden romper la compatibilidad entre versiones; conviene fijar versiones del runtime.
- No se ha validado el rendimiento con batch mayor que 1 ni con otros esquemas de decodificacion especulativa; las cifras publicadas corresponden a batch 1 y decodificacion simple.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-14B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-14b-tenstorrent-tensix/
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantizacion y descompresion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Resultados completos de fidelidad: https://huggingface.co/Xylolabs/Qwen3-14B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
