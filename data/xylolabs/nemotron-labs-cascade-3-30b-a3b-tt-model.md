# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-tt-model

## Resumen

El paquete `Nemotron-Labs-Cascade-3-30B-A3B-tt-model` es un bundle autocontenido para `tt-model-manager` que permite ejecutar el modelo `Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix` —derivado a su vez de `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`— sobre un único chip Tenstorrent Blackhole. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y su propósito es ofrecer una ruta de despliegue reproducible en hardware de inferencia alternativo a las GPU convencionales.

El modelo base es un MoE de 30B parámetros totales con 3B activos (de ahí el sufijo A3B) de la familia Nemotron, empaquetado aquí en formato `bfp4-packed` con un peso total de 19,55 GB. El bundle expone un endpoint HTTP compatible con la API de OpenAI (`/health`, `/v1/models`, `/v1/chat/completions`) y fija la revisión del checkpoint en `f8bdc3e482`, lo que facilita la reproducibilidad del despliegue.

Su relevancia radica en que demuestra que un MoE de 30B puede servirse en un solo chip Blackhole con decodificación trazada, alcanzando 890,19 tok/s en prefill (pp512) y 92,14 tok/s en generación (tg128) a batch 1. Es, por tanto, una opción interesante para quienes trabajan con aceleradores Tenstorrent o quieren evaluar alternativas de hardware sin depender exclusivamente de CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (familia Nemotron, tag `nemotron_h`); detalles internos no disponibles |
| Parametros totales | 30B (según nombre del modelo) |
| Parametros activos | 3B (sufijo A3B) |
| Longitud de contexto | 4224 tokens (`max_seq=4224` en la configuración del bundle) |
| Tipos de cuantizacion | `bfloat4_b` / `bfp4-packed` (formato propio del bundle) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 para scripts y manifiesto del bundle; los pesos subyacentes de `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` permanecen bajo OpenMDW-1.1 |
| Formato de pesos | `bfp4-packed/` (19,55 GB), empaquetado para `tt-model-manager` |

## Arquitectura y entrenamiento

La información disponible indica que el modelo pertenece a la familia Nemotron y que se trata de un MoE con 30B parámetros totales y 3B activos, etiquetado con `nemotron_h`. No se proporcionan detalles sobre el número de capas, dimensión de las expertas, mecanismo de enrutamiento ni sobre el proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). Tampoco se documentan innovaciones técnicas específicas del modelo base en la model card del bundle.

El bundle en sí añade capas de ingeniería orientadas al despliegue: empaquetado en `bfp4-packed` para el formato de bloque de punto flotante propio de Tenstorrent, decodificación trazada (traced decode) para el chip Blackhole, y compatibilidad con `tensix-runner` y `tensix-kernels`. La configuración fija `max_seq=4224`, `MTP` desactivado y un límite de 180 W TDP en el chip `p300c`. También se reporta paridad `eager==traced 32/32`, lo que indica que la ejecución trazada coincide con la ejecución eager en las pruebas realizadas.

## Capacidades

- Generación de texto en inglés y otros idiomas (idiomas no especificados en la model card).
- Razonamiento y generación de código: capacidades heredadas del modelo base Nemotron, aunque no se documentan benchmarks en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Servicio mediante API HTTP compatible con OpenAI (`/v1/chat/completions`), lo que facilita la integración con clientes existentes.
- Ejecución en un único chip Tenstorrent Blackhole (`P150` / `p300c`), con decodificación trazada.

## Casos de uso

