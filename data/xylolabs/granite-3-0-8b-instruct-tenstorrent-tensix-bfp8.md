# Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix-BFP8

## Resumen

`Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix-BFP8` es una cuantización de los pesos de `ibm-granite/granite-3.0-8b-instruct` realizada por Xylolabs para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No se trata de un modelo nuevo: es una redistribución empaquetada en formatos de bloque de coma flotante (`bfloat8_b` y `bfloat4_b`) pensada para ejecutarse con el runtime `tensix-runner` sobre la pila `tt-metal`/`ttnn`.

El interés de esta ficha radica en que documenta una cuantización orientada a hardware específico, con dos carpetas empaquetadas (`bfp8-packed/` de 9,277 GB y `bfp4-packed/` de 5,292 GB) y métricas explícitas de degradación (KL medio de 0,00120 y 0,06716 respectivamente sobre 16.248 posiciones de inglés y coreano). El modelo base es un transformer denso de 8.000 millones de parámetros con instrucciones, licencia Apache 2.0 y ventana de contexto de 128.000 tokens según la documentación de IBM.

Es relevante ahora porque muestra una vía de despliegue de LLM en NPUs no-GPU con cifras medidas de throughput y consumo energético: 33,51 tok/s en decodificación con 4 chips Blackhole `p300c` a 182,5 W, y 2,372 J/token con un solo chip. Para desarrolladores que evalúan alternativas a CUDA, estas cifras permiten comparar coste energético por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `ibm-granite/granite-3.0-8b-instruct`); cuantización en bloque de coma flotante para Tensix |
| Parametros totales | 8.000 millones (según el modelo base; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (modelo base); no se indica en la model card de esta cuantización |
| Tipos de cuantizacion | `bfloat8_b` (atención y MLP) con resto en BF16; `bfloat4_b` (atención y MLP) con resto en BF16 |
| Idiomas soportados | No disponible en la model card (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados (carpetas `bfp8-packed/` y `bfp4-packed/`); desempaquetables a BF16 |

## Arquitectura y entrenamiento

La cuantización parte de `ibm-granite/granite-3.0-8b-instruct`, un transformer denso de 8.000 millones de parámetros ajustado con instrucciones. Xylolabs no reentrena el modelo: aplica una cuantización de bloque de coma flotante (block floating point, BFP) sobre las capas de atención y MLP, manteniendo el resto de los tensores en BF16. El formato `bfloat8_b` emplea bloques de 8 bits y `bfloat4_b` bloques de 4 bits, ambos nativos de la arquitectura Tensix de Tenstorrent.

No se detalla en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO. Tampoco se documenta el proceso de calibración de la cuantización (por ejemplo, si se usó GPTQ, calibración por mínimos cuadrados o cuantización post-entrenamiento directa), más allá de que el repositorio de herramientas se denomina `tensix-bfp-gptq`. La innovación técnica destacable es la propia cuantización en bloque para NPU Tensix y el soporte de tensor paralelismo en anillo (`FABRIC_1D_RING`) para TP4, con coincidencia de 32/32 pasos greedy frente a FP32 y PCC mínimo por capa de 0,999976.

## Capacidades

- Generación de texto e instrucciones en inglés (capacidad heredada del modelo base Granite 3.0 8B Instruct).
- Razonamiento y respuesta a preguntas de dominio general.
- Generación de código y matemáticas (capacidades del modelo base; no se aportan benchmarks específicos en esta ficha).
- Soporte de plantilla de chat (la evaluación KL incluye texto plano y con plantilla de chat).
- Capacidades multilingües: no documentadas en esta model card; la evaluación KL cubre inglés y coreano.
- Ejecución en NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner` y `ttnn`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en esta cuantización.

## Casos de uso

- Despliegue en infraestructura Tenstorrent Blackhole: el modelo está empaquetado para ejecutarse en chips `p300c` con `tensix-runner`, lo que permite servir un LLM de 8B sin GPU NVIDIA y con consumo medido de 68 W por chip en decodificación.
- Evaluación de eficiencia energética por token: las métricas de 2,372 J/token (1 chip) a 5,492 J/token (4 chips) permiten comparar el coste energético frente a alternativas en GPU para cargas de inferencia sostenidas.
- Servicio de chat de baja concurrencia: con 28,62 tok/s en un chip y 33,51 tok/s en cuatro chips (batch 1), es adecuado para asistentes internos o demos con pocos usuarios simultáneos.
- Investigación en cuantización de bloque: las dos carpetas (`bfp8-packed/` y `bfp4-packed/`) con KL medio documentado permiten estudiar el compromiso entre tamaño (9,277 GB frente a 5,292 GB) y fidelidad de salida.
- Prellenado de prompts largos: el throughput de prefill de 4.314 a 5.310 tok/s en `pp512` facilita el procesamiento de contextos extensos antes de la generación.
- Prototipado de pipelines de inferencia en entornos sin CUDA: útil para equipos que validan aplicaciones de generación de texto sobre la pila `tt-metal`/`ttnn` antes de migrar a producción.
- Benchmarking de tensor paralelismo: la configuración TP4 con `FABRIC_1D_RING` sirve como referencia para medir escalado de decodificación en clústeres Tensix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos cuantitativos son de fidelidad de cuantización y de rendimiento en hardware Tenstorrent Blackhole.

Fidelidad de la cuantización (KL medio sobre 16.248 posiciones de inglés y coreano):

| Carpeta | Formato | Tamano empaquetado (GB) | KL medio |
|---|---|---:|---:|
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto BF16 | 9,277 | 0,00120 |
| `bfp4-packed/` | Atención y MLP `bfloat4_b`; resto BF16 | 5,292 | 0,06716 |

Rendimiento en Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 1 | 4.314,45 | 28,62 | 26,77 | 28,65 | 68,0 | 2,372 |
| `bfp8-packed/` | 2 | 5.310,00 | 30,80 | 28,70 | 30,53 | 100,6 | 3,296 |
| `bfp8-packed/` | 4 | 5.206,97 | 33,51 | 31,05 | 33,23 | 182,5 | 5,492 |

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole (probado en Blackhole `p300c`).
- No está diseñado para GPU NVIDIA, AMD ni Apple Silicon; el formato empaquetado requiere `tensix-runner` y la pila `ttnn`.
- Tamaño en disco: 9,277 GB (`bfp8-packed/`) o 5,292 GB (`bfp4-packed/`), más el espacio temporal al desempaquetar a BF16.
- Configuraciones validadas: 1, 2 y 4 chips Blackhole; TP4 usa `FABRIC_1D_RING`.
- Consumo medido: 68,0 W (1 chip), 100,6 W (2 chips) y 182,5 W (4 chips) durante decodificación.
- Throughput de decodificación: 28,62 a 33,51 tok/s según número de chips; prefill de 4.314 a 5.310 tok/s en `pp512`.
- No cabe en GPU de consumo: el formato no es compatible con `llama.cpp`, Ollama, vLLM ni TGI en su estado empaquetado. La única vía documentada es desempaquetar a BF16 con `python -m tensix_bfp.packed unpack` y ejecutar con `tensix-runner`.
- Latencia: no se publican cifras de latencia por token individual, solo throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| `Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix-BFP8` | 8B | 128.000 (base) | BFP8/BFP4 empaquetado; NPU Tensix | Apache 2.0 | Hugging Face, 57 descargas |
| `ibm-granite/granite-3.0-8b-instruct` | 8B | 128.000 | Safetensors BF16; GPU/CPU | Apache 2.0 | Hugging Face (modelo base) |
| Cuantizaciones GGUF de Granite 3.0 8B (comunidad) | 8B | 128.000 | GGUF Q4/Q8; CPU/GPU | Apache 2.0 | Hugging Face |
| Llama 3.1 8B Instruct | 8B | 128.000 | Safetensors BF16; GPU/CPU | Llama 3.1 Community License | Hugging Face |

La diferencia clave frente al resto es el backend: esta cuantización solo es ejecutable en NPUs Tenstorrent, mientras que el modelo base y las cuantizaciones GGUF funcionan en GPU y CPU convencionales. En fidelidad, el `bfp8-packed/` presenta un KL medio de 0,00120, muy bajo, pero no se dispone de comparación directa con cuantizaciones GGUF del mismo modelo base en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total del hardware Tenstorrent: no se puede ejecutar en GPU NVIDIA, AMD ni CPU sin desempaquetar a BF16 y perder la ventaja de la cuantización.
- Requiere `tensix-runner` versión `2b70968` o posterior y `ttnn 0.83.0`; versiones anteriores no están garantizadas.
- La carpeta `bfp4-packed/` reduce el tamaño a 5,292 GB pero eleva el KL medio a 0,06716, aproximadamente 56 veces el de `bfp8-packed/`; puede degradar la calidad en tareas sensibles.
- El modelo base es de 8B parámetros: no compite en capacidad de razonamiento con modelos de mayor tamaño, y no se aportan benchmarks de tareas que permitan verificarlo.
- Idiomas soportados no documentados en esta model card; la evaluación KL solo cubre inglés y coreano, por lo que el rendimiento en castellano no está verificado.
- Riesgo de alucinación inherente al modelo base; no se documentan mecanismos de mitigación específicos en esta cuantización.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente y no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- Advertencia de producción: el modelo se distribuye en formato empaquetado que requiere desempaquetado previo; no hay integración documentada con servidores de inferencia estándar (vLLM, TGI, Ollama).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/granite-3.0-8b-instruct-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio del modelo en Hugging Face
