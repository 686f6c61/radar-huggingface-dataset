# Xylolabs/clef-2-MLX-3bit

## Resumen

clef-2-MLX-3bit es una cuantizacion de 3 bits en formato MLX (afin, `group_size=64`) del modelo multimodal Cloudflare/clef-2, publicada por Xylolabs. Reduce el peso del modelo original de 113,87 GB en BF16 a 31,49 GB, manteniendo en BF16 exacto el cabezal de decision (`joint_head.safetensors`), el codificador de vision, los routers y las capas de normalizacion. El modelo base pertenece a la familia Qwen4 MoE (segun los tags `qwen4_moe` y `qwen4`) y esta orientado a tareas de decision y clasificacion conjunta, con soporte de entrada imagen-texto.

La relevancia de esta version radica en que permite ejecutar en Apple Silicon un modelo del orden de 100 GB en BF16 con una huella de 31,49 GB, usando `mlx-vlm` y el cabezal de decision incluido en el repositorio. Incluye ademas un drafter MTP de 8 bits (`model-mtp.safetensors`, 913 MB, 76 tensores `mtp.*`) para decodificacion especulativa. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (familia Qwen4, segun tags `qwen4_moe`) con codificador de vision y cabezal de decision conjunto |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits afin (`group_size=64`) en expertos enrutados; 4 bits en `down_proj` de 24 de las 40 capas externas y en shards PLE n-gram; 8 bits en `lm_head`, embeddings, atencion y expertos compartidos; BF16 exacto en cabezal de decision, vision tower, routers y normas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con atribucion en NOTICE) |
| Formato de pesos | safetensors (MLX), mas `joint_head.safetensors` y `model-mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 40 capas externas, expertos enrutados, expertos compartidos y atencion, ademas de un codificador de vision y un cabezal de decision conjunto (`joint_head`) con su esquema (`joint_schema_model.py`). Esta version concreta no ha sido entrenada desde cero: es una cuantizacion post-entrenamiento del checkpoint `Cloudflare/clef-2` (commit `0fe0dd34811c`) realizada con el pipeline de Xylolabs (repositorio `tensix-bfp-gptq`), que aplica precisiones mixtas segun la sensibilidad de cada bloque.

La cuantizacion deja en BF16 exacto los componentes criticos para la decision (cabezal conjunto, routers, normas y vision tower) y comprime con 3 bits los expertos enrutados, que concentran la mayor parte del peso. Se anade un drafter MTP de 8 bits para decodificacion especulativa. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento sobre entradas de texto e imagen (pipeline `image-text-to-text`).
- Clasificacion y decision mediante el cabezal conjunto (`joint_head`), con esquema definido en `joint_schema_model.py`.
- Procesamiento multimodal: el codificador de vision se mantiene en BF16 exacto.
- Decodificacion especulativa mediante el drafter MTP incluido (`model-mtp.safetensors`).
- Soporte de tokenizer y processor de Qwen4 incluidos en el repositorio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Clasificacion y enrutado de decisiones en produccion: el cabezal `joint_head` en BF16 exacto permite usar el modelo como clasificador estructurado con salida conforme a un esquema, manteniendo la fidelidad del modelo original (114/114 aciertos Top-1 en el conjunto de evaluacion de 114 preguntas).
- Inferencia local en Apple Silicon: con 31,49 GB de pesos, es viable cargarlo con `mlx-vlm` en equipos Mac con memoria unificada alta, sin necesidad de GPU dedicada.
- Analisis de documentos con imagen: al conservar el vision tower en BF16, el modelo puede procesar capturas, formularios o imagenes junto con texto en flujos de extraccion y decision.
- Prototipado de pipelines multimodales en local: util para desarrolladores que quieran evaluar el comportamiento de clef-2 antes de desplegar la version BF16 en infraestructura de servidor.
- Generacion acelerada con MTP: el drafter de 8 bits permite reducir la latencia de generacion en escenarios de decodificacion autoregresiva sobre Apple Silicon.
- Evaluacion de cuantizacion: el repositorio publica metricas de divergencia KL y acuerdo Top-1 frente al BF16, lo que lo convierte en referencia practica para estudiar el impacto de precisiones mixtas 3/4/8 bits en modelos MoE grandes.

## Benchmarks y rendimiento

Medido en una GPU NVIDIA H200 SXM frente al modelo BF16 original (`Cloudflare/clef-2` @ `0fe0dd34811c`):

| Precision | Tamano | Backbone Mean KL | Backbone Top-1 | Joint-Head Top-1 (114 Qs) | Decision Mean KL | Mean Prob Gap | Multimodal Top-1 (5 Qs) |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit (mixto 3/4/8 bits) | 31,49 GB | 0,1724 | 86,06% | 114/114 (100,00%) | 0,000708 | 0,00244 | 5/5 (100,00%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Huella de pesos: 31,49 GB en disco (mas 913 MB del drafter MTP de 8 bits).
- VRAM/memoria unificada estimada para inferencia: no disponible de forma oficial; por el tamano de pesos, se requiere al menos ~32 GB de memoria para cargar los pesos, con margen adicional para el contexto y las activaciones.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (Mac con memoria unificada); la evaluacion se realizo en NVIDIA H200 SXM, pero el despliegue objetivo es MLX.
- Compatibilidad con GPU de consumo: no confirmada; en Mac de gama alta con memoria unificada de 64 GB o superior es donde encaja por tamano de pesos.
- Opciones de despliegue: `mlx-vlm` (`load_model("Xylolabs/clef-2-MLX-3bit")`) con los archivos `joint_head.safetensors`, `joint_head_config.json`, `joint_schema_model.py` y tokenizer/processor de Qwen4 incluidos. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan indicadas para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-2-MLX-3bit (esta ficha) | no disponible | no disponible | Backbone Top-1 86,06%; Joint-Head Top-1 100% (114 Qs) frente a BF16 | Apache 2.0 | Hugging Face, formato MLX |
| Cloudflare/clef-2 (BF16) | no disponible | no disponible | Modelo de referencia | Apache 2.0 | Hugging Face |
| Otras cuantizaciones MLX de la familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad en el backbone: Mean KL de 0,1724 y acuerdo Top-1 del 86,06% frente al BF16; no es equivalente al modelo original en generacion libre.
- El cabezal de decision y el vision tower se conservan en BF16, por lo que el rendimiento en clasificacion conjunta se mantiene, pero eso no garantiza el mismo comportamiento en tareas generativas.
- El formato MLX limita el despliegue a entornos Apple Silicon con `mlx-vlm`; no es directamente portable a servidores CUDA sin reconversion.
- No hay informacion sobre idiomas soportados, sesgos, riesgo de alucinacion ni longitud de contexto.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano del modelo a partir de el.
- Licencia Apache 2.0: uso comercial permitido con atribucion (NOTICE), igual que el modelo base.
- El drafter MTP anadido en la actualizacion del 20 de diciembre de 2026 debe validarse en el caso de uso concreto antes de asumir aceleracion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-2-MLX-3bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/clef-2-mlx-3bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/clef-2-MLX-3bit/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/clef-2-MLX-3bit/blob/main/accuracy-by-size.csv
