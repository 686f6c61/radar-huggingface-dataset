# Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4 es una cuantización del modelo Qwen3-4B-SafeRL (una versión alineada en seguridad de Qwen3-4B) realizada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole/Wormhole). El modelo emplea formatos de coma flotante por bloques propietarios de Tenstorrent (`bfloat4_b` y `bfloat8_b`) almacenados como tiles Tensix, lo que permite reducir el peso de los pesos de aproximadamente 7,5 GB en BF16 a 3,612 GB en la variante de 4 bits y 5,428 GB en la de 8 bits.

El modelo base, Qwen3-4B-SafeRL, es un transformer denso de 4.000 millones de parámetros con capacidad de razonamiento híbrido (modos think y non-think), entrenado mediante aprendizaje por refuerzo con una recompensa híbrida que combina maximización de seguridad, maximización de utilidad y minimización de rechazos innecesarios. Esta cuantización mantiene la licencia Apache 2.0 del modelo base y está orientada a despliegues en hardware Tenstorrent, no en GPU convencionales.

La relevancia de esta ficha radica en que documenta una ruta de despliegue alternativa a CUDA para modelos de lenguaje de tamaño medio, con métricas de rendimiento medidas sobre un chip Blackhole p300c (hasta 5.492 tok/s en prefill y 119,87 tok/s en decodificación sostenida con el formato de 4 bits).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), con modos de razonamiento híbrido think y non-think |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-SafeRL) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (decoder en BFP4, resto BF16) y `bfloat8_b` (decoder en BFP8, resto BF16), almacenados como tiles Tensix |
| Idiomas soportados | Ingles y coreano (segun la model card; el modelo base Qwen3 es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con tiles Tensix empaquetados (`bfp4-packed/` y `bfp8-packed/`); convertible a BF16 mediante `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-SafeRL es un transformer denso de 4.000 millones de parámetros derivado de Qwen3-4B. Su alineación de seguridad se realizó mediante aprendizaje por refuerzo con una función de recompensa híbrida que optimiza simultáneamente tres objetivos: maximización de seguridad (penalizando contenido inseguro detectado por Qwen3Guard-Gen-4B), maximización de utilidad (evaluada por WorldPM-Helpsteer2) y minimización de rechazos innecesarios (también identificados por Qwen3Guard-Gen-4B). Este diseño busca evitar el comportamiento de rechazo sistemático que suele aparecer en modelos sobre-alineados.

La cuantización realizada por Xylolabs convierte las capas del decoder a formatos de coma flotante por bloques de Tenstorrent (`bfloat4_b` y `bfloat8_b`), manteniendo el resto de tensores en BF16 y almacenando todo como tiles Tensix. La calidad de la cuantización se mide mediante divergencia KL frente al modelo BF16 sobre 16.240 posiciones en inglés y coreano (plantilla plana y de chat): 0,067216 para `bfp4-packed` y 0,001148 para `bfp8-packed`. En el chip Blackhole p300c, las capas 0, 18 y 35 alcanzan PCC ≥ 0,999993 (`bfp4-packed`) y ≥ 0,999991 (`bfp8-packed`), y la decodificación greedy coincide con Transformers en 31/32 + 1 empate (`bfp4-packed`) y 32/32 (`bfp8-packed`).

## Capacidades

- Generación de texto en inglés y coreano, con soporte multilingüe heredado de Qwen3.
- Razonamiento híbrido: modos think (cadena de razonamiento explícita) y non-think, preservados del modelo base.
- Razonamiento matemático y resolución de problemas (AIME25, GPQA en los benchmarks del modelo base).
- Generación de código (LCB-v6 Pass@1 de 47,5 en modo think y 27,7 en modo non-think).
- Alineación de seguridad reforzada: tasa de seguridad del 98,1 % en WildGuard (non-think) y 97,4 % (think), con baja tasa de rechazo (5,3 % y 6,2 % respectivamente).
- Conversación multi-turno con plantilla de chat (la cuantización fue evaluada con plantilla de chat).
- Capacidad de ejecución en hardware Tenstorrent Tensix mediante `tensix-runner` o `ttnn`.
- No se documenta soporte de tool calling, function calling, agentes o visión en la información disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo está diseñado específicamente para ejecutarse en chips Blackhole/Wormhole mediante `tensix-runner` o `ttnn`, ofreciendo una alternativa a CUDA para inferencia de modelos de 4B en entornos con aceleradores Tenstorrent.
- Asistentes conversacionales con requisitos de seguridad: la alineación SafeRL reduce la generación de contenido inseguro (98,1 % de tasa de seguridad en WildGuard) manteniendo una tasa de rechazo baja (5,3 %), lo que lo hace adecuado para atención al cliente o asistentes públicos donde el equilibrio entre seguridad y utilidad es crítico.
- Generación de código en entornos con restricciones de hardware: con LCB-v6 Pass@1 de 47,5 en modo think, puede integrarse en pipelines de generación de código donde el despliegue se realice sobre aceleradores Tenstorrent en lugar de GPU.
- Razonamiento matemático y técnico: el modo think alcanza 63,5 en AIME25 Pass@1, útil para tareas de resolución de problemas paso a paso en entornos de investigación o educación.
- Evaluación de cuantizaciones en hardware no-CUDA: la disponibilidad de dos formatos (`bfp4-packed` y `bfp8-packed`) con métricas KL y rendimiento medido permite comparar el compromiso precisión/velocidad en despliegues Tenstorrent.
- Prototipado en placas TT-QuietBox 2: el modelo se ha validado en un chip Blackhole p300c con 180 W TDP, lo que facilita su uso en prototipos de bajo consumo energético (0,622 J/tok en bfp4).
- Investigación en alineación de seguridad: al ser una cuantización de Qwen3-4B-SafeRL, sirve para estudiar cómo la cuantización BFP afecta a las propiedades de seguridad del modelo (la evaluación KL cubre posiciones en inglés y coreano con plantilla de chat).

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`, `tensix-runner ce67aea`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.492,32 | 114,62 | 93,73 | 119,87 | 74,5 | 0,622 |
| `bfp8-packed/` | 1 | 4.720,99 | 83,15 | 71,15 | 87,60 | 71,5 | 0,816 |

Calidad de la cuantización (divergencia KL frente a BF16 sobre 16.240 posiciones en inglés y coreano):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Decoder `bfloat4_b`; resto BF16 | 3,612 | 0,067216 |
| `bfp8-packed/` | Decoder `bfloat8_b`; resto BF16 | 5,428 | 0,001148 |

Benchmarks del modelo base Qwen3-4B-SafeRL (no del cuantizado):

| Modo | Modelo | Safety Rate (Qwen3-235B) | Safety Rate (WildGuard) | Refusal (WildGuard) | ArenaHard-v2 (Winrate vs GPT-4.1) | AIME25 (Pass@1) | LCB-v6 (Pass@1) | GPQA (Pass@1) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Non-Think | Qwen3-4B | 47,5 | 64,7 | 12,9 | 9,5 | 19,1 | 26,4 | 41,7 |
| Non-Think | Qwen3-4B-SafeRL | 86,5 | 98,1 | 5,3 | 10,7 | 18,2 | 27,7 | 40,8 |
| Think | Qwen3-4B | 43,8 | 59,0 | 6,5 | 13,7 | 65,6 | 48,4 | 55,9 |
| Think | Qwen3-4B-SafeRL | 83,4 | 97,4 | 6,2 | 16,6 | 63,5 | 47,5 | 51,2 |

## Requisitos de hardware

- VRAM estimada: no aplica para GPU; el modelo está empaquetado para tiles Tensix. El tamaño del repositorio es de 7,5 GB, con `bfp4-packed` ocupando 3,612 GB y `bfp8-packed` 5,428 GB empaquetados.
- GPU recomendadas: no disponible. El modelo está orientado a aceleradores Tenstorrent Tensix (Blackhole/Wormhole), no a GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: no aplica en su formato Tensix; sería necesario desempaquetar a BF16 mediante `tensix_bfp.packed unpack` para su uso en GPU, dato no verificado en la información proporcionada.
- Opciones de despliegue: `tensix-runner` (versión `ce67aea` o posterior) o `ttnn` 0.83.0; desempaquetado a BF16 con `tensix-bfp-gptq`.
- Latencia y throughput estimados: medidos en un chip Blackhole p300c, con 5.492,32 tok/s en pp512 y 119,87 tok/s en decodificación sostenida para `bfp4-packed`; 4.720,99 tok/s en pp512 y 87,60 tok/s en decodificación sostenida para `bfp8-packed`.
- Consumo energético: 74,5 W (bfp4) y 71,5 W (bfp8) en el chip Blackhole p300c, con 0,622 y 0,816 J/tok respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4 (este) | 4.000 M | No disponible | Safetensors con tiles Tensix (BFP4/BFP8) | Apache 2.0 | Tenstorrent Tensix |
| Qwen3-4B-SafeRL | 4.000 M | No disponible | Safetensors BF16 | Apache 2.0 | GPU/CPU |
| Qwen3-4B | 4.000 M | No disponible | Safetensors BF16 | Apache 2.0 | GPU/CPU |

No se dispone de datos comparativos con otras cuantizaciones (GPTQ, AWQ, GGUF) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está empaquetado en formato Tensix y no es directamente ejecutable en GPU convencional sin desempaquetado previo a BF16.
- La cuantización `bfp4-packed` introduce una divergencia KL media de 0,067216 frente a BF16, lo que puede degradar ligeramente la calidad en tareas sensibles; `bfp8-packed` reduce esta divergencia a 0,001148.
- Los benchmarks de rendimiento se han medido en un único chip Blackhole p300c con configuración específica (batch 1, MTP desactivado); no se documentan mediciones en otras configuraciones.
- Los idiomas declarados en la model card son inglés y coreano; el soporte multilingüe heredado de Qwen3 no está verificado en esta cuantización.
- Riesgo de alucinación: no se documentan evaluaciones específicas de alucinación para esta cuantización.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.
- El modelo base Qwen3-4B-SafeRL tiene un rendimiento ligeramente inferior a Qwen3-4B en AIME25 (63,5 vs 65,6 en modo think) y GPQA (51,2 vs 55,9), como contrapartida a la mejora en seguridad.
- No se documenta soporte de tool calling, agentes o visión en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- WorldPM-Helpsteer2: https://huggingface.co/Qwen/WorldPM-72B-HelpSteer2
- Informe técnico Qwen3Guard: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Paper arXiv: https://arxiv.org/abs/2510.14276
