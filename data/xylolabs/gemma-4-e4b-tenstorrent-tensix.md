# Xylolabs/gemma-4-E4B-Tenstorrent-Tensix

## Resumen

`Xylolabs/gemma-4-E4B-Tenstorrent-Tensix` es una exportación cuantizada del modelo base `google/gemma-4-E4B` de Google, empaquetada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Blackhole y Wormhole). El autor, Xylolabs, publica dos variantes en formato de bloques de coma flotante (`block-floating-point`): `bfp4-packed` y `bfp8-packed`, donde las capas de atención y MLP usan `bfloat4_b` o `bfloat8_b` respectivamente y el resto de pesos permanece en `bf16`.

El interés de esta ficha radica en que demuestra una ruta de despliegue de un modelo multimodal Gemma 4 sobre hardware acelerador no convencional (NPUs Tensix en lugar de GPU), con empaquetado en tiles propietario y un runner propio (`tensix-runner`). El repositorio ocupa 16,0 GB y se distribuye bajo licencia Apache 2.0. La información disponible no detalla el número de parámetros, la longitud de contexto ni los idiomas soportados del modelo base, por lo que esos campos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (any-to-any) del modelo base `google/gemma-4-E4B`; detalles internos no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `bfloat4_b` y `bfloat8_b` (block-floating-point) en atención y MLP; resto en `bf16` |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

Detalles de los dos directorios publicados:

| Directorio | Formatos | Tamaño (GB) | KL medio frente a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atención y MLP `bfloat4_b`; resto `bf16` | 11,775 | 0,05101 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto `bf16` | 13,720 | 0,00186 |

