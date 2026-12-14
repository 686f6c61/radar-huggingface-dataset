# Xylolabs/clef-2-MLX-3bit

## Resumen

clef-2-MLX-3bit es una cuantizacion de 3 bits en formato MLX affine del modelo Cloudflare/clef-2, un modelo de decision multimodal de tipo image-text-to-text construido sobre una arquitectura MoE (tag `qwen4_moe`). Lo publica Xylolabs, que reduce el peso original en BF16 de 113,87 GB a 30,58 GB manteniendo en BF16 exacto la cabeza de decision (`joint_head.safetensors`), el esquema de decision (`joint_schema_model.py`), el codificador visual (`vision_tower`), los routers y las normas. El objetivo es permitir la inferencia del modelo en Apple Silicon mediante `mlx-vlm`, algo inviable con el BF16 original en hardware de consumo.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de cuantizacion mixta (3/4/8 bits) que preserva componentes criticos en precision completa; por otro, presenta un modelo de decision con cabeza conjunta que evalua opciones y produce decisiones estructuradas, no solo texto libre. La model card reporta que la cabeza conjunta mantiene el 100% de acierto (114/114) frente al BF16 original en el conjunto de 114 preguntas evaluado.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni los idiomas soportados en la documentacion proporcionada. El tamano del repo (30,6 GB) corresponde a los pesos cuantizados, no a un recuento de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`), transformer multimodal con vision encoder y cabeza de decision conjunta |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine mixta: 3 bits (`group_size=64`) en expertos enrutados, 4 bits en `down_proj` de 24 de 40 capas externas y en shards PLE n-gram, 8 bits en `lm_head`, embeddings, atencion y expertos compartidos; BF16 exacto en cabeza de decision, vision tower, routers y normas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con atribucion en NOTICE) |
| Formato de pesos | safetensors (MLX, libreria `mlx-vlm`) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 es un MoE multimodal con pipeline image-text-to-text. La cuantizacion de Xylolabs emplea un esquema mixto por capas: los expertos enrutados del MoE se cuantizan a 3 bits con `group_size=64`, salvo el `down_proj` de 24 de las 40 capas externas, que se mantiene a 4 bits. Los shards PLE n-gram tambien van a 4 bits, mientras que `lm_head`, embeddings, atencion y expertos compartidos se conservan a 8 bits. La cabeza de decision (`joint_head.safetensors`), el codificador visual, los routers y las normas permanecen en BF16 exacto del modelo upstream.

La innovacion principal es la preservacion de la cabeza de decision en precision completa: segun la model card, esto permite que la cabeza conjunta mantenga el 100% de Top-1 (114/114) frente al BF16 original, con un KL medio de decision de 0,000708. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en la documentacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Decision estructurada mediante cabeza conjunta: evalua opciones y produce una decision, no solo texto.
- Procesamiento de imagenes a traves del vision encoder conservado en BF16.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidad especial: cabeza de decision conjunta (`joint_head`) con esquema propio (`joint_schema_model.py`).

## Casos de uso

- Inferencia local en Apple Silicon: cargar el modelo con `mlx-vlm` en un Mac con chip de la serie M permite ejecutar un modelo multimodal de 30,58 GB que en BF16 (113,87 GB) no cabria en memoria unificada de consumo. Adecuado para prototipado y desarrollo sin GPU dedicada.
- Sistemas de decision automatizada: la cabeza conjunta produce decisiones estructuradas con alta fidelidad (100% Top-1 en 114 preguntas), lo que la hace util para clasificacion de opciones, enrutamiento de consultas o seleccion entre alternativas en pipelines.
- Evaluacion de documentos con imagen: al conservar el vision encoder en BF16, el modelo puede procesar capturas, formularios o diagramas y emitir una decision o respuesta textual sobre ellos.
- Investigacion en cuantizacion: el esquema mixto 3/4/8 bits con componentes criticos en BF16 sirve como referencia para estudiar el impacto de la cuantizacion agresiva en cabezas de decision y codificadores visuales.
- Despliegue en entornos con memoria limitada: los 30,58 GB permiten ejecutar el modelo en estaciones de trabajo con 32-64 GB de memoria unificada, sin necesidad de clústeres multi-GPU.
- Prototipado de asistentes multimodales: la combinacion de vision y decision permite construir asistentes que reciben una imagen y deben elegir una accion o respuesta entre un conjunto de opciones.

## Benchmarks y rendimiento

Resultados reportados en la model card, medidos en una GPU NVIDIA H200 SXM frente al modelo BF16 upstream (`Cloudflare/clef-2` @ `0fe0dd34811c`):

| Precision | Tamano | Backbone Mean KL | Backbone Top-1 | Joint-Head Top-1 (114 preguntas) | Decision Mean KL | Mean Prob Gap | Multimodal Top-1 (5 preguntas) |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit (mixta 3/4/8 bits) | 30,58 GB | 0,1724 | 86,06% | 114/114 (100,00%) | 0,000708 | 0,00244 | 5/5 (100,00%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 30,58 GB de pesos; se recomienda al menos 32 GB de memoria unificada en Apple Silicon para cargar el modelo, y 48-64 GB para margen de contexto y activaciones.
- GPU recomendadas: Apple Silicon (serie M con memoria unificada suficiente) es el objetivo principal por el formato MLX. La evaluacion se realizo en NVIDIA H200 SXM, pero el formato MLX esta orientado a Apple.
- Cabe en GPU de consumo: no en GPUs consumer NVIDIA de 24 GB o menos; si en Mac con 32 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx-vlm` (`load_model("Xylolabs/clef-2-MLX-3bit")`) junto con `joint_head.safetensors`, `joint_head_config.json`, `joint_schema_model.py` y los ficheros de tokenizer/processor de Qwen4.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion suficiente sobre modelos comparables de la misma categoria (modelos de decision multimodales cuantizados en MLX) en la documentacion proporcionada. Se puede comparar con el modelo base:

| Modelo | Precision | Tamano | Licencia | Formato |
|---|---|---:|---|---|
| Cloudflare/clef-2 | BF16 | 113,87 GB | Apache 2.0 | safetensors |
| Xylolabs/clef-2-MLX-3bit | Mixta 3/4/8 bits | 30,58 GB | Apache 2.0 | safetensors (MLX) |

Alternativas de la misma categoria: no disponible.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce degradacion en el backbone: Top-1 del 86,06% y KL medio de 0,1724 frente al BF16, aunque la cabeza de decision y el rendimiento multimodal se mantienen al 100% en los conjuntos evaluados.
- Los conjuntos de evaluacion son muy reducidos (114 preguntas para la cabeza conjunta, 5 para multimodal), por lo que las cifras de 100% no deben generalizarse sin validacion adicional.
- El modelo esta pensado para Apple Silicon via `mlx-vlm`; no es directamente compatible con vLLM, TGI o llama.cpp.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion en la documentacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero requiere mantener la atribucion indicada en NOTICE.
- El modelo base es de Cloudflare; cualquier limitacion del modelo original (no documentada aqui) se hereda.
- El recuento de parametros no esta verificado y no debe inferirse del tamano de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-2-MLX-3bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y accuracy-by-size.csv: incluidos en el repositorio del modelo en Hugging Face (no se proporciona URL directa)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
