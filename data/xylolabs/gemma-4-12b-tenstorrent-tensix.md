# Xylolabs/gemma-4-12B-Tenstorrent-Tensix

## Resumen

`Xylolabs/gemma-4-12B-Tenstorrent-Tensix` es una recuantización empaquetada de `google/gemma-4-12B` orientada al hardware acelerador Tensix de Tenstorrent, concretamente a las placas Blackhole. El proyecto lo mantiene Xylolabs como iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc., y se distribuye bajo licencia Apache 2.0 heredada del modelo base. Su propósito es permitir ejecutar un modelo de 12.000 millones de parámetros en aceleradores Tensix mediante formatos de bloque de punto flotante (`bfloat4_b` y `bfloat8_b`) y kernels compilados con `tt-metal`/`ttnn`.

La relevancia del paquete es de infraestructura: no se trata de un modelo nuevo, sino de una adaptación de despliegue que reduce el peso empaquetado a 10,297 GB (BFP4) o 15,746 GB (BFP8) y lo acompaña de un runner (`tensix-runner`), kernels (`tensix-kernels`) y utilidades de desempaquetado (`tensix-bfp-gptq`). La ficha técnica del modelo base no está incluida en la información disponible, por lo que los datos propios de arquitectura, contexto o datos de entrenamiento figuran como no disponibles.

