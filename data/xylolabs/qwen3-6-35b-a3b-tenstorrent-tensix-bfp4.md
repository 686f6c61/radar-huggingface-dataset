# Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4 es una exportación cuantizada del modelo multimodal Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs y empaquetada en tiles específicos para las NPU Tensix de Tenstorrent. El modelo base es un transformer de tipo mezcla de expertos (MoE) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos, entrenado para tareas de generación de texto e imagen-texto. La versión de Xylolabs aplica cuantización en block floating point `bfloat4_b` (BFP4) a las capas de atención, DeltaNet y a los expertos enrutados y compartidos, manteniendo el resto en `bf16`, y empaqueta los pesos en formato de tiles compatible con el runtime `tensix-runner` (v0.4.0 o posterior).

El modelo llega a este punto de la historia por tres motivos: la creciente demanda de ejecutar modelos MoE de gran tamaño en hardware alternativo a GPU; la ventaja energética de las NPU de Tenstorrent (la medición publicada cifra 54,8 W por chip en modo de decodificación plano a 1 chip); y la necesidad de cuantizaciones compatibles con la arquitectura Tensix, que no ejecuta operaciones genéricas de GPU y exige empaquetado en tiles. La licencia Apache 2.0 heredada del modelo base y el tamaño del repositorio (23,586 GB para los pesos BFP4) lo convierten en una opción accesible para investigación y despliegue en infraestructura Tenstorrent.