La divergencia KL se midió sobre 8.176 posiciones de texto plano en inglés y coreano (WikiText-2 test y Wikipedia en coreano).

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-E4B`, un modelo multimodal de tipo any-to-any de Google. Esta publicación no entrena un modelo nuevo: es una cuantización post-entrenamiento (GPTQ sobre bloques de coma flotante, según el repositorio `tensix-bfp-gptq`) y un reempaquetado en tiles Tensix para su ejecución en NPUs de Tenstorrent mediante `tt-metal`, `ttnn` y `tt-forge`.

La innovación técnica principal es el uso de formatos de bloque `bfloat4_b` y `bfloat8_b` aplicados selectivamente a las capas de atención y MLP, manteniendo el resto en `bf16`. Esto permite reducir el peso del repositorio de 13,720 GB (`bfp8`) a 11,775 GB (`bfp4`) con un incremento de divergencia KL de 0,00186 a 0,05101 respecto a BF16. El empaquetado se puede deshacer con `python -m tensix_bfp.packed unpack` para recuperar `bf16`. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO, ya que corresponden al modelo base y no se detallan aquí.

## Capacidades

- Generación de texto y decodificación autoregresiva (verificado con coincidencia de 32/32 tokens greedy frente a `transformers`).
- Capacidad multimodal any-to-any declarada por el pipeline tag, con soporte de entrada de imagen y audio mediante las opciones `--image` y `--audio` de `tensix-runner` (requiere versión `75a66da`+ en Blackhole).
- Ejecución en NPUs Tensix de Tenstorrent con trazado (`traced`) y kernels optimizados (`--kernels`).
- Soporte de paralelismo tensorial (TP2 y TP4) sobre múltiples chips Blackhole p300c.
- Capacidades de razonamiento, código, matemáticas y tool calling: no disponibles en la información proporcionada (dependen del modelo base `google/gemma-4-E4B`).

## Casos de uso

- Inferencia multimodal en edge con NPU Tenstorrent: desplegar el modelo en un TT-QuietBox 2 (Blackhole p300c) para consultas de texto, imagen y audio sin GPU, aprovechando el consumo de 55-67 W en modo 1 chip.
- Evaluación de cuantización en hardware alternativo: comparar `bfp4-packed` y `bfp8-packed` en términos de KL, throughput y energía por token para decidir el compromiso precisión/eficiencia en producción.
- Servicio de decodificación de baja latencia en un solo chip: con `bfp4-packed` en 1 chip trazado se obtienen 58,83 tok/s en `tg128 d0` y 63,24 tok/s en `tg128 d4096`, adecuado para asistentes interactivos con contexto moderado.
- Procesamiento por lotes de prompts largos: el modo `pp512` alcanza 3.812 tok/s con TP4 en `bfp4-packed`, útil para prefill de documentos extensos en pipelines de resumen.
- Investigación en formatos de bloque de coma flotante: usar los directorios publicados como referencia reproducible para estudiar el impacto de `bfloat4_b`/`bfloat8_b` en la calidad del modelo.
- Integración en pipelines de CI con `tensix-runner`: automatizar pruebas de regresión de tokens greedy frente a `transformers` para validar exportaciones cuantizadas antes de desplegarlas.
- Prototipado de agentes multimodales en entornos con restricciones energéticas: el consumo de 0,870 J/token en `bfp4-packed` 1 chip lo hace apto para despliegues con presupuesto térmico ajustado.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, batch 1, decodificación simple, trazado, `ttnn 0.83.0`):

| Directorio | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1c trazado (`--kernels`, `fc5416c`) | 2.028 | 58,83 | 63,24 | 67,0 | 0,870 |
| `bfp4-packed/` | 2c TP2 (`--kernels`, `f80b900`) | 3.449 | 74,98 | 71,49 | 106,6 | 1,212 |
| `bfp4-packed/` | 4c TP4 (`--kernels`, `f80b900`) | 3.812 | 76,81 | 66,96 | 193,8 | 2,173 |
| `bfp8-packed/` | 1c trazado (`--kernels`, `fc5416c`) | 3.174 | 54,84 | 54,40 | 64,4 | 1,091 |
| `bfp8-packed/` | 2c TP2 (`--kernels`, `61c7a31`) | 2.833 | 62,05 | 64,45 | 116,2 | 1,506 |
| `bfp8-packed/` | 4c TP4 (`--kernels`, `61c7a31`) | 3.961 | 72,93 | 71,22 | 202,8 | 2,439 |
| `bfp4-packed/` | 1c trazado (stock, `5fd3503`) | 4.776 | 26,8 | 26,4 | 55,4 | 2,09 |
| `bfp8-packed/` | 1c trazado (stock, `5fd3503`) | 4.865 | 26,0 | 25,4 | 54,5 | 2,13 |

Calidad de cuantización (KL medio frente a BF16 sobre 8.176 posiciones): 0,05101 para `bfp4-packed` y 0,00186 para `bfp8-packed`. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c; Wormhole mencionado en marcas registradas, sin datos de rendimiento).
- Memoria necesaria: aproximadamente 11,775 GB para `bfp4-packed` y 13,720 GB para `bfp8-packed` en disco; la memoria de dispositivo dependerá de la configuración de tiles y no está detallada.
- Configuraciones validadas: 1 chip (1c), 2 chips con TP2 y 4 chips con TP4 sobre TT-QuietBox 2.
- No está pensado para GPU consumer (RTX 4090, etc.); los pesos están empaquetados en tiles Tensix y requieren `tensix-runner` `e4361257`+.
- Despliegue: `tensix-runner` (repositorio `XylolabsInc/tensix-runner`); soporte de imagen y audio en Blackhole con `tensix-runner` `75a66da`+.
- Throughput: hasta 3.961 tok/s en prefill (`pp512`, `bfp8`, TP4) y 76,81 tok/s en generación (`tg128 d0`, `bfp4`, TP4). Energía por token entre 0,870 y 2,439 J/tok según configuración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-E4B-Tenstorrent-Tensix` | no disponible | no disponible | Apache 2.0 | Hugging Face (66 descargas, 1 like) | Cuantizado `bfloat4_b`/`bfloat8_b`, solo NPU Tensix |
| `google/gemma-4-E4B` | no disponible | no disponible | no disponible en esta ficha | Hugging Face | Modelo base en BF16, ejecutable en GPU con `transformers` |
| Otras exportaciones tensix de Gemma 4 | no disponible | no disponible | no disponible | no disponible | No se han encontrado en la información proporcionada |

La comparativa con alternativas de la misma categoría (otros modelos any-to-any de tamaño similar como Gemma 3n o Qwen-VL) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de hardware Tenstorrent Tensix y de `tensix-runner` `e4361257`+; no es ejecutable directamente con `transformers`, vLLM, llama.cpp ni Ollama.
- La cuantización `bfp4-packed` introduce una divergencia KL de 0,05101 frente a BF16, unas 27 veces mayor que `bfp8-packed` (0,00186); evaluar el impacto en tareas sensibles antes de producción.
- El soporte de imagen y audio requiere versiones concretas de `tensix-runner` (`75a66da`+) y está validado en Blackhole; el comportamiento en Wormhole no se detalla.
- No se han publicado datos sobre sesgos, riesgo de alucinación, idiomas soportados ni límites de contexto en esta ficha; deben consultarse en la model card de `google/gemma-4-E4B`.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Los cambios respecto al modelo base se documentan en `NOTICE`; revisarlo antes de redistribuir.
- El repositorio tiene 16,0 GB y solo 66 descargas, lo que indica una validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-e4b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización/empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: `BENCHMARKS.md` en el repositorio del modelo
