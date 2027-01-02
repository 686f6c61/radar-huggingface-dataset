# Waitwhatdonttellme/Gemma4-31b-uncensored-heretic-q8-df-radiance

## Resumen

Gemma 4 31B Uncensored Heretic (Q8 + DFlash) en formato Radiance es una conversión preempaquetada en contenedor RAD2 (`.rad`) del modelo `llmfan46/gemma-4-31B-it-uncensored-heretic-v1`, derivado a su vez del `google/gemma-4-31B-it` original al que se ha aplicado una ablación ARA (Heretic v1.2.0) para eliminar los mecanismos de rechazo. El autor, `Waitwhatdonttellme`, lo distribuye cuantizado a 8 bits (`w8a8` / rejilla Q8) e incorpora el drafter `z-lab/gemma-4-31B-it-DFlash` para decodificación especulativa con `max_spec 15`.

El modelo está pensado específicamente para el ecosistema de inferencia Radiance (Linux) y Brilliance (Windows) sobre GPU AMD RDNA 4 (`gfx1200` / `gfx1201`, por ejemplo Radeon AI PRO R9700), una combinación poco habitual en el ecosistema open source, dominado por CUDA. Con 262.144 tokens de vocabulario y hasta 262.144 tokens de contexto nativo, el paquete ocupa 35,53 GiB y está orientado a casos de uso de roleplay, generación de código y razonamiento sin las restricciones de contenido del modelo base.

