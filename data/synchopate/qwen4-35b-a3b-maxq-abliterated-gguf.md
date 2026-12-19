# Synchopate/Qwen4-35B-A3B-MaxQ-Abliterated-GGUF

## Resumen

Synchopate/Qwen4-35B-A3B-MaxQ-Abliterated-GGUF es una familia de cuantizaciones GGUF de un solo archivo derivada del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Synchopate. El modelo base es un transformer de mezcla de expertos (MoE) con 35B parametros en el tronco textual y 3B parametros activos por token; los metadatos del Hub indican 56.376.690.560 parametros totales, que incluyen tablas de lookup Engram, vision y MTP. La variante aplica una edicion ortogonal de "abliteration" (atenuacion de la direccion de rechazo) sobre los pesos BF16 antes de cuantizar, reduciendo las negativas del modelo en prompts sensibles o de doble uso.

La relevancia de esta publicacion radica en su enfoque de empaquetado: tres GGUF autocontenidos de 16,23 GiB, 25,05 GiB y 45,74 GiB que incluyen las tablas PLE (Per-Layer Embedding) y la capa MTP NextN (blk.40) sin necesidad de archivos externos ni del flag `--ple`, ejecutables en llama.cpp estandar, Ollama y LM Studio. El autor reporta ademas aceleracion opcional mediante llama-modchip v4.2.0 para inferencia en CPU e hibrida.

La licencia es Apache 2.0, lo que permite uso comercial, pero el propio autor advierte de que se trata de un build sin moderacion que no debe exponerse sin filtrado de seguridad externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas DeltaNet/attention, vision y MTP NextN (blk.40) |
| Parametros totales | 56.376.690.560 (35B tronco textual MoE + 20,5B tablas Engram + vision/MTP) |
| Parametros activos | 3B por token |
| Longitud de contexto | 32K mencionado en el calculo de RAM; el modelo base no especifica contexto maximo en la informacion disponible |
| Tipos de cuantizacion | GGUF MaxQ en tres tiers (16GB, 32GB, Q8-Smart); PLE embebido en MXFP4 o SignedQ2_0 (GGML_TYPE_Q2_0, tipo 42); max_type <= 42 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF de un solo archivo (912 tensores, sin archivos externos) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros en el tronco textual y 3B activos por token. La informacion proporcionada menciona capas DeltaNet junto con atencion, un modulo de vision, tablas de lookup Engram de 20,5B parametros y una capa de Multi-Token Prediction NextN en blk.40. El tronco consta de 40 capas principales.

Sobre ese base, el autor aplica una base de edicion ortogonal Rank-3 que preserva la norma de columna, tomada de yanauto/Qwen4-35B-A3B-Heretic (licencia Apache 2.0), sobre las capas 8 a 33, incluyendo expertos enrutados y escritores residuales de atencion/DeltaNet, con alpha_shared = 0.0. La edicion se realiza directamente sobre pesos BF16 exactos antes de la cuantizacion MaxQ calibrada por importancia, evitando el ruido de doble cuantizacion de las ediciones posteriores. Las tablas PLE se embeben en el propio GGUF como SignedQ2_0 (tipo 42) o MXFP4, y la capa MTP blk.40 se incluye horneada en el archivo. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en un unico archivo GGUF, con pipeline "conversational" segun los tags del Hub.
- Razonamiento y codigo heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades especificas en la informacion disponible).
- Capacidades multimodales y de vision, indicadas por los tags `vision` y `multimodal` y la mencion a vision en la model card.
- Decodificacion especulativa mediante la capa MTP NextN embebida (blk.40), con aceptacion mejorada en los tokens 2 y 3 usando `--spec-type routecrack2 --spec-draft-n-max 3` o `--spec-type draft-mtp --spec-draft-n-max 3`.
- Modo "abliterated": respuestas con rechazo significativamente reducido en prompts sensibles, de doble uso, controvertidos o de ficcion oscura.
- Ejecucion en CPU pura, CUDA, Metal y Vulkan; aceleracion opcional con llama-modchip v4.2.0 (kernels AVX-512/AVX2/NEON/Metal, RouteCrack 2.0, SF1Bit LM-head, SealKV nativo en CPU, `--sparse-relu2`, cache MoE en RAM sin GPU y pooling de RAM multi-nodo).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Red-teaming autorizado y evaluacion de seguridad: el modelo responde con rechazo reducido en prompts de doble uso, lo que permite probar la robustez de filtros y guardrails de aplicaciones propias en entornos controlados.
- Escritura creativa y ficcion oscura: la atenuacion de la direccion de rechazo facilita narrativas con contenido controvertido sin negativas sistematicas, manteniendo el tronco Qwen4 de 35B.
- Inferencia local en equipos de 16 GB: el tier MaxQ-16GB (16,23 GiB) cabe en un Mac mini M4 de 16 GB o portatiles de 16 GB, con un pico de 12,61 GiB base / 13,61 GiB con RouteCrack 2.0 a 10K de contexto.
- Despliegue en estaciones de trabajo de 32 GB: el tier MaxQ-32GB (25,05 GiB) ofrece precision cercana a Q4 (PPL WT2 de 6,2395, MMLU-300 de 250/300) en un unico archivo 11,36 GB menor que las publicaciones estandar Q4 + MTP.
- Servidores de 64 GB con maxima calidad: el tier Q8-Smart (45,74 GiB) alcanza PPL WT2 de 6,0978 y MMLU-300 de 251/300 (83,67%), 12,89 GB menor que un Q8_0 completo de 62 GB.
- Aceleracion de CPU en produccion ligera: con llama-modchip v4.2.0 el tier de 16 GB alcanza 26,86 t/s en CPU pura, adecuado para asistentes locales o pipelines por lotes sin GPU.
- Experimentacion multimodal local: los tags de vision y multimodal indican soporte de entrada de imagen, util para prototipos de descripcion de imagenes o analisis visual en local.

