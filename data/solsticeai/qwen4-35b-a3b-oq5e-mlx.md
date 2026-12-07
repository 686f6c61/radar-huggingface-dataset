# SolsticeAI/Qwen4-35B-A3B-oQ5e-MLX

## Resumen

Qwen4-35B-A3B-oQ5e-MLX es una cuantizacion de 5 bits en formato MLX del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen y cuantizado por SolsticeAI. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con capacidades de vision y texto (pipeline image-text-to-text), pensado para ejecutarse sobre el stack MLX de Apple y sobre el backend CUDA de MLX.

La relevancia de esta ficha radica en que se trata de una cuantizacion mixta de precision (oQ5e) que preserva la cabeza MTP (multi-token prediction) del modelo base, algo poco habitual en cuantizaciones agresivas. El proceso de cuantizacion emplea tecnicas de imatrix ponderada, refit de escalas por minimos cuadrados y refinamiento de codigo mediante Hessiano, asignando bits segun la sensibilidad medida de cada capa.

El modelo base tiene 56.823.261.843 parametros totales segun los safetensors del repo, aunque la nomenclatura "35B-A3B" sugiere 35 mil millones de parametros totales con 3 mil millones activos por token (dato no confirmado en la informacion disponible). El repo ocupa 41,9 GB distribuidos en 9 shards y 3260 tensores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, etiqueta qwen4_moe; detalles completos no disponibles |
| Parametros totales | 56.823.261.843 (segun safetensors); la nomenclatura del modelo indica 35B-A3B |
| Parametros activos | 3B (inferido de la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ5e (5 bits, precision mixta oQ con imatrix ponderada, refit de escalas y refinamiento Hessiano); MTP preservado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 9 shards, 41,86 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con capacidades multimodales (procesamiento de imagen y texto), segun las etiquetas del repo (qwen4_moe, moe, multimodal, vision). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta version es el proceso de cuantizacion oQ5e de oMLX: asignacion de bits por sensibilidad medida de capa, redondeo ponderado por imatrix (128 muestras x 512 tokens, adaptativo hasta 1024), refit de escalas por minimos cuadrados ponderados y refinamiento de codigo mediante Hessiano. La tabla n-gram se cuantiza con su propia politica (minimo 4 bits) y se preserva la cabeza MTP (preserve_mtp). El build se realizo en Linux con NVIDIA usando el backend CUDA de MLX, con el kernel de refinamiento portado 1:1 a `mx.fast.cuda_kernel` y verificado byte a byte contra una implementacion de referencia. El informe de imatrix esta disponible en `oq_imatrix_report.json`.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Procesamiento multimodal image-text-to-text: entrada de imagenes junto con texto.
- Capacidades de vision integradas en la arquitectura del modelo base.
- Preservacion de la cabeza MTP (multi-token prediction), lo que puede habilitar decodificacion especulativa o generacion multi-token.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues limitadas a en y zh segun la model card.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Procesamiento de documentos con imagenes: el modelo puede recibir capturas, escaneos o diagramas junto con texto y generar descripciones o extracciones, aprovechando su pipeline image-text-to-text.
- Asistencia multimodal en local sobre hardware Apple: al estar en formato MLX, puede desplegarse en Macs con chip Apple Silicon mediante oMLX o mlx_vlm, sin depender de servicios en la nube.
- Generacion de codigo asistida: el smoke test del autor verifica un snippet de Fibonacci correcto, lo que indica capacidad de generacion de codigo basica; util para autocompletado y explicacion de codigo en entornos de desarrollo.
- Traduccion y generacion bilingue en/zh: adecuado para flujos de trabajo que requieran alternar entre ingles y chino, como documentacion tecnica o atencion al cliente en esos idiomas.
- Prototipado de agentes multimodales: la preservacion de la cabeza MTP permite experimentar con decodificacion especulativa y generacion multi-token en pipelines de investigacion.
- Despliegue en estaciones de trabajo con GPU NVIDIA: gracias al backend CUDA de MLX usado en el build, puede ejecutarse en entornos Linux con GPU, aunque el soporte de MLX en CUDA es menos maduro que en Metal.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de una cuantizacion de 5 bits con MTP preservado frente al modelo base en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de generacion para esta cuantizacion. La model card indica explicitamente: "No generation-quality benchmark results for this quant yet". Solo se documentan comprobaciones de integridad (CHECK_OK) y un smoke test cualitativo (France → Paris; snippet de Fibonacci correcto).

| Prueba | Resultado |
|---|---|
| Completitud de layout (CHECK_OK) | Superada; coincide con la referencia oQ4e-mtp |
| Smoke test: France → Paris | Correcto |
| Smoke test: Fibonacci | Correcto |
| Benchmarks de calidad (MMLU, HumanEval, GSM8K) | No disponibles |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 41,86 GB en pesos; se necesita al menos esa cantidad de memoria unificada o VRAM, mas overhead de activaciones y KV cache. Estimar 48 GB o mas para contexto largo.
- GPU recomendadas: A100 80 GB, H100 80 GB para despliegue holgado; en Apple Silicon, Macs con 64 GB o 128 GB de memoria unificada (M2 Ultra, M3 Ultra, M4 Max con 64 GB+).
- Cabe en consumer GPU: no de forma comoda en GPUs de 24 GB (RTX 4090) con esta cuantizacion de 5 bits; requeriria GPUs de 48 GB o superiores, o configuraciones multi-GPU.
- Opciones de despliegue: oMLX (runtime recomendado por el autor), mlx_vlm (`mlx_vlm.load`), cargadores estilo LM Studio que lean desde la raiz del repo. Se requiere `trust_remote_code` por el codigo del tokenizer de Qwen4 incluido en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ5e-MLX (este) | 56,8B totales / 3B activos (nomenclatura) | no disponible | oQ5e (5 bits, MTP preservado) | apache-2.0 | MLX, safetensors |
| Qwen4-35B-A3B (base) | 56,8B totales / 3B activos | no disponible | BF16 | apache-2.0 | safetensors |
| Qwen4-35B-A3B-GGUF (SolsticeAI) | 56,8B totales / 3B activos | no disponible | GGUF (varios niveles) | apache-2.0 | GGUF, llama.cpp |
| Qwen4-35B-A3B-MLX (SolsticeAI, multi-quant) | 56,8B totales / 3B activos | no disponible | Varios niveles MLX | apache-2.0 | MLX, safetensors |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No hay benchmarks de calidad de generacion para esta cuantizacion; el autor solo documenta integridad y smoke tests. El impacto de la cuantizacion de 5 bits en tareas complejas es desconocido.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Requiere `trust_remote_code` por el codigo del tokenizer de Qwen4 incluido en el repo, lo que implica ejecutar codigo del autor; auditar antes en entornos sensibles.
- El build se realizo con una version de desarrollo de oMLX (commit `4fb81c92`, posterior a v0.8.5) y con el kernel de refinamiento portado a CUDA; la reproducibilidad exacta depende de ese entorno.
- El soporte de MLX en CUDA es menos maduro que en Metal; pueden aparecer problemas de compatibilidad en despliegues Linux/NVIDIA.
- Riesgo de sesgos y alucinaciones inherente al modelo base; no documentado especificamente en la model card.
- Aunque la licencia es apache-2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B para uso comercial.
- Tamano de 41,86 GB: no cabe en GPUs consumer de 24 GB; requiere hardware de gama alta o memoria unificada amplia.

## Enlaces

- Repo Hugging Face: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-oQ5e-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo multi-quant MLX: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX
- Repo GGUF: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- oMLX (GitHub): https://github.com/jundot/omlx
- GitHub Solstice-Labs: https://github.com/Solstice-Labs
- X: https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- Sitio web: https://solsticeai.ml
