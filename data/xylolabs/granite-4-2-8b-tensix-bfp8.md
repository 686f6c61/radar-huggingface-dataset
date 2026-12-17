# Xylolabs/granite-4.2-8b-Tensix-BFP8

## Resumen

`Xylolabs/granite-4.2-8b-Tensix-BFP8` es una cuantización en bloque de punto flotante (block floating point) del modelo `ibm-granite/granite-4.2-8b` de IBM, publicada por Xylolabs y empaquetada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Blackhole y Wormhole). El objetivo no es otro que permitir ejecutar un modelo de 8.000 millones de parámetros en hardware de inferencia de bajo consumo (la NPU Blackhole p300c) con los pesos ya dispuestos en el formato de mosaicos (tiles) que consume la pila `tt-metal`/`ttnn`.

El repositorio incluye dos variantes: `bfp8-packed/` (atención y MLP en `bfloat8_b`, resto en bf16, 10,119 GB empaquetados, KL medio de 0,00487 frente a BF16) y `bfp4-packed/` (atención y MLP en `bfloat4_b`, 6,135 GB, KL medio de 0,13995). La variante BFP8 es la que da nombre al repo y la que mantiene una divergencia numérica mínima respecto al modelo original, a costa de un 65 % más de peso que la BFP4.

Es relevante ahora porque el ecosistema de cuantización para aceleradores no-GPU (Tenstorrent) está mucho menos maduro que el de CUDA, y este repo ofrece pesos listos para `tensix-runner` junto con métricas de fidelidad (KL) y de rendimiento medidas sobre Blackhole, lo que permite evaluar el compromiso precisión/velocidad sin re-cuantizar. El modelo base es un transformer denso de 8B con licencia Apache 2.0 y soporte para 12 idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `ibm-granite/granite-4.2-8b`); pesos empaquetados como mosaicos Tensix |
| Parámetros totales | 8B (según el nombre del modelo base; recuento no verificado en la información disponible) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Block floating point `bfloat8_b` (BFP8) y `bfloat4_b` (BFP4) en atención y MLP; resto en bf16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh (12 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Mosaicos Tensix empaquetados (`tensix_pack.json`, `quant4.json`); no safetensors estándar pese al tag de la librería |

## Arquitectura y entrenamiento

El modelo subyacente es `ibm-granite/granite-4.2-8b`, un transformer denso de aproximadamente 8.000 millones de parámetros desarrollado por IBM. Este repositorio no entrena el modelo: aplica una cuantización de punto flotante en bloque (BFP) con GPTQ, según indica el propio nombre del proyecto (`tensix-bfp-gptq`), sobre las capas de atención y MLP, dejando el resto de los tensores en bf16. Los pesos resultantes se almacenan como mosaicos Tensix, el formato nativo de la NPU, en lugar de tensores convencionales.

La cuantización BFP agrupa valores en bloques que comparten un exponente, lo que reduce el coste de almacenamiento y de cómputo en hardware que opera con formatos de bloque (`bfloat8_b`, `bfloat4_b`). El repositorio documenta la fidelidad mediante divergencia KL frente a BF16 sobre 16.216 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como aplicando la plantilla de chat: 0,00487 para BFP8 y 0,13995 para BFP4. No se detallan en la información disponible los datos de entrenamiento, el número de tokens, ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto en 12 idiomas (en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh).
- Razonamiento y generación de código heredados del modelo base Granite 4.2 (capacidades específicas del base no detalladas en la información disponible).
- Ejecución en NPU Tenstorrent Tensix mediante `tensix-runner` (versión `e4361257` o superior).
- Desempaquetado a BF16 mediante `tensix-bfp-gptq` para su uso fuera del formato Tensix.
- Compatibilidad con la plantilla de chat del modelo base (la KL se midió también con la plantilla aplicada).
- Decodificación trazada (traced decode) en Blackhole; MTP desactivado en las mediciones publicadas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia en NPU Tenstorrent Blackhole (TT-QuietBox 2): el modelo está empaquetado para ejecutarse directamente con `tensix-runner` sobre la NPU, con 4.080 tok/s de prefill (pp512) y 25,8 tok/s de decodificación (tg128) en la variante BFP8, lo que lo hace adecuado para despliegues en hardware de bajo consumo (70,1 W de potencia de decodificación).
- Prototipado de pipelines de cuantización BFP: el repositorio sirve como referencia reproducible para medir el impacto de `bfloat8_b` frente a `bfloat4_b` en un modelo de 8B, con métricas KL ya calculadas sobre dos idiomas y dos modos de evaluación.
- Servicio de generación de texto multilingüe en entornos con restricción de memoria: la variante BFP4 ocupa 6,135 GB empaquetados frente a 10,119 GB de BFP8, lo que permite encajar el modelo en configuraciones de memoria más ajustadas a cambio de una KL de 0,13995.
- Evaluación de fidelidad numérica en hardware no-GPU: los datos de KL y los scripts de `tensix-bfp-gptq` permiten a un equipo verificar si la cuantización es aceptable para su tarea antes de comprometerse con el despliegue.
- Investigación sobre formatos de bloque en aceleradores: el caso de uso técnico es estudiar cómo se comporta `bfloat8_b`/`bfloat4_b` en atención y MLP frente a cuantizaciones convencionales (INT8, INT4) en el mismo modelo base.
- Despliegue en borde o en entornos con presupuesto térmico limitado: los 67,1-70,1 W de potencia de decodificación medidos en Blackhole p300c lo sitúan en un rango apto para equipos con refrigeración pasiva o limitada.
- Conversión a BF16 para uso en GPU: mediante `python -m tensix_bfp.packed unpack` se obtiene una versión BF16 del modelo base, útil para validar resultados antes de portar la inferencia a la NPU.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2, p300c, batch 1, decodificación trazada sin MTP, `tensix-runner` `f46e7e1` sobre TT-NN 0.83.0):