Su relevancia actual es doble: por un lado, ofrece una vía práctica de ejecutar un modelo de 31.000 millones de parámetros en hardware AMD profesional de gama RDNA 4; por otro, documenta métricas de rendimiento reales (hasta 187,1 tok/s en JSON en un solo stream con especulación) que sirven de referencia para dimensionar despliegues multi-GPU en esa plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Gemma 4 31B; sin detalles adicionales en la información disponible) |
| Parametros totales | 31B (según el nombre del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 262.144 tokens nativos; 65.536 configurados en la receta de referencia |
| Tipos de cuantizacion | Q8 (`w8a8` / rejilla Q8, `quant_method=compressed-tensors`); drafter DFlash también en 8 bits |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | RAD2 (`.rad`, ABI 54 de Radiance / Brilliance); 35,53 GiB (`38.151.700.480` bytes) |

## Arquitectura y entrenamiento

El modelo es una variante densa de 31.000 millones de parámetros derivada de `google/gemma-4-31B-it` en tres pasos encadenados: primero, ablación de rechazo mediante Heretic v1.2.0 (ARA, *abliterated*) ejecutada por `llmfan46`; segundo, cuantización a 8 bits por el autor de esta ficha con `compressed-tensors`; tercero, empaquetado en un contenedor RAD2 junto con el drafter `z-lab/gemma-4-31B-it-DFlash` para decodificación especulativa.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La innovación técnica destacable de este paquete es la integración de decodificación especulativa con un drafter de 8 bits y `max_spec 15`, que en las mediciones del autor multiplica la velocidad de decodificación en tareas estructuradas (hasta 4,94 tokens por paso en JSON y 5,29 en matemáticas). El modelo base hereda de Gemma 4 un vocabulario de 262.144 tokens y ventana de contexto nativa del mismo orden.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento desactivable mediante `enable_thinking: false`.
- Generación de código, edición de ficheros y salida estructurada en JSON, categorías en las que el drafter DFlash muestra la mayor tasa de aceptación (2,7 a 5,3 tokens por paso).
- Matemáticas y problemas cuantitativos (154,2 tok/s medianos en la categoría Math del benchmark del autor).
- Escritura creativa y roleplay (54,1 tok/s en Prose / RP), con integración documentada para SillyTavern vía API compatible con OpenAI.
- Conversación multi-turno y resumen sobre contextos largos (hasta 65.536 tokens en la configuración de referencia, 262.144 nativos).
- Sin censura de contenido: la ablación Heretic elimina los mecanismos de rechazo del modelo base.
- No se documentan en la información disponible capacidades de visión, audio ni soporte explícito de tool calling o function calling.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo está específicamente orientado a este escenario, con instrucciones de conexión a SillyTavern (`Chat Completion` → API compatible con OpenAI en `http://127.0.0.1:8080/v1`), plantilla de prompt semi-estricta con roles alternos y una ventana de hasta 65.536 tokens que permite mantener personajes y contexto extensos entre turnos.
- Generación de código y edición de ficheros en pipelines locales: las categorías Code (152,2 tok/s) y File Edit (126,3 tok/s) son de las más rápidas del perfil gracias a la especulación con DFlash, lo que lo hace adecuado para bucles de edición asistida donde importa el tiempo por token.
- Producción de JSON estructurado: con 187,1 tok/s y 4,94 tokens por paso especulativo, es la categoría más rápida medida; encaja en tareas de extracción de datos o generación de configuración donde la salida debe ser JSON válido.
- Asistencia matemática y tutoría técnica: el rendimiento en Math (154,2 tok/s) y la ventana larga permiten resolver problemas paso a paso con contexto de enunciados extensos.
- Despliegue en infraestructura AMD RDNA 4: con 25,64 GiB por tarjeta en una configuración TP2 sobre dos Radeon AI PRO R9700 y 0 bytes de offload a host, es una opción realista para equipos con hardware AMD profesional que no quieran depender de CUDA.
- Servicio multiusuario de baja concurrencia: el escalado medido llega a 158,0 tok/s agregados con 8 peticiones concurrentes y 48/48 peticiones correctas, suficiente para un pequeño equipo interno o un servicio personal.
- Resumen de documentos largos: con 48.032 tokens de prompt procesados a 1.644 tok/s y 12,57 s de TTFT a 32K, es viable para resumir documentos extensos aunque con latencias de decenas de segundos en los casos de mayor profundidad.

## Benchmarks y rendimiento

Mediciones del autor con BetterBench 26.12.2.2 en Windows 11, 2× AMD Radeon AI PRO R9700, TP2, `max-model-len: 65536`, `max-num-seqs: 2`, KV cache en bf16, `weight-prefetch: off`.

**Resumen global:** 119,6 tok/s combinados; TTFT p50 de 77,8 ms; carga en 13,3 s; 25,64 GiB / 31,72 GiB de VRAM por tarjeta; 131.088 tokens de KV cache en BF16.

| Categoría | Mediana decodificación (tok/s) | Tokens / paso | TTFT p50 (ms) |
|---|---:|---:|---:|
| JSON | 187,1 | 4,94 | 72,5 |
| Math | 154,2 | 5,29 | 70,1 |
| Code | 152,2 | 4,35 | 85,2 |
| File Edit | 126,3 | 4,27 | 84,4 |
| Reasoning | 93,7 | 2,96 | 77,2 |
| Chat | 89,9 | 2,73 | 73,6 |
| Summarization | 63,7 | 2,56 | 87,8 |
| Prose / RP | 54,1 | 1,97 | 58,2 |

**Prefill (procesado de prompt):**

| Profundidad de contexto | Prompt mediano (tok) | PP mediano (tok/s) | TTFT p50 (s) |
|---|---:|---:|---:|
| 2K | 1.558 | 2.339 | 0,67 |
| 8K | 6.050 | 2.207 | 2,73 |
| 16K | 12.070 | 2.098 | 5,75 |
| 32K | 24.126 | 1.922 | 12,57 |
| 64K | 48.032 | 1.644 | 29,19 |

**Escalado de concurrencia:**

| Concurrencia | OK / Total | Agregado (tok/s) | Mediana decodificación (tok/s) |
|---|---:|---:|---:|
| 1 | 48 / 48 | 93,4 | 122,6 |
| 2 | 48 / 48 | 147,6 | 103,1 |
| 4 | 48 / 48 | 150,9 | 99,4 |
| 8 | 48 / 48 | 158,0 | 103,7 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM medida en la configuración de referencia Q8 con TP2: 25,64 GiB por tarjeta sobre GPU de al menos 31,72 GiB disponibles (Radeon AI PRO R9700), sin offload a host.
- El paquete pesa 35,53 GiB, por lo que no cabe en una GPU de consumo de 24 GiB en Q8 sin cuantización adicional o sharding parcial.
- GPU objetivo: AMD RDNA 4 (`gfx1200` / `gfx1201`), como Radeon AI PRO R9700. No se documenta compatibilidad con CUDA ni con GPUs NVIDIA.
- Software de despliegue: Radiance (Linux) y Brilliance (Windows), con perfil de ejemplo `gemma4-31b-uncensored-q8-df-2card.yaml` y servidor compatible con OpenAI en el puerto 8080. No se documenta vLLM, llama.cpp, Ollama ni TGI para este formato `.rad`.
- Configuración recomendada por el autor: `tp: 2`, `max-num-seqs: 2`, `max-model-len: 65536`, `num-speculative-tokens: auto`, `weight-prefetch: off` y selección de las dos tarjetas conectadas a la CPU vía PCIe (`-Bus`), evitando slots x4 del chipset.
- Rendimiento: 119,6 tok/s combinados con TP2, entre 54,1 y 187,1 tok/s en decodificación de un solo stream según categoría, y 1.644–2.339 tok/s de prefill según profundidad.
- Tiempo de carga: 13,3 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Renderizado medido |
|---|---|---|---|---|---|
| Gemma 4 31B Uncensored Heretic Q8 DFlash (este) | 31B | 262.144 (65.536 configurado) | `.rad` RAD2, Q8 + drafter 8 bits | Apache 2.0 | 187,1 tok/s máx. en JSON, TP2 RDNA 4 |
| `llmfan46/gemma-4-31B-it-uncensored-heretic-v1` | 31B | No disponible en la información | Base del presente modelo | Apache 2.0 | No disponible |
| `google/gemma-4-31B-it` | 31B | 262.144 (según vocabulario/contexto del paquete) | Pesos del modelo base | Apache 2.0 | No disponible |
| `z-lab/gemma-4-31B-it-DFlash` | Drafter (tamaño no disponible) | No disponible | 8 bits en el paquete | Apache 2.0 | Empleado como drafter, `max_spec 15` |

No se dispone en la información proporcionada de resultados comparativos frente a otros modelos de 31.000 millones de parámetros (calidad MMLU, HumanEval o GSM8K ni rendimiento de terceros), por lo que la comparativa se limita a las relaciones de derivación y al rendimiento propio medido por el autor.

## Limitaciones y advertencias

- La ablación Heretic elimina los mecanismos de rechazo del modelo base: previsiblemente reduce las barreras para generar contenido dañino o inapropiado, lo que exige filtrado y moderación en cualquier despliegue orientado al público.
- La cuantización a 8 bits y el propio proceso de ablación pueden degradar la precisión respecto al Gemma 4 31B original; no hay evaluación de calidad publicada en la información disponible.
- El drafter DFlash reduce la velocidad en Prose/RP (1,97 tokens por paso) frente a JSON (4,94), por lo que la ganancia de la decodificación especulativa no es uniforme entre tareas.
- La degradación de la decodificación en Prose/RP y Summarization (54,1 y 63,7 tok/s) sugiere que estos casos de uso son los peores encajados en esta configuración; con contextos cercanos a 64K, el TTFT alcanza los 29,19 s.
- Compatibilidad de hardware muy restringida: solo se documenta AMD RDNA 4 (`gfx1200` / `gfx1201`) con los motores Radiance y Brilliance en formato `.rad`; no hay constancia de soporte en CUDA, vLLM, llama.cpp ni Ollama.
- No se documentan con claridad los idiomas soportados ni si el vocabulario de 262.144 tokens mantiene calidad equivalente en castellano.
- La licencia declarada es Apache 2.0 en los tres modelos de origen; conviene verificar las condiciones de los componentes de tercera parte (Heretic, DFlash) antes de uso comercial.
- El paquete tiene 0 descargas y 0 likes con fecha de creación y actualización del mismo día: no existe validación comunitaria del SHA-256 ni de los resultados publicados.
- Las métricas de rendimiento proceden únicamente del autor y de un único entorno (Windows 11, 2× R9700, TP2); no se han reproducido de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Waitwhatdonttellme/Gemma4-31b-uncensored-heretic-q8-df-radiance
- Modelo base (Heretic abliterado): https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v1
- Modelo base original: https://huggingface.co/google/gemma-4-31B-it
- Drafter DFlash: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Motor Radiance: https://github.com/StillDeadcode/radiance
- Motor Brilliance: https://github.com/adamczhang/Brilliance