- Servicio de chat compatible con OpenAI en hardware Tenstorrent: el bundle expone `/v1/chat/completions`, de modo que puede conectarse a clientes y frameworks que ya hablan el protocolo OpenAI sin adaptadores adicionales, útil en entornos con aceleradores Blackhole.
- Evaluación de alternativas de hardware para inferencia de MoE: con 92,14 tok/s en tg128 a batch 1 y 890,19 tok/s en pp512, el bundle permite medir el rendimiento real de un MoE de 30B/3B activos en un solo chip Blackhole y compararlo con despliegues en GPU.
- Despliegue en entornos con restricciones de consumo: el chip opera con un límite de 180 W TDP, lo que lo hace adecuado para instalaciones donde el presupuesto térmico o eléctrico es limitado y no se quiere recurrir a GPU de datacenter.
- Reproducibilidad de experimentos: el bundle fija la revisión del checkpoint (`f8bdc3e482`) y el manifiesto, permitiendo reconstruir exactamente el mismo entorno de ejecución en distintos equipos con `tt-model pull` y `tt-model serve`.
- Prototipado de aplicaciones de generación de texto con contexto medio: con `max_seq=4224`, el modelo cubre conversaciones multi-turno y tareas de resumen o extracción sobre documentos de extensión moderada.
- Integración en pipelines de CI para validación de modelos: la paridad `eager==traced 32/32` y el endpoint `/health` permiten automatizar pruebas de humo y comprobar que el despliegue responde correctamente tras cada actualización.
- Investigación sobre cuantización de bloque en punto flotante: el formato `bfp4-packed` y el código de `tensix-bfp-gptq` sirven como base para estudiar técnicas de compresión específicas para Tensix.

## Benchmarks y rendimiento

Medido en un chip Blackhole `p300c` (TT-QuietBox 2), límite de 180 W TDP, batch 1, decodificación trazada, MTP desactivado, con `--kernels`:

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Paridad |
|---|---:|---:|---:|---:|---|
| `bfp4-packed/` | 1 | 890,19 | 92,14 | 90,06 | eager==traced 32/32 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM equivalente: el bundle `bfp4-packed/` ocupa 19,55 GB en disco; el chip Blackhole dispone de memoria propia, no se especifica la huella exacta en memoria durante la inferencia.
- GPU recomendadas: no aplica; el bundle está diseñado para Tenstorrent Blackhole (`P150` / `p300c`, 1 chip).
- Compatibilidad con GPU de consumo: no disponible; el formato `bfp4-packed` y los kernels Tensix son específicos de Tenstorrent.
- Opciones de despliegue: `tt-model-manager` (`tt-model pull`, `tt-model serve`), `tensix-runner` y `tensix-kernels`. El servidor expone un endpoint HTTP compatible con OpenAI en el puerto configurado (por ejemplo, 8000).
- Latencia y throughput: 890,19 tok/s en pp512, 92,14 tok/s en tg128 con distancia 0 y 90,06 tok/s en tg128 con distancia 4096, a batch 1 en un chip `p300c` con límite de 180 W.
- Límite de secuencia: `max_seq=4224` tokens en la configuración del bundle.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-tt-model (este) | 30B totales / 3B activos | 4224 | Apache 2.0 (bundle) / OpenMDW-1.1 (pesos) | Hugging Face, bundle `tt-model-manager` |
| `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` | 30B totales / 3B activos | no disponible | OpenMDW-1.1 | Hugging Face |
| `Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix` | 30B totales / 3B activos | no disponible | no disponible | Hugging Face |
| Otros MoE de ~30B (p. ej. familia Mixtral) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad para establecer comparaciones de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La información sobre idiomas soportados, sesgos y riesgos de alucinación no está disponible en la model card; deben evaluarse antes de usar el modelo en producción.
- La ventana de contexto está limitada a 4224 tokens en la configuración del bundle, inferior a la de muchos modelos contemporáneos; no es adecuado para documentos o conversaciones muy largas.
- El bundle está acoplado al hardware Tenstorrent Blackhole y al formato `bfp4-packed`; no es portable a GPU NVIDIA/AMD sin conversión y kernels alternativos.
- La licencia de los pesos subyacentes es OpenMDW-1.1, distinta de la Apache 2.0 del bundle; es necesario revisar ambas antes de un uso comercial.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No se documentan capacidades de tool calling, agentes ni modo thinking; no deben asumirse sin verificación empírica.
- El rendimiento reportado corresponde a batch 1 y decodificación trazada con MTP desactivado; el throughput con lotes mayores o MTP activado no está documentado.

## Enlaces

- Hugging Face (bundle): https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-tt-model
- Pesos Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
- `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