Según el autor, el pipeline declarado es `any-to-any` (texto e imagen) y la decodificación greedy coincide con Transformers 32 de 32 posiciones, con un PCC mínimo por capa de 0,999982. El repositorio ocupa 21,9 GB y, en el momento de la consulta, registra 14 descargas y 1 like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-12B`; empaquetado Tensix BFP/GPTQ) |
| Parametros totales | 12.000 millones (según nombre del modelo; confirmación detallada no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se reportan pruebas a 512 tokens de prompt y 4.096 de contexto en la tabla de decodificación) |
| Tipos de cuantizacion | `bfloat4_b` (BFP4, atención y MLP; resto en BF16) y `bfloat8_b` (BFP8, atención y MLP; resto en BF16), con GPTQ |
| Idiomas soportados | no disponible (las métricas KL se calcularon sobre inglés y coreano) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors empaquetados (`bfp4-packed/`, `bfp8-packed/`), unpack a BF16 con `tensix_bfp.packed unpack` |

Capas del paquete y tamaños declarados:

| Carpeta | Formatos | Tamaño empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Atención y MLP en `bfloat4_b`; resto en BF16 | 10,297 | 0,07334 |
| `bfp8-packed/` | Atención y MLP en `bfloat8_b`; resto en BF16 | 15,746 | 0,00201 |

La divergencia KL se calculó sobre 8.184 posiciones de texto plano en inglés y coreano.

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de `google/gemma-4-12B` (tipo de transformer, atención, número de capas, datos de entrenamiento o si hubo RLHF/DPO). Lo que sí documenta esta ficha es el proceso de adaptación: se parte de los pesos del modelo base, se aplica cuantización GPTQ hacia formatos de bloque de punto flotante del formato Tensix (`bfloat4_b` o `bfloat8_b`) en las capas de atención y MLP, y se dejan el resto de tensores en BF16. Los pesos resultantes se empaquetan para ser consumidos por `ttnn` y `tt-metal` en hardware Tensix.

El stack de ejecución incluye `tensix-runner` (v0.4.0 o superior), `tensix-kernels` (rama v0.4.0) y `tensix-bfp-gptq` para desempaquetar a BF16. La decodificación greedy reproduce la salida de Transformers en 32 de 32 posiciones en todas las filas de la tabla, con un PCC mínimo de capa de 0,999982, y el modo imagen más texto (`--image`) está soportado en Blackhole con `tensix-runner` v0.4.0 o superior. Existe además una integración con `oTensix` bajo el nombre corto `gemma4:12b`.

## Capacidades

- Generación de texto autoregresiva con decodificación especulativa MTP desactivada en las mediciones publicadas.
- Entrada multimodal imagen más texto mediante la opción `--image`, en hardware Blackhole con `tensix-runner` v0.4.0 o superior.
- Emparejamiento numérico con la implementación de referencia: decodificación greedy coincidente con Transformers (32/32) y PCC mínimo por capa >= 0,999982.
- Desempaquetado a BF16 para inspección o verificación con `tensix_bfp.packed unpack`.
- Ejecución trazada (`--trace`) con kernels compilados, con soporte multichip en configuraciones de 2 y 4 chips (`FABRIC_1D_RING`).
- Soporte de agentes de código mediante un prompt de inicio rápido pensado para que un agente de programación ejecute el flujo en `tensix-runner`.
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso, modo thinking ni audio.

## Casos de uso

- Despliegue en Blackhole TT-QuietBox 2: uso principal del paquete, que permite ejecutar el modelo de 12B en una, dos o cuatro tarjetas Blackhole `p300c` con un throughput traducido de 46,3 a 72,0 tokens/s en decodificación según la configuración y el formato.
- Evaluación de cuantización BFP en silicio real: comparar la calidad medida (KL media de 0,07334 en BFP4 y 0,00201 en BFP8) frente a la referencia BF16 para decidir el compromiso memoria/precisión en producción.
- Prototipado de aplicaciones de texto con latencia controlada: con 1 chip BFP4 se obtienen 2.475,90 tokens/s en prefill de 512 tokens y 42,04 tokens/s con contexto de 4.096, suficiente para asistentes interactivos de una sola consulta.
- Procesamiento de descripciones de imágenes y prompts mixtos: el soporte `--image` en Blackhole permite construir pipelines de descripción y etiquetado de imágenes sin salir del entorno Tensix.
- Integración en `oTensix`: el identificador `gemma4:12b` permite lanzar el modelo con el mismo flujo que otros modelos del catálogo, útil para pruebas comparativas entre modelos.
- Validación de kernels y grafos de compilación: `tensix-runner` con `--trace` y kernels compilados permite medir tiempos de compilación, picos de potencia (81,9 W en BFP4 a 1 chip, hasta 251,9 W en BFP8 a 4 chips) y coste energético por token (de 1,687 a 3,569 J/tok).
- Benchmarks internos multichip: el escalado de 1 a 2 y 4 chips está documentado, lo que facilita dimensionar instalaciones para tareas de mayor carga como generación por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible. Las únicas métricas cuantitativas publicadas son de ejecución en hardware Tenstorrent Blackhole `p300c` (TT-QuietBox 2), a 180 W TDP, reloj de stock, batch 1, decodificación trazada, MTP desactivado y `ttnn` 0.83.0:

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.475,90 | 46,30 | 42,04 | 48,56 | 81,9 | 1,687 |
| `bfp4-packed/` | 2 | 3.402,06 | 69,77 | 65,35 | 75,61 | 145,0 | 1,917 |
| `bfp4-packed/` | 4 | 4.836,00 | 72,02 | 58,81 | 79,56 | 235,2 | 2,957 |
| `bfp8-packed/` | 1 | 1.764,55 | 31,26 | 30,39 | 32,80 | 82,1 | 2,504 |
| `bfp8-packed/` | 2 | 3.258,12 | 52,48 | 50,02 | 55,52 | 148,1 | 2,667 |
| `bfp8-packed/` | 4 | 3.748,29 | 62,18 | 60,67 | 70,58 | 251,9 | 3,569 |

La decodificación greedy coincide con Transformers 32/32 en todas las filas, con PCC mínimo por capa >= 0,999982. El detalle metodológico completo está en el archivo `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- VRAM/HBM: el paquete BFP4 ocupa 10,297 GB empaquetados y el BFP8 15,746 GB; el repositorio completo son 21,9 GB. No cabe en una GPU de consumo reservando su memoria de forma transparente, porque los pesos están en formato Tensix (`bfloat4_b`/`bfloat8_b`) y requieren `tensix-runner` o desempaquetado a BF16 con `tensix-bfp-gptq`.
- Aceleradores objetivo: Tenstorrent Blackhole `p300c` (TT-QuietBox 2) en configuraciones de 1, 2 y 4 chips; el hardware Wormhole se menciona en las marcas registradas del autor, pero no hay datos de ejecución publicados para él.
- Consumo: entre 81,9 W (BFP4, 1 chip) y 251,9 W (BFP8, 4 chips) en las mediciones de la tabla.
- Opciones de despliegue: `tensix-runner` (>= v0.4.0) con `tensix-kernels` (v0.4.0), `tensix-bfp-gptq` para desempaquetar, y `oTensix` con el alias `gemma4:12b`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: pp512 de 1.764,55 a 4.836,00 tokens/s, tg128 d0 de 31,26 a 72,02 tokens/s y d4096 de 30,39 a 65,35 tokens/s, según formato y número de chips. La primera ejecución compila los kernels y tarda más.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| `Xylolabs/gemma-4-12B-Tenstorrent-Tensix` | 12.000 M (según nombre) | no disponible | pp512 2.475,90; tg128 46,30 en 1 chip BFP4 | Apache 2.0 | Hugging Face, 14 descargas |
| `google/gemma-4-12B` (base) | no disponible en la información | no disponible | no disponible | Apache 2.0, según esta ficha | Hugging Face |
| Otro paquete cuantizado para Tensix | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Portabilidad restringida: los pesos están empaquetados en formatos `bfloat4_b`/`bfloat8_b` consumibles por `ttnn`/`tt-metal`; para otros entornos es necesario desempaquetar a BF16, lo que multiplica el tamaño en disco y memoria.
- Precisión: la variante BFP4 acumula una KL media de 0,07334 frente a 0,00201 de BFP8, por lo que puede degradar tareas sensibles a la fidelidad numérica.
- El hardware Wormhole no cuenta con mediciones publicadas en la información disponible.
- No hay validación publicada de capacidades de agentes, tool calling, razonamiento largo ni multilingüismo más allá de las métricas KL en inglés y coreano; el campo de idiomas del repositorio figura como no disponible.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0 declarada por el modelo base, con cambios recogidos en `NOTICE`; no se detallan en la información disponible restricciones adicionales.
- Adopción muy baja en el momento de la consulta (14 descargas, 1 like) y actualización reciente, lo que reduce la base de usuarios que hayan reportado incidencias.
- No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K), por lo que no hay evidencia pública de rendimiento en tareas de razonamiento o código para esta versión cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-12b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Utilidades BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Métricas detalladas: `BENCHMARKS.md` en el repositorio del modelo
- Licencia y cambios: `LICENSE` y `NOTICE` en el repositorio del modelo
