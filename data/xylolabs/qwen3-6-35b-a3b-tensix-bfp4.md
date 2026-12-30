# Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4 es una exportación cuantizada en formato block-floating-point de 4 bits (`bfloat4_b`) del modelo multimodal Qwen/Qwen3.6-35B-A3B, empaquetada en tiles específicos para las NPU Tensix de Tenstorrent. La publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., como parte de su ecosistema de herramientas `tensix-runner`, `tensix-kernels` y `tensix-bfp-gptq`.

El problema que resuelve es la ejecución eficiente de un modelo de 35.000 millones de parámetros en hardware NPU de Tenstorrent (Blackhole p300c, Wormhole), un objetivo que exige una precisión de 4 bits con bloques compartidos compatible con las unidades de cómputo Tensix. Según la model card, la cuantización afecta a atención, DeltaNet y expertos enrutados y compartidos, mientras el resto de tensores permanece en `bf16`, con un tamaño de repositorio de 23,6 GB y una divergencia media KL de 0,05013 frente al modelo original.

Su relevancia actual radica en que permite servir un modelo multimodal MoE de gran tamaño en aceleradores alternativos a las GPU, con trazas y kernels optimizados (`--kernels`) y benchmarks medidos en un TT-QuietBox 2 de 180 W TDP, lo que lo convierte en una referencia útil para evaluar despliegues de bajo consumo energético.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) con atención y DeltaNet; arquitectura base de Qwen/Qwen3.6-35B-A3B |
| Parametros totales | 35B (según el identificador del modelo; recuento de parámetros no verificado) |
| Parametros activos | 3B (según el identificador "A3B" del modelo base; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (block-floating-point de 4 bits) en atención, DeltaNet y expertos enrutados y compartidos; resto en `bf16`; exportación empaquetada en tiles Tensix (`bfp4-packed/`) |
| Idiomas soportados | no disponible (los benchmarks de KL usan texto en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en `bfp4-packed/`; desempacables a `bf16` para Transformers con `python -m tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.6-35B-A3B es un modelo Mixture-of-Experts multimodal con proceso de imagen y texto. Esta versión no entrenada desde cero: es una cuantización post-entrenamiento (GPTQ, según el nombre del repositorio `tensix-bfp-gptq`) que convierte atención, capas DeltaNet y expertos enrutados y compartidos a `bfloat4_b`, manteniendo el resto de tensores en `bf16`. El resultado se empaqueta en tiles Tensix para su ejecución en NPU mediante `ttnn` y `tt-metal`.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La cuantización se evalúa con una divergencia media KL de 0,05013 sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano), lo que indica la fidelidad de la aproximación respecto al modelo original. La inferencia requiere `tensix-runner` v0.4.0 o posterior y, para ejecuciones con imagen, la misma versión o superior en Blackhole.

## Capacidades

- Generación de texto y comprensión de imagen y texto (pipeline `image-text-to-text`), heredadas del modelo base Qwen3.6-35B-A3B.
- Razonamiento y matemáticas: capacidades propias del modelo base, no verificadas específicamente en esta cuantización.
- Generación de código: no confirmada en la model card; depende del modelo base.
- Tool calling y function calling: no disponible en la información proporcionada.
- Agentes y razonamiento multi-paso: no disponible.
- Multilingüe: la evaluación de KL cubre inglés y coreano; la lista completa de idiomas no está publicada.
- Capacidad especial: ejecución en NPU Tensix de Tenstorrent con kernels trazados (`--kernels`), paralelismo tensorial TP2/TP4 y trazado de potencia y consumo energético.

## Casos de uso

- Servir un modelo multimodal de 35B en hardware NPU de Tenstorrent: la exportación empaquetada permite ejecutar `Qwen3.6-35B-A3B` en Blackhole p300c con 1, 2 o 4 chips, útil cuando no hay acceso a GPU de gran memoria.
- Despliegue de bajo consumo en el borde o en laboratorio: con 1 chip se obtienen 90,53 tok/s en estado estacionario y 54,8 W, un perfil adecuado para prototipos con restricciones energéticas.
- Procesamiento de documentos con imagen: el pipeline `image-text-to-text` y la ejecución con `--image` permiten extraer y resumir información de capturas, formularios o gráficos en entornos de cómputo de bajo TDP.
- Evaluación comparativa de cuantizaciones: la KL de 0,05013 sobre WikiText-2 y Wikipedia coreana sirve como referencia para medir la pérdida de calidad de BFP4 frente a bf16 antes de decidir una cuantización en producción.
- Punto de partida para cuantizaciones propias: el repositorio `tensix-bfp-gptq` y el comando de desempaquetado a `bf16` permiten reutilizar la receta en otros modelos MoE destinados a Tensix.
- Investigación sobre escalado en tensor parallel: los datos de TP1/TP2/TP4 (1.958–2.906 tok/s en pp512, 80,31–104,99 tok/s en tg128 d0) son útiles para modelar el rendimiento de MoE cuantizados en topologías multi-chip.

## Benchmarks y rendimiento

Benchmarks medidos en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, `--kernels` trazado, batch 1, decodificación simple, `ttnn 0.83.0`; erosiones de 1, 2 y 4 chips coinciden 32/32 con ejecución eager):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Estable (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.958 | 80,31 | 81,43 | 90,53 | 54,8 | 0,606 |
| `bfp4-packed/` | 2 (TP2) | 2.521 | 97,85 | 95,80 | 108,28 | 103,1 | 0,952 |
| `bfp4-packed/` | 4 (TP4) | 2.906 | 104,99 | 101,87 | 116,97 | 183,9 | 1,573 |

Fidelidad de la cuantización: KL media de 0,05013 sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2, Wikipedia en coreano).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- NPU objetivo: Tenstorrent Blackhole p300c (probado en TT-QuietBox 2, 180 W TDP), con Wormhole mencionado como arquitectura de la familia Tensix aunque sin datos de rendimiento.
- Tamaño de la exportación: 23,6 GB en `bfp4-packed/`. El dato de VRAM para Transformers tras desempaquetar a `bf16` no está disponible y no debe inferirse del recuento de parámetros sin verificar.
- Escalado: soporta 1, 2 (TP2) y 4 (TP4) chips; el pico de rendimiento medido es 2.906 tok/s en prefill y 116,97 tok/s en estado estacionario con 4 chips.
- Opciones de despliegue: `tensix-runner` v0.1.0 o posterior (`tensix-runner run ... --chips N --kernels ...`), el runner integrado en oTensix (nombre corto `qwen3.6:35b-a3b`), y Transformers tras el desempaquetado a `bf16` mediante `tensix-bfp-gptq`.
- La primera ejecución compila los kernels y tarda más.
- No cabe en GPU de consumo (RTX 4090) por el tamaño de 23,6 GB en 4 bits, aunque no se ha verificado memoriamente; la model card no publica requisitos para GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4 | 35B (3B activos, no verificado) | no disponible | 90,53 tok/s en 1 chip Blackhole; 116,97 tok/s en 4 chips | Apache 2.0 | Hugging Face, formato Tensix BFP4 |
| Qwen/Qwen3.6-35B-A3B (base) | 35B (3B activos, no verificado) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix | 35B (3B activos, no verificado) | no disponible | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |

No se han proporcionado datos de benchmarks ni de modelos comparables adicionales; los dos modelos de la tabla son el modelo base y una variante de la misma familia.

## Limitaciones y advertencias

- La cuantización a `bfloat4_b` introduce pérdida de calidad: KL media de 0,05013 sobre texto en inglés y coreano; no se ha evaluado la degradación en tareas de código, matemáticas o razonamiento ni en modalidad de imagen.
- Los datos de rendimiento se han medido en un única configuración (Blackhole p300c, batch 1, decodificación simple); no hay datos de batch mayor, contexto largo ni cuantificación alternativa.
- La lista de idiomas soportados no está publicada; solo se documentan evaluación en inglés y coreano.
- El modelo está empaquetado en tiles Tensix: no funciona directamente con Transformers sin desempacar a `bf16`, lo que aumenta requisitos de memoria y no está cuantificado en la ficha.
- Requiere `tensix-runner` v0.4.0 o superior; la ejecución con imagen está limitada a Blackhole.
- Licencia Apache 2.0 con cambios listados en `NOTICE`; no hay restricciones adicionales documentadas, pero conviene verificar `NOTICE` antes de distribución.
- Proyecto comunitario independiente, no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de alucinación en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante Tenstorrent Tensix: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Cuantización BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Benchmark completo: BENCHMARKS.md en el repositorio de Hugging Face