| Variante | Prefill pp512 (tok/s) | Primer token, prompt de 512 tokens (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia de decodificación (W) | KL medio vs BF16 |
|---|---:|---:|---:|---:|---:|---:|
| BFP4 (`bfp4-packed/`) | 4.176 | 122,6 | 31,8 | 29,2 | 67,1 | 0,13995 |
| BFP8 (`bfp8-packed/`) | 4.080 | 125,5 | 25,8 | 26,1 | 70,1 | 0,00487 |

Tamaño empaquetado: 6,135 GB (BFP4) y 10,119 GB (BFP8). La KL se calcula sobre 16.216 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat. La decodificación greedy de 32 tokens coincide con `transformers`.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Blackhole (mediciones sobre p300c / TT-QuietBox 2) y, por los tags del repositorio, también la pila Tensix/Wormhole.
- VRAM: no aplica; el modelo se ejecuta en memoria de la NPU Tensix. El tamaño empaquetado es de 10,119 GB (BFP8) y 6,135 GB (BFP4), y el repositorio completo ocupa 14,6 GB.
- GPU recomendadas: no disponible; no hay datos de ejecución en GPU en la información proporcionada (sería necesario desempacar a BF16 para usar CUDA).
- Cabe en GPU de consumo: no disponible; el formato de pesos Tensix no es directamente cargable en GPU.
- Opciones de despliegue: `tensix-runner` (versión `e4361257` o superior) para ejecución en NPU; `tensix-bfp-gptq` para desempaquetar a BF16. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer token en 125,5 ms (BFP8) y 122,6 ms (BFP4) con prompt de 512 tokens; decodificación de 25,8 tok/s (BFP8) y 31,8 tok/s (BFP4) a batch 1; a profundidad de contexto 4096, 26,1 tok/s (BFP8) y 29,2 tok/s (BFP4).
- Potencia: 70,1 W (BFP8) y 67,1 W (BFP4) durante la decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/granite-4.2-8b-Tensix-BFP8` (BFP8) | ~8B | No disponible | Mosaicos Tensix, 10,119 GB; NPU Tenstorrent | Apache 2.0 | Hugging Face, 113 descargas |
| `Xylolabs/granite-4.2-8b-Tensix-BFP4` | ~8B | No disponible | Mosaicos Tensix, 6,135 GB; NPU Tenstorrent | Apache 2.0 | Mismo repositorio |
| `ibm-granite/granite-4.2-8b` (base) | ~8B | No disponible | BF16 estándar; GPU/CPU | Apache 2.0 | Hugging Face (modelo base) |

La comparación con alternativas de otros fabricantes (Llama 3.1 8B, Qwen 2.5 7B, Mistral 7B) no está disponible en la información proporcionada, ya que no se han publicado resultados de benchmarks de calidad que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- La variante BFP4 presenta una divergencia KL de 0,13995 frente a BF16, unas 28 veces mayor que la de BFP8 (0,00487); para tareas sensibles a la precisión numérica, BFP4 puede degradar la calidad de forma apreciable.
- Los pesos están en formato de mosaicos Tensix y no son cargables directamente por `transformers` pese al tag de la librería; es necesario `tensix-runner` o desempaquetar a BF16.
- Requiere `tensix-runner` `e4361257` o superior; versiones anteriores no son compatibles.
- El modelo está orientado exclusivamente a NPU Tenstorrent; no hay soporte documentado para GPU, CPU ni otros aceleradores en este repositorio.
- Las mediciones de rendimiento son de batch 1 y decodificación trazada con MTP desactivado; el throughput en batch mayor o con MTP no está documentado.
- La KL se evaluó solo sobre inglés y coreano (16.216 posiciones); no hay datos de fidelidad para el resto de los idiomas soportados (español, alemán, francés, japonés, portugués, árabe, checo, italiano, neerlandés, chino).
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; deben asumirse los del modelo base `ibm-granite/granite-4.2-8b`.
- La longitud de contexto del modelo base no se detalla en la información disponible; la medición de decodificación a profundidad 4096 sugiere soporte de al menos 4.096 tokens, pero no se confirma el máximo.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse el `LICENSE` y el `NOTICE` con los cambios realizados.
- El recuento de parámetros no está verificado en la información proporcionada; el tamaño de 8B procede del nombre del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: `BENCHMARKS.md` (referenciado en la model card, sin URL directa en la información disponible)