La ficha se centra en la versión que se puede ejecutar en Tensix, no en el modelo Qwen3.6 original. Los datos sobre arquitectura interna y entrenamiento del modelo base solo se mencionan cuando aparecen en la información disponible; en caso contrario se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con módulos de atención y DeltaNet (según el nombre de carpetas y la descripción de la model card); empaquetada en tiles Tensix |
| Parametros totales | 35B (según el identificador del modelo); recuento sin verificar |
| Parametros activos | ~3B (según el identificador "A3B") |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (block floating point BFP4) en atención, DeltaNet, expertos enrutados y expertos compartidos; resto en `bf16`; empaquetado en tiles |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` con empaquetado en tiles Tensix (carpeta `bfp4-packed/`); conversión a `bf16` posible mediante `tensix_bfp.packed unpack` |
| Tamano del repositorio | 23,586 GB |
| Pipeline | image-text-to-text |
| Hardware objetivo | NPU Tenstorrent Tensix (probado en Blackhole p300c / TT-QuietBox 2) |
| Runtime requerido | `tensix-runner` v0.4.0 o superior; `ttnn 0.83.0` en las pruebas publicadas |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, según la nomenclatura "A3B". La model card menciona capas de atención, DeltaNet, expertos enrutados y expertos compartidos, lo que indica una arquitectura híbrida que combina atención estándar con una variante lineal (DeltaNet) para mejorar el coste computacional en contexto largo. La cuantización BFP4 se aplica sobre esas cuatro categorías de capa, mientras que el resto de parámetros se mantienen en `bf16`. El formato `bfloat4_b` es un block floating point con 4 bits de mantisa y un bloque de exponente compartido, que se adapta mejor que un FP4 uniforme a la dinámica de activaciones en modelos MoE.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF o DPO ni detalles de la innovación técnica interna del modelo base. La model card de Xylolabs sí documenta una innovación de implementación: el empaquetado en tiles Tensix (`bfp4-packed/`) y un conjunto de kernels personalizados en `tensix-kernels`, con soporte de `FABRIC_1D_RING` para ejecución multi-chip. Las pruebas publicadas comparan ejecución en 1, 2 y 4 chips Blackhole p300c mediante paralelismo de tensores (TP). La comparación frente a ejecución eager es de 32/32 coincidencias en modo traced con 1, 2 y 4 chips, lo que indica equivalencia numérica con la ejecución no trazada.

## Capacidades

- Generación de texto en modo decodificación plano y en lote (batch 1 en las pruebas publicadas).
- Procesamiento imagen-texto (`pipeline: image-text-to-text`); la model card indica que la ejecución con imagen y texto (`--image`) funciona en Blackhole con `tensix-runner` v0.4.0 o posterior.
- Razonamiento y generación de código según las capacidades del modelo base Qwen3.6-35B-A3B (no se documentan detalles adicionales en la información disponible).
- Capacidades multilingües: no disponibles; la evaluación KL menciona posiciones en inglés y coreano, pero no se publica la lista de idiomas oficialmente soportados.
- Soporte de tool calling y function calling: no disponible en la model card; depende de las capacidades del modelo base, no documentadas en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la model card.
- Capacidades especiales: cuantización block floating point BFP4 optimizada para Tensix; ejecución multi-chip (TP2/TP4); trazas (`--trace`) y kernels personalizados (`--kernels`).

## Casos de uso

- Inferencia en NPU Tenstorrent bajo presupuesto energético: en un TT-QuietBox 2 con un solo chip Blackhole p300c se miden 90,53 tok/s en régimen estable con 54,8 W, lo que habilita despliegues embebidos o de borde donde la GPU no es viable por consumo o suministro.
- Servicio de chat de texto en producción con hardware Tensix: con 4 chips se obtienen 2.906 tok/s en prefill (pp512) y 116,97 tok/s en generación estable, suficiente para atender usuarios concurrentes siempre que el enrutado de peticiones y el batching se gestionen en el runtime.
- Procesamiento de imagen y texto en un mismo pipeline: el modelo admite entradas `--image` con `tensix-runner` v0.4.0 o superior, por lo que se puede usar para tareas de descripción, clasificación o razonamiento visual en entornos Tenstorrent.
- Evaluación y benchmark de cuantización BFP4: la model card publica una media KL de 0,05013 sobre 8.188 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano), útil para comparar métodos de compresión alternativos (FP4 uniforme, GPTQ, AWQ) sobre el mismo modelo base.
- Integración en pipelines de agentes de programación: la model card incluye un "Slowstart for humans" y un prompt para agentes que automatizan la descarga y el arranque; el modelo se puede usar como backend local en herramientas de generación de código si el runtime expone la API adecuada.
- I+D con conversión a `bf16` para Transformers: el comando `python -m tensix_bfp.packed unpack` permite recuperar pesos en `bf16` y usarlos en Hugging Face Transformers, útil para validación numérica y comparación con la versión cuantizada.
- Reproducción de experimentos de cuantización: el modelo y el código `tensix-bfp-gptq` permiten reproducir el proceso de cuantización block floating point y estudiar su impacto en la pérdida de calidad (KL) de forma controlada.

## Benchmarks y rendimiento

La model card publica un KL medio de 0,05013 sobre 8.188 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano) para la carpeta `bfp4-packed/`. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tarea en la información disponible; la comparativa disponible es solo de rendimiento en hardware Tenstorrent.

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, `--kernels` con trazas, batch 1, decodificación plana, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Estable (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.958 | 80,31 | 81,43 | 90,53 | 54,8 | 0,606 |
| `bfp4-packed/` | 2 (TP2) | 2.521 | 97,85 | 95,80 | 108,28 | 103,1 | 0,952 |
| `bfp4-packed/` | 4 (TP4) | 2.906 | 104,99 | 101,87 | 116,97 | 183,9 | 1,573 |

No hay en la información proporcionada una comparativa cuantitativa con otros modelos de la misma categoría (Qwen3.6-35B-A3B en bf16, otros MoE de tamaño similar) en tareas de razonamiento o generación de código.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para NPU Tenstorrent Tensix, no para GPU. El modelo base en `bf16` requeriría aproximadamente 70 GB de memoria, pero esa cifra no está publicada y no se puede inferir del recuento de parámetros sin verificar.
- GPU recomendadas: no disponible; la model card no documenta despliegue en GPU. La ejecución en Hugging Face Transformers requiere el desempaquetado a `bf16` y una memoria suficiente para el modelo base (no especificada).
- Consumer GPU: no se documenta soporte en RTX 4090, RTX 3090 ni similares.
- Opciones de despliegue: `tensix-runner` v0.4.0 o superior (repositorio `XylolabsInc/tensix-runner`), `tensix-kernels` (branch v0.4.0), oTensix (nombre corto `qwen3.6:35b-a3b`, ejecución con `--kernels`) y Hugging Face Transformers tras desempaquetar a `bf16` con `tensix_bfp.packed unpack`.
- Latencia y throughput estimados: publicados para 1, 2 y 4 chips Blackhole p300c en la tabla de benchmarks; 90,53 tok/s en régimen estable a 1 chip y 116,97 tok/s a 4 chips (TP4).
- Consumo: 54,8 W a 1 chip, 103,1 W a 2 chips, 183,9 W a 4 chips (según la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4 | 35B totales / ~3B activos | No disponible | Apache 2.0 | Hugging Face (`Xylolabs/...`), runtime `tensix-runner` | Cuantizado BFP4 para NPU Tensix |
| Qwen/Qwen3.6-35B-A3B (modelo base) | 35B totales / ~3B activos | No disponible | Apache 2.0 | Hugging Face | Versión sin cuantizar; el modelo base no documenta rendimiento en la información disponible |
| Otros MoE de ~30-40B | No disponible | No disponible | No disponible | No disponible | No hay datos comparativos en la información proporcionada |

No se dispone de modelos directamente comparables en la información dada para hacer una comparativa numérica fiable. Los modelos MoE de tamaño similar (por ejemplo, familias tipo Mixtral o similares) no aparecen referenciados en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; el modelo hereda los sesgos del modelo base Qwen3.6-35B-A3B, que no se describen.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluación publicada de fiabilidad ni de tasa de alucinación en la información disponible.
- Limitación de idioma: la evaluación KL cubre inglés y coreano; no se documenta la lista oficial de idiomas soportados.
- Restricción de licencia: Apache 2.0 del modelo base. La model card indica que los cambios respecto al modelo base se listan en `NOTICE`; hay que revisar ese archivo antes de redistribuir.
- Dependencia estricta del runtime: requiere `tensix-runner` v0.4.0 o superior y `tensix-kernels`; la primera ejecución compila los kernels y es más lenta. La ejecución multi-chip TP4 solo se ha validado con `ttnn 0.83.0` y combinaciones concretas de versiones de `tensix-runner` (2026-12-19) y `tensix-kernels` (2026-12-17, `FABRIC_1D_RING`).
- Marcas registradas: Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.; el proyecto es independiente y no está afiliado, avalado ni patrocinado por Tenstorrent Inc.
- Precisión: la cuantización BFP4 introduce una pérdida de calidad medida en KL = 0,05013 sobre el conjunto de evaluación; la calidad de tareas concretas (razonamiento, código, matemáticas) no está evaluada en la información disponible.
- Contexto largo: la tan larga ventana de contexto se anuncia en el nombre y el modelo base, pero no se ha publicado una medición del rendimiento a longitudes superiores a 4.096 tokens en las pruebas de la model card.
- Advertencia de recuento: la propia información de Hugging Face indica que el recuento de parámetros no está verificado; no se deben inferir tamaños de pesos o VRAM a partir de él.
- Advertencia de calidad de la model card: el prompt "Slowstart for humans" recomienda que un agente de programación ejecute el modelo; conviene revisar las instrucciones antes de ejecutarlas en un entorno de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio `oTensix`: https://github.com/XylolabsInc/oTensix
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-tenstorrent-tensix/
- Tabla completa de benchmarks: BENCHMARKS.md en el repositorio de Hugging Face del modelo (enlace relativo a la model card)
- Licencia del modelo base: LICENSE en el repositorio de Hugging Face (archivo Apache 2.0)
- Cambios respecto al modelo base: NOTICE en el repositorio de Hugging Face