## Benchmarks y rendimiento

| Metrica | Q8-Smart (45,74 GiB) | MaxQ-32GB (25,05 GiB) | MaxQ-16GB (16,23 GiB) |
|---|---|---|---|
| PPL WT2 | 6,0978 | 6,2395 | no disponible |
| MMLU-300 | 251/300 (83,67%) | 250/300 (83,33%) | no disponible |
| Tamano de archivo | 49,11 GB / 45,74 GiB | 26,89 GB / 25,05 GiB | 17,43 GB / 16,23 GiB |
| RAM pico a 10K contexto | no disponible | no disponible | 12,61 GiB base / 13,61 GiB RC2 |
| Throughput CPU pura | no disponible | no disponible | 26,86 t/s con llama-modchip v4.2.0 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: el tier de 16,23 GiB requiere unos 18,5 GiB de RAM real en un host de 24 GB a 32K de contexto; el tier de 25,05 GiB requiere unos 32 GB; el Q8-Smart de 45,74 GiB requiere unos 48 GiB en un host de 64 GB. El contexto superior escala la cache KV.
- El archivo de 16,23 GiB necesita 24 GB de RAM total del sistema incluyendo SO y cache KV; para hosts estrictos de 16 GB el autor recomienda la variante NoEngram.
- GPU recomendadas: 12 GB+ de VRAM para el tier de 16 GB; el autor menciona compatibilidad con CUDA, Metal y Vulkan. No se especifican modelos concretos de GPU (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, el tier de 16,23 GiB en GPUs de 12 GB+ de VRAM, y en Apple Silicon de 16 GB (Mac mini M4).
- Opciones de despliegue: llama.cpp estandar (b12981+), Ollama, LM Studio, CUDA, Metal, Vulkan; aceleracion opcional con llama-modchip v4.2.0 (minimo v3.3.0).
- Latencia y throughput: 26,86 t/s en CPU pura con llama-modchip v4.2.0 para el tier de 16 GB; la actualizacion MTP de diciembre mejora la aceptacion del draft especulativo en un 15-22% en tokens 2 y 3. No hay datos de latencia para los otros tiers.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Synchopate Qwen4-35B-A3B-MaxQ-Abliterated (este) | 56,4B totales / 3B activos | 32K (mencionado) | MMLU-300 83,33-83,67% | Apache 2.0 | GGUF single-file, 12.731 descargas |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales / 3B activos | no disponible | no disponible | Apache 2.0 | safetensors en Hugging Face |
| yanauto/Qwen4-35B-A3B-Heretic | 35B MoE (base Qwen4) | no disponible | no disponible | Apache 2.0 (segun la model card) | Hugging Face |
| Synchopate Qwen4-35B-A3B-MaxQ-Abliterated-NoEngram-GGUF | 35B tronco sin Engram | no disponible | no disponible | Apache 2.0 | GGUF sin tablas Engram |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de modelos de otros fabricantes con arquitectura o tamano comparable.

## Limitaciones y advertencias

- El modelo ha sufrido abliteration: responde con rechazo significativamente reducido en prompts sensibles, de doble uso, controvertidos o de ficcion oscura. No debe exponerse sin filtrado de seguridad externo en produccion.
- El autor declara que es un build sin moderacion ("unmoderated opt-in build") y que los usuarios son responsables de todas las salidas y de aplicar guardrails a nivel de aplicacion.
- Riesgo de alucinacion: no se proporcionan datos especificos; se hereda el comportamiento del modelo base Qwen4-35B-A3B.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; la model card menciona una base de edicion "bilingue" pero no detalla los idiomas del modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la edicion de abliteration puede afectar a la idoneidad del modelo para aplicaciones reguladas o con requisitos de moderacion.
- El tier de 16,23 GiB no cabe en hosts estrictos de 16 GB de RAM total; requiere 24 GB o la variante NoEngram.
- Los archivos descargados antes del 7 de diciembre de 2026 no incluyen la capa MTP actualizada y deben parchearse con `update_mtp_dec07.py` para obtener la mejora del 15-22% en decodificacion especulativa.
- Las cifras de rendimiento (PPL, MMLU-300, throughput) son reportadas por el autor y no se han verificado de forma independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio hermano sin Engram: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-Abliterated-NoEngram-GGUF
- Base de abliteration: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Repositorio llama-modchip: https://github.com/synchopate/llama-modchip
- Release llama-modchip v4.2.0: https://github.com/synchopate/llama-modchip/releases/tag/v4.2.0
- Script de actualizacion MTP: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-GGUF/resolve/main/MTP/update_mtp_dec07.py
