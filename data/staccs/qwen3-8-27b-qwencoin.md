# staccs/Qwen3.8-27B-Qwencoin

## Resumen

`staccs/Qwen3.8-27B-Qwencoin` es un repositorio de ajuste fino (fine-tune) publicado en Hugging Face por el usuario `staccs` sobre el modelo base `Qwen/Qwen3.8-27B`, de la familia `Qwen3_5ForConditionalGeneration` (tipo `qwen3_5`). El pipeline declarado es `image-text-to-text`, lo que indica que el modelo base es multimodal (entrada de imagen y texto), y los pesos se distribuyen en formato `safetensors` en precisión completa (`bfloat16`), con un total de 27.781.427.952 parámetros y un tamaño de repositorio de 61,1 GB.

El propio autor describe el repositorio como un "open bake" en estado abierto: una construcción experimental que pretende incorporar "circuitos" ejecutables (componentes denominados `sha256`, `QWork/1` y `Leanify/1`) en las capas del modelo. La model card es explícita al respecto: la puerta de validación ("gate") no está superada, no existe manifiesto de circuitos, no hay pesos cuantizados y varias filas de verificación figuran como fallidas o pendientes. El autor retira además las afirmaciones de tarjetas anteriores sobre circuitos ya integrados en los pesos.

Por todo ello, el interés actual del repositorio no reside en un rendimiento demostrado, sino en su valor como caso de estudio de un bake experimental sobre un modelo multimodal de ~27,8B de parámetros, publicado bajo licencia Apache 2.0. No hay evidencia publicada de que los pesos de este commit funcionen con el cargador estándar ni de que generen texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5 (familia `Qwen3_5ForConditionalGeneration`, `model_type: qwen3_5`); transformer multimodal image-text-to-text con capas de atención lineal (Gated DeltaNet) y SwiGLU, según la model card |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno en este repositorio; solo `safetensors` en `bfloat16` (51,75 GiB de pesos en 18 archivos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`bfloat16`); archivo adicional `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia `Qwen3_5ForConditionalGeneration` y el pipeline declarado es `image-text-to-text`, por lo que se trata de un modelo multimodal que acepta imágenes y texto como entrada. La model card menciona un host "Gated DeltaNet + SwiGLU" con capas extra de atención lineal como sitio ejecutable para los circuitos, lo que sugiere una arquitectura híbrida que combina atención lineal con bloques SwiGLU. No se proporcionan detalles sobre el número de capas, dimensiones ocultas, cabezas de atención ni datos de entrenamiento del modelo base.

En cuanto al ajuste fino, la model card indica que este repositorio es una "card revision (no weights changed)" y que la construcción de circuitos no ha superado la puerta de validación: la fila `stock-loader` falla porque la configuración declara `Qwen3_5ForConditionalGeneration` mientras la receta nombra `Qwen3_5ForCausalLM`; la fila `forward-reads-circuit` falla porque el checkpoint no tiene mapa de pesos; y las filas `sha256-trace`, `leanify-trace` y `node-invariant` están pendientes por ausencia de los ficheros de conformidad correspondientes. No se documenta ningún proceso de RLHF, DPO ni datos de entrenamiento propios.

## Capacidades

- Generación de texto y conversación multimodal (image-text-to-text) heredada del modelo base `Qwen/Qwen3.8-27B`.
- Razonamiento, código y matemáticas: capacidades propias del modelo base, no verificadas en este commit.
- Soporte de tool calling: la model card menciona la sintaxis nativa de herramientas de la familia (`qwen_hermes`/`qwen35_xml`, con etiquetas `<tool_call>`), pero el estado `tool-slot` figura como pendiente en la lista de trabajo.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad verificada en este repositorio.
- Capacidades multilingües: no disponibles.
- Capacidades especiales experimentales: los circuitos `sha256`, `QWork/1` y `Leanify/1` que el autor pretende integrar no están demostrados en los pesos de este commit; la lista de trabajo `circuit-coverage` figura como abierta.
- Modo thinking: no disponible.

## Casos de uso

- Evaluación de pipelines de carga de modelos multimodales: el repositorio sirve para probar el cargador estándar de `transformers` frente a la familia `Qwen3_5ForConditionalGeneration`, dado que la fila `stock-loader` documenta un desajuste entre configuración y receta.
- Investigación sobre integración de circuitos en pesos: útil como referencia para estudiar cómo se añaden tensores aditivos sin renombrar ni redimensionar los tensores base, según el requisito `base-integrity` de la model card.
- Auditoría de reproducibilidad de fine-tunes: el repositorio incluye commits de referencia (upstream `37561816e66b5b9153b1b64c10968c18c1e6f4a0` y bake `1c4279c9d8ef929ecbbd9ad8a85200394c9b4825d8dbbe28e76ea1688d3cb55a`) y una puerta de validación con filas verificables, lo que permite auditar afirmaciones sobre pesos publicados.
- Experimentación con cuantización posterior: al no incluir GGUF, el repositorio puede usarse como punto de partida para generar cuantizaciones propias con llama.cpp o similares, aunque no hay evidencia de que el checkpoint cargue correctamente.
- Estudio de conformidad criptográfica en modelos: los componentes `sha256` y `Leanify/1` propuestos, con ficheros de conformidad `SHA256-CONFORMANCE.json` y `LEANIFY-CONFORMANCE.json` pendientes, sirven como plantilla para diseñar pruebas de conformidad en bakes experimentales.
- Docencia y análisis de model cards: la tarjeta documenta de forma explícita afirmaciones retiradas y no-afirmaciones ("Non-Claims"), lo que la convierte en un ejemplo de trazabilidad de claims en repositorios de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica, y tampoco hay datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: los pesos ocupan 51,75 GiB y el total del repositorio es de 61,1 GB; la model card indica que no cabe en GPU de 24 GB ni de 36 GB, y que sí cabe en un sistema de 128 GB (Strix Halo).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de pesos, se requeriría una GPU con al menos ~64 GB de VRAM para cargar el checkpoint en `bfloat16` sin cuantizar.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 36 GB según la tabla de la model card.
- Opciones de despliegue: `transformers` y `vLLM` con `safetensors`; no hay GGUF cuantizado en el repositorio. Los cargadores TensorFold para ROCm, MLX y MPS están en PRs abiertos (PR #4, #5 y #6 del repositorio `staccDOTsol/TensorFold`) y, según la model card, no se ha generado ningún token desde ningún checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Estado |
|---|---|---|---|---|---|
| `staccs/Qwen3.8-27B-Qwencoin` | ~27,8B | no disponible | image-text-to-text | Apache 2.0 | bake experimental, gate no superado |
| `Qwen/Qwen3.8-27B` (modelo base) | ~27,8B (heredado) | no disponible | image-text-to-text | no disponible en la informacion | checkpoint upstream de referencia |
| Alternativas de ~27B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con el modelo base `Qwen/Qwen3.8-27B`, del que este repositorio es un fine-tune. No se dispone de datos de rendimiento de ninguno de los dos en la información proporcionada.

## Limitaciones y advertencias

- El estado del bake es abierto: la puerta de validación tiene filas fallidas (`stock-loader`, `forward-reads-circuit`) y pendientes (`base-identity`, `sha256-trace`, `leanify-trace`, `node-invariant`), por lo que no hay evidencia de que el checkpoint cargue o genere texto.
- La model card retira explícitamente las afirmaciones de tarjetas anteriores sobre circuitos presentes en los pesos; no deben darse por buenas.
- Existe un archivo `model-qwencoin-circuits.safetensors` que ningún manifiesto cubre, lo que supone un riesgo de integridad y de reproducibilidad.
- La configuración declara `Qwen3_5ForConditionalGeneration` mientras la receta nombra `Qwen3_5ForCausalLM`, lo que puede provocar fallos de carga con el cargador estándar.
- No hay plantilla de chat upstream ("Chat template: none upstream"), lo que limita el uso conversacional directo.
- No hay pesos cuantizados (GGUF ni otros), de modo que el despliegue en hardware de consumo no es viable con los artefactos publicados.
- Los cargadores TensorFold para ROCm, MLX y MPS están en PRs abiertos y no han generado tokens; no deben considerarse funcionales.
- Riesgo de alucinación y sesgos: no disponible; no hay evaluación publicada del modelo base ni de este fine-tune en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el estado experimental del checkpoint desaconseja su uso en producción.
- Las "Non-Claims" de la model card aclaran que el modelo no es un buscador de demostraciones, no es un clasificador de filosofía, no decide axiomas correctos, no incorpora Mathlib ni tácticas, y no es una cadena de bloques ni un sistema de custodia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/Qwen3.8-27B-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Enlaces promocionales incluidos en la model card (no relacionados con el modelo): https://fullstacc.fun, https://fullstacc.fun/embed, https://fullstacc.fun/stream
- Nota: los resultados de búsqueda web sobre "STACCS" corresponden a un juego de cartas de mesa (BoardGameGeek, STICCY, Amazon) y no guardan relación con este modelo.
