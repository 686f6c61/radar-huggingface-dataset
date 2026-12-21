# Xylolabs/Qwen3-4B-Thinking-2507-Tensix-BFP4

## Resumen

Qwen3-4B-Thinking-2507-Tensix-BFP4 es una cuantización del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, preparada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole y Wormhole). El modelo base es un transformer causal de 4.000 millones de parámetros (3.600 millones sin embeddings), 36 capas y atención con GQA (32 cabezas de consulta y 8 de clave/valor), especializado exclusivamente en modo razonamiento con ventana de contexto nativa de 262.144 tokens.

La particularidad de esta ficha es que no se distribuyen pesos en BF16 ni en formatos convencionales como GGUF, sino en teselas nativas de Tensix en punto flotante de bloque (`bfloat4_b` y `bfloat8_b`), empaquetadas en dos carpetas separadas. La cuantización a 4 bits reduce el tamaño empaquetado a 3,612 GB y a 8 bits a 5,428 GB, con una divergencia KL media frente a BF16 de 0,04599 y 0,00087 respectivamente sobre 16.256 posiciones en inglés y coreano.

Es relevante porque demuestra que el razonamiento de un modelo de 4B puede servirse en hardware no-GPU con consumo energético medido (0,766 J/token en configuración de dos chips Blackhole con BFP4) y velocidades de decodificación sostenida de 167 tok/s, lo que abre la puerta a despliegues en el borde y en entornos con restricciones térmicas o de potencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso, 36 capas, GQA (32 Q / 8 KV) |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | `bfloat4_b` (atención y MLP) con resto en BF16; `bfloat8_b` (atención y MLP) con resto en BF16; ambos en teselas Tensix empaquetadas |
| Idiomas soportados | No disponible en la información proporcionada (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con teselas Tensix empaquetadas (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer causal denso de 36 capas con atención multi-cabeza por grupos (32 cabezas de consulta, 8 de clave/valor), 4.000 millones de parámetros totales y 3.600 millones sin contar los embeddings. Fue entrenado en dos fases (pretraining y post-training) por el equipo Qwen, con mejoras específicas en razonamiento lógico, matemáticas, ciencia, código y seguimiento de instrucciones respecto a la versión Qwen3-4B-Thinking original. La versión 2507 incrementa la longitud de razonamiento y refuerza la comprensión de contexto largo hasta 262.144 tokens.

Sobre el modelo base, Xylolabs aplica una cuantización GPTQ a punto flotante de bloque dirigida a las teselas Tensix de Tenstorrent. Las capas de atención y MLP se almacenan en `bfloat4_b` o `bfloat8_b`, mientras que el resto de tensores permanece en BF16. Los pesos se empaquetan en el formato de tesela nativo de Tensix y se cargan mediante `tensix-runner` o se desempaquetan a BF16 con `tensix_bfp.packed unpack`. La fidelidad numérica se documenta con una KL media frente a BF16 de 0,04599 (BFP4) y 0,00087 (BFP8); las capas 0, 18 y 35 alcanzan un PCC igual o superior a 0,999941, y la decodificación greedy de 32 tokens coincide con Transformers en 32/32 casos para BFP4 (2 y 4 chips) y BFP8 (2 chips), y en 31+1/32 para BFP8 (1 y 4 chips).

## Capacidades

- Razonamiento de cadena larga en modo thinking obligatorio: el modelo solo opera en modo razonamiento y la plantilla de chat incluye automáticamente la etiqueta de apertura think, por lo que la salida puede mostrar únicamente la etiqueta de cierre.
- Razonamiento lógico, matemáticas, ciencia y código con mejoras sustanciales respecto a Qwen3-4B-Thinking en benchmarks académicos.
- Comprensión de contexto largo de hasta 262.144 tokens, útil para documentos extensos y conversaciones multi-turno.
- Seguimiento de instrucciones, uso de herramientas (tool calling) y generación de texto mejorados según la model card del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada; la evaluación de cuantización se realizó sobre inglés y coreano.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Razonamiento matemático y científico en el borde: el modelo puede resolver problemas de varios pasos con cadena de pensamiento larga sobre un TT-QuietBox 2 (dos chips Blackhole) a 128-167 tok/s sostenidos, con un consumo de 0,766 J/token en BFP4, adecuado para entornos con límite térmico o alimentación restringida.
- Asistente de código en pipelines de integración: con 262.144 tokens de contexto puede ingerir repositorios completos o grandes diffs y generar parches; el soporte de tool calling del modelo base permite integrarlo en flujos de CI/CD con llamadas a herramientas externas.
- Análisis de documentos extensos: informes técnicos, contratos o expedientes de decenas de miles de tokens caben en una sola ventana, evitando técnicas de recuperación fragmentada y preservando coherencia entre secciones.
- Atención al cliente multi-turno con razonamiento: conversaciones largas con historial completo y respuestas argumentadas; el modo thinking obligatorio favorece respuestas más meditadas en consultas complejas.
- Tutoría educativa paso a paso: la cadena de razonamiento explícita permite mostrar el desarrollo de problemas de matemáticas y ciencias, útil en plataformas de aprendizaje con despliegue en hardware de bajo consumo.
- Evaluación comparativa de cuantización: las dos carpetas (`bfp4-packed/` y `bfp8-packed/`) permiten medir el compromiso entre tamaño (3,612 GB frente a 5,428 GB) y fidelidad (KL 0,04599 frente a 0,00087) en un mismo hardware, útil para calibrar políticas de despliegue.
- Investigación en aceleradores no-GPU: sirve como referencia reproducible de inferencia en Tensix con métricas de potencia y energía por token publicadas.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-Thinking-2507 frente a Qwen3-30B-A3B Thinking y Qwen3-4B Thinking (los datos de la model card se cortan tras la sección de razonamiento; solo se muestran las filas disponibles):

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---:|---:|---:|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |

Rendimiento medido de la cuantización en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificación sostenida (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 2 | 7.898,62 | 154,25 | 128,55 | 167,22 | 128,0 | 0,766 |
| `bfp4-packed/` | 4 | 6.617,06 | 137,90 | 120,48 | 158,04 | 200,8 | 1,271 |
| `bfp8-packed/` | 1 | 4.269,58 | 78,79 | 69,69 | 83,33 | 71,0 | 0,853 |
| `bfp8-packed/` | 2 | 6.576,27 | 123,18 | 106,53 | 134,43 | 134,1 | 0,998 |
| `bfp8-packed/` | 4 | 7.873,68 | 132,62 | 114,67 | 143,86 | 218,2 | 1,517 |

## Requisitos de hardware

- VRAM no aplica: los pesos están en formato de tesela Tensix y se ejecutan sobre aceleradores Tenstorrent, no sobre GPU.
- Tamaño empaquetado: 3,612 GB para `bfp4-packed/` y 5,428 GB para `bfp8-packed/`.
- Hardware objetivo: Tenstorrent Blackhole (`p300c`, 180 W TDP) y, según las etiquetas del repositorio, también Wormhole. Las mediciones publicadas corresponden a TT-QuietBox 2 con configuraciones de 1, 2 y 4 chips.
- Configuración mínima medida: `bfp8-packed/` funciona con un solo chip a 83,33 tok/s sostenidos y 71 W; `bfp4-packed/` requiere dos chips para las cifras publicadas (167,22 tok/s sostenidos, 128 W).
- Despliegue: `tensix-runner` (commit `ce67aea` o posterior) para ejecución directa; `tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq` para desempaquetar a BF16. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI para estos pesos.
- Latencia y throughput: ver tabla de benchmarks; el mejor punto medido es BFP4 con 2 chips (167,22 tok/s sostenidos, 0,766 J/token) y el de menor consumo es BFP8 con 1 chip (71 W, 0,853 J/token).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-Tensix-BFP4 (este) | 4,0B (3,6B sin embeddings) | 262.144 | Apache 2.0 | Teselas Tensix empaquetadas (3,612 GB BFP4 / 5,428 GB BFP8) | 167,22 tok/s en 2× Blackhole; KL 0,04599 frente a BF16 |
| Qwen3-4B-Thinking-2507 (base) | 4,0B | 262.144 | Apache 2.0 | safetensors BF16 en Hugging Face | MMLU-Pro 74,0; GPQA 65,8; SuperGPQA 47,8 |
| Qwen3-4B Thinking (versión anterior) | 4,0B | no disponible en la información | Apache 2.0 | safetensors en Hugging Face | MMLU-Pro 70,4; GPQA 55,9; SuperGPQA 42,7 |
| Qwen3-30B-A3B Thinking (MoE) | 30B totales (activos no disponibles en la información) | no disponible en la información | Apache 2.0 | safetensors en Hugging Face | MMLU-Pro 78,5; GPQA 65,8; SuperGPQA 51,8 |

## Limitaciones y advertencias

- Solo modo thinking: el modelo no admite modo instruct sin razonamiento; la plantilla de chat fuerza la etiqueta de apertura think y las respuestas pueden ser considerablemente más largas y lentas que en un modelo instruct convencional.
- Longitud de razonamiento incrementada en la versión 2507: la propia model card recomienda reservarlo para tareas de razonamiento complejas, ya que en consultas simples el coste en tokens puede ser desproporcionado.
- Dependencia de hardware específico: los pesos están en teselas Tensix empaquetadas y no se cargan directamente en GPUs; para usar en otro hardware hay que desempaquetar a BF16 con `tensix_bfp.packed unpack`, lo que elimina la ventaja de tamaño.
- Fidelidad numérica de BFP4: la KL media de 0,04599 frente a BF16 es unas 50 veces mayor que la de BFP8 (0,00087); en tareas sensibles a la precisión conviene validar con BFP8.
- Riesgo de alucinación inherente a modelos de 4B en tareas de conocimiento abierto, agravado por la cuantización a 4 bits.
- Idiomas: no se documenta la lista de idiomas soportados; la evaluación de la cuantización solo cubre inglés y coreano, por lo que el comportamiento en castellano no está verificado en esta ficha.
- Licencia Apache 2.0 declarada por el modelo base; el repositorio incluye un archivo NOTICE con los cambios introducidos por la cuantización, que debe revisarse antes de redistribuir.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio tiene 50 descargas y 0 likes en el momento de la consulta, y el comando de descarga de la model card referencia un ID distinto (`Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix`) al del repositorio actual, lo que puede causar errores al copiar el ejemplo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper referenciado (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tensix-BFP4/blob/main/BENCHMARKS.md
