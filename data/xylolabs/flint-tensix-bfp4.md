# Xylolabs/flint-Tensix-BFP4

## Resumen

flint-Tensix-BFP4 es una versión cuantizada del modelo de lenguaje RecursiveSI/flint, publicada por Xylolabs y optimizada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). Con 39.785.287.456 parámetros totales, el modelo conserva la arquitectura y el comportamiento del modelo base, pero sustituye los pesos de atención, MLP y expertos por representaciones en coma flotante de bloque de 4 bits (bfloat4_b), manteniendo el resto de tensores en bf16.

La relevancia de esta ficha radica en que se trata de una de las pocas publicaciones que empaqueta un modelo de casi 40.000 millones de parámetros para el stack de software de Tenstorrent (tt-metal, ttnn y tt-forge), un ecosistema de NPUs alternativo a las GPU de NVIDIA. El repositorio incluye scripts de empaquetado y verificación (`pack_tensix.py`, `verify_grid.py`) que permiten validar la idoneidad del formato bfloat4_b antes de desplegar el modelo en hardware Tensix.

El modelo se distribuye bajo licencia Apache 2.0, heredada del modelo base, y su tamaño empaquetado es de 23,299 GB en el directorio `bfp4/`, frente a los 79,57 GB del checkpoint BF16 de referencia. La ficha no dispone de información sobre idiomas soportados ni sobre resultados de benchmarks de tareas, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la arquitectura del modelo base RecursiveSI/flint); pesos de atención, MLP y expertos en bfloat4_b, resto en bf16 |
| Parametros totales | 39.785.287.456 |
| Parametros activos | no disponible (no se confirma si el modelo base es MoE; la model card menciona "routed/shared experts", lo que sugiere componentes tipo mezcla de expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (block floating point de 4 bits) en atención, MLP y expertos enrutados/compartidos; bf16 en el resto; referencia Q4_K_M para llama.cpp |
| Idiomas soportados | no disponible (la evaluación KL usa texto en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (directorio `bfp4/`), con índice `model.safetensors.index.json` y metadatos de cuantización en `quant4.json` |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (PTQ) del checkpoint RecursiveSI/flint, no un modelo entrenado desde cero. La técnica empleada es GPTQ con representación block floating point de 4 bits (bfloat4_b), aplicada selectivamente a las matrices de atención, a las capas MLP y a los expertos enrutados y compartidos. El resto de tensores permanece en bf16. El repositorio incluye un archivo `quant4.json` que describe por capa y por módulo el formato aplicado (`bfp4` o `bfp8`), lo que permite reconstruir la asignación exacta de precisión.

La validación de la cuantización se realiza mediante divergencia KL frente al checkpoint BF16 de referencia, medida sobre 16.320 posiciones de texto en inglés (WikiText-2 test) y coreano (Wikipedia en coreano), tanto en texto plano como aplicando la plantilla de chat. El resultado es una KL media de 0,374 para bfp4, frente a 0,3039 de la referencia Q4_K_M de llama.cpp. El criterio de aceptación fijado por el autor es que la KL media no supere 1,5 veces la de Q4_K_M. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, ya que estos detalles pertenecen al modelo base y no se reproducen en esta model card.

## Capacidades

- Generación de texto autoregresiva, con plantilla de chat integrada y soporte de `apply_chat_template` en Transformers.
- Ejecución nativa sobre NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante ttnn, con conversión directa de tensores a `ttnn.bfloat4_b` y layout TILE.
- Compatibilidad con el ecosistema Transformers 5.22.2 o superior para inferencia en GPU/CPU convencional usando los pesos cuantizados.
- Soporte de empaquetado y verificación en hardware Tensix mediante los scripts `pack_tensix.py` y `verify_grid.py`, incluyendo round-trip de valores empaquetados con la opción `--device`.
- Capacidades multilingües: no confirmadas oficialmente; la evaluación KL cubre inglés y coreano, lo que sugiere cierto soporte para ambos idiomas, pero no se documenta la lista completa.
- Tool calling, function calling, razonamiento multi-paso, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el modelo está pensado para ejecutarse en NPUs Wormhole o Blackhole, lo que permite aprovechar aceleradores alternativos a las GPU NVIDIA en entornos con restricciones de suministro o de coste energético.
- Sustitución de checkpoints BF16 en servidores Tensix: al reducir el peso de 79,57 GB a 23,299 GB, se libera memoria DRAM del acelerador y se pueden mantener más instancias o contextos más largos en el mismo hardware.
- Validación de pipelines de cuantización: los scripts `pack_tensix.py` y `verify_grid.py` permiten verificar que los pesos empaquetados en bfloat4_b se reconstruyen correctamente antes de pasar a producción.
- Investigación en cuantización de bloques: el par de métricas KL (0,374 frente a 0,3039 de Q4_K_M) sirve como referencia para estudiar el impacto de bfloat4_b en modelos de ~40.000 millones de parámetros.
- Generación de texto en inglés y coreano: la evaluación KL sobre WikiText-2 y Wikipedia en coreano indica que el modelo es utilizable en tareas de generación en ambos idiomas, aunque no se documentan métricas de calidad por tarea.
- Integración en flujos de Transformers: al cargarse con `AutoModelForCausalLM` y `dtype="bfloat16"`, puede incorporarse a pipelines existentes de generación de texto sin reescribir el código de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta métricas de fidelidad de cuantización:

| Metrica | bfp4 | Q4_K_M (referencia) | BF16 (referencia) |
|---|---|---|---|
| Tamano empaquetado (GB) | 23,299 | 24,167 | 79,57 |
| KL media a BF16 | 0,374 | 0,3039 | 0 |
| Cobertura de evaluacion KL | 16.320 posiciones (WikiText-2 test + Wikipedia coreano, plano y chat) | misma | misma |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el checkpoint empaquetado ocupa 23,299 GB, por lo que en GPU se requiere al menos esa cantidad más overhead de activaciones y caché KV.
- GPU recomendadas: no especificadas por el autor. Por tamaño, un checkpoint de ~23 GB en bf16/bfloat4_b encaja en GPUs con 24 GB o más (RTX 4090, A6000, L40S, A100 40/80 GB, H100).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) de forma ajustada, siempre que el runtime no duplique pesos durante la carga.
- Hardware objetivo principal: NPUs Tenstorrent Tensix Wormhole y Blackhole, con el stack tt-metal/ttnn.
- Opciones de despliegue: Transformers 5.22.2 o superior (GPU/CPU), ttnn para Tensix, y llama.cpp únicamente como referencia de comparación Q4_K_M (no se distribuye un GGUF en este repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/flint-Tensix-BFP4 | 39,79 B | no disponible | bfloat4_b + bf16 | Apache 2.0 | Hugging Face (este repo) |
| RecursiveSI/flint (BF16) | 39,79 B | no disponible | bf16 | Apache 2.0 | Hugging Face (modelo base) |
| Q4_K_M de flint (llama.cpp) | 39,79 B | no disponible | Q4_K_M | Apache 2.0 | Referencia citada, no distribuida aqui |

No se dispone de información sobre modelos comparables de otros autores con el mismo tamaño y destino hardware, por lo que la comparativa se limita a las variantes del propio flint.

## Limitaciones y advertencias

- La cuantización bfloat4_b introduce una degradación medible: KL media de 0,374 frente a 0,3039 de Q4_K_M, es decir, un 23 % peor que la referencia de 4 bits de llama.cpp.
- El modelo está optimizado para Tensix; fuera de ese hardware se ejecuta en Transformers, pero no se garantiza que la representación bfloat4_b se aproveche de forma óptima.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones idiomáticas más allá de la cobertura de evaluación (inglés y coreano).
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el archivo `NOTICE` con los cambios respecto al modelo base.
- El repositorio fue renombrado el 2026-11-27 desde `flint-Tenstorrent-Tensix-BFP4`; enlaces antiguos pueden redirigir o fallar.
- No se distribuye un GGUF en este repositorio; la referencia Q4_K_M es solo una métrica de comparación.
- La model card no especifica longitud de contexto, idiomas oficiales ni resultados de tareas, lo que limita la evaluación de idoneidad para producción sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/flint-Tensix-BFP4
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia del modelo: https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix/blob/main/LICENSE
- Referencia BF16 del modelo base (commit): https://huggingface.co/RecursiveSI/flint/tree/2a247be0c0aec895ccb0ac7ca92229ec6df37288
