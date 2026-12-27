# zoloziak/Qwen4-35B-A3B-DavidAU-Deckard-mlx-m2pro32

## Resumen

Qwen4-35B-A3B-DavidAU-Deckard-mlx-m2pro32 es una cuantización MLX especializada del modelo DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x, publicada por el usuario zoloziak. Se trata de un modelo de mezcla de expertos (MoE) de 35 000 millones de parámetros totales y aproximadamente 3 000 millones activos, con 256 expertos por capa, embedding de n-gramas y cabeza MTP (multi-token prediction), afinado en una variante sin censura del modelo base Qwen4.

La relevancia de esta publicación no está en el modelo base en sí, sino en la receta de cuantización no uniforme: asigna más bits a los tensores sensibles (atención, router, embeddings, experto compartido y cabeza MTP en 8 bits) y menos a los expertos dispersos (4-5 bits), con el objetivo de caber en los 32 GB de memoria unificada de un Apple M2 Pro sin degradar la calidad. El resultado declarado es de unos 35,3 GB y una media de 5,17 bits por peso.

El repositorio se publicó el 27 de diciembre de 2026, con licencia Apache 2.0 y formato safetensors para la librería MLX. El propio autor indica que la evaluación local está pendiente y que no se han medido benchmarks todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con 256 expertos por capa, embedding de n-gramas y cabeza MTP (según model card del autor) |
| Parametros totales | 35B (denominación del modelo base; no verificado) |
| Parametros activos | ~3B (según model card del autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX cuantizado; esquema mixto de 4, 5 y 8 bits con group size variable (32, 64, 128) y torre de visión en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

Distribución por clase de tensor declarada por el autor:

| Clase de tensor | Bits | Group size |
|---|---|---|
| Expert `gate_proj` / `up_proj` (`switch_mlp`) | 4 | 64 |
| Expert `down_proj` (`switch_mlp`) | 5 | 64 |
| Shards de embedding de n-gramas | 4 | 32 |
| Experto compartido | 8 | 128 |
| Cabeza MTP, router, atención, embeddings, `lm_head` | 8 | 64 |
| Torre de visión | BF16 sin cuantizar | — |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B totales y ~3B activos con 256 expertos por capa que se activan 8 a la vez, embedding de n-gramas y cabeza MTP para predicción multi-token. La edición de DavidAU ("Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x") es una variante sin censura de esa arquitectura. Los detalles del proceso de entrenamiento del base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La innovación técnica de esta publicación es exclusivamente la receta de cuantización: en lugar de aplicar 4 bits uniformes, el autor dirige el presupuesto de bits hacia los tensores que más afectan a la calidad y lo reduce en los expertos dispersos, cuya activación parcial tolera menor precisión. La receta se documenta en el archivo `recipe-m2pro32.json` y las sobrescrituras por tensor en `config.json`. El proceso se realizó y verificó en un MacBook Pro con M2 Pro de 32 GB.

## Capacidades

- Generación de texto en inglés y, presumiblemente, en los idiomas del base Qwen (no se declaran idiomas soportados; el autor menciona una evaluación de eslovaco pendiente).
- Razonamiento y soporte de agentes: el autor indica que las tareas de agente están pendientes de evaluación.
- Capacidad de visión: la receta incluye una torre de visión cuantizada en BF16, lo que sugiere soporte multimodal heredado del base (no confirmado en uso).
- Formato de tool-calling: el autor menciona una evaluación pendiente del formato de llamada a herramientas, sin resultados publicados.
- Variante sin censura (uncensored), orientada a reducir los rechazos del modelo afinado.
- Predicción multi-token (cabeza MTP) para acelerar la decodificación según la arquitectura del base.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo está dimensionado para caber en los 32 GB unificados de un M2 Pro, con los expertos en frío paginando desde SSD en lugar de saturar la RAM; es el caso de uso principal y la razón de existir de esta receta.
- Experimentos de cuantización no uniforme: sirve como caso de estudio reproducible para ingenieros que quieran validar si una asignación de bits por sensibilidad (8 bits en atención/router/embeddings, 4-5 en expertos) supera a una cuantización uniforme en modelos MoE.
- Evaluación comparativa de variantes "uncensored": el autor lo incluye en un "torneo local" que compara ediciones uncensored de Qwen4; útil para investigadores que midan rechazos, calidad y fidelidad entre variantes.
- Prototipado de agentes en local: con soporte de tool-calling heredado del base (aunque sin evaluar), podría usarse para desarrollar prototipos de agentes sin depender de la nube, siempre que se asuma la falta de validación.
- Generación de texto con contexto conversacional: la arquitectura MoE permite una inferencia relativamente ligera (~3B activos) para un modelo de 35B, útil en chats locales en macOS.
- Multimodalidad local: si la torre de visión funciona en `mlx-vlm`, permitiría tareas de descripción de imágenes o VQA ejecutadas íntegramente en Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la evaluación local (tareas de agente, calibración, eslovaco, formato de tool-call, tok/s, paging en SSD) está pendiente y que no reclama cifras hasta medirlas.

## Requisitos de hardware

- VRAM/memoria unificada: ~35,3 GB de pesos (5,17 bits por peso de media) según el autor, con un working set dimensionado para 32 GB de memoria unificada y paginación de expertos en frío desde SSD.
- GPU/equipo recomendado: Apple M2 Pro con 32 GB de memoria unificada es el objetivo declarado. Con un consumo de ~35 GB de pesos, no cabe en consumer GPU convencionales de 24 GB (RTX 4090, RX 7900 XTX); requeriría GPUs de 48 GB o superiores (A100 80GB, H100, RTX A6000) si se portara fuera de MLX, algo no soportado directamente por este formato.
- ¿Cabe en consumer GPU? No en la categoría habitual de 16-24 GB; sí en Apple Silicon de 32 GB o más.
- Opciones de despliegue: MLX con `mlx-vlm` >= 0.8.6 (incluye el código del modelo `qwen4_moe`), mediante `python -m mlx_vlm.generate`. No se ofrecen formatos GGUF/llama.cpp ni servidores como vLLM o TGI para este repositorio.
- Latencia y throughput: no disponibles; el autor indica que medirá tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado de benchmarks | Licencia | Formato |
|---|---|---|---|---|---|
| Este (Qwen4-35B-A3B-Deckard MLX m2pro32) | 35B totales / ~3B activos | no disponible | Pendiente (sin datos) | Apache 2.0 | MLX safetensors, 4/5/8 bits |
| DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x | 35B totales / ~3B activos | no disponible | No disponible en esta ficha | Apache 2.0 (según este repo) | No disponible |
| Referencia Qwen4-35B-A3B original | 35B totales / ~3B activos | no disponible | No disponible en esta ficha | No disponible en esta ficha | No disponible |

No se dispone en la información proporcionada de datos de contexto, benchmarks ni recetas de cuantización de los modelos comparables.

## Limitaciones y advertencias

- Evaluación pendiente: no hay benchmarks, mediciones de tok/s ni validación de tareas de agente, tool-calling o multilingüismo. Cualquier uso en producción es especulativo.
- Tamaño superior a 32 GB de memoria unificada: los 35,3 GB de pesos no caben íntegros en 32 GB, por lo que depende de la paginación de expertos desde SSD; el rendimiento real puede degradarse y dependerá de la velocidad del almacenamiento.
- Exclusivo MLX/Apple Silicon: requiere `mlx-vlm` >= 0.8.6 y no es portable a vLLM, llama.cpp u otros entornos sin reconversión.
- Modelo "uncensored": la edición del base elimina matices de seguridad; puede generar contenido no apto o dañino sin rechazarlo, por lo que no se recomienda en aplicaciones orientadas al público sin filtros externos.
- Idioma: no se declaran idiomas soportados y la evaluación del eslovaco está pendiente; la calidad en castellano no está verificada.
- Licencia Apache 2.0: heredada del base según el autor, pero no se verifica la cadena de procedencia del modelo afinado (DavidAU) en la información disponible.
- Riesgo de alucinación: no evaluado; al ser un modelo sin censura y sin benchmarks publicados, no hay evidencia de su comportamiento en fidelidad.
- Repositorio con un único descargador y cero "likes": escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/zoloziak/Qwen4-35B-A3B-DavidAU-Deckard-mlx-m2pro32
- Modelo base: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
