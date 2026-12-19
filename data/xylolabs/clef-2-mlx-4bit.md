# Xylolabs/clef-2-MLX-4bit

## Resumen

clef-2-MLX-4bit es una cuantizacion en 4 bits en formato MLX affine del modelo Cloudflare/clef-2, realizada por Xylolabs. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura Qwen4 MoE (mixture of experts), orientado a tareas de decision y clasificacion conjunta sobre entradas de texto e imagen. La cuantizacion reduce el modelo original de 113,87 GB en BF16 a 34,90 GB, manteniendo en precision BF16 exacta el cabezal de decision, el codificador de vision, los routers y las capas de normalizacion.

El modelo destaca por conservar una fidelidad muy alta respecto al original pese a la reduccion de precision: en las evaluaciones publicadas por el autor, el cabezal de decision mantiene un 100% de coincidencia top-1 (114/114) y el backbone alcanza un 90,18% de top-1 con una divergencia KL media de 0,0837. La cuantizacion es de tipo mixto (4/5/8 bits segun el modulo), lo que permite un equilibrio entre tamano y precision.

Es relevante ahora porque permite ejecutar un modelo multimodal grande de arquitectura MoE en hardware Apple Silicon mediante la libreria mlx-vlm, algo que no seria viable en BF16 con 113,87 GB de pesos. La licencia Apache 2.0 facilita su uso comercial y su integracion en pipelines de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (mixture of experts) multimodal con codificador de vision |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX affine (group_size=64) en expertos enrutados; 5-bit en down_proj de 33 de 40 capas; 8-bit en lm_head, embeddings, atencion y expertos compartidos; BF16 exacto en cabezal de decision, vision tower, routers y norms |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX affine, libreria mlx-vlm) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen4 MoE, un transformer de mezcla de expertos con un cabezal de decision adicional (joint head) y un codificador de vision (vision tower). El modelo base Cloudflare/clef-2 incluye un esquema de decision conjunto que se materializa en el archivo `joint_head.safetensors` y el modulo `joint_schema_model.py`. La cuantizacion aplica precisiones distintas por modulo: los expertos enrutados usan 4 bits con group_size=64, con 5 bits en `down_proj` en 33 de las 40 capas; los shards PLE n-gram usan 4 bits; y `lm_head`, embeddings, atencion y expertos compartidos usan 8 bits. El cabezal de decision, el vision tower, los routers y las capas de normalizacion se mantienen en BF16 exacto del modelo original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base. La cuantizacion fue evaluada en una GPU NVIDIA H200 SXM frente al modelo BF16 original (Cloudflare/clef-2 @ 0fe0dd34811c), lo que indica que el proceso de validacion se realizo en hardware NVIDIA aunque el artefacto resultante esta pensado para ejecutarse en Apple Silicon con MLX.

## Capacidades

- Generacion de texto e interaccion multimodal image-text-to-text.
- Clasificacion y toma de decisiones mediante el cabezal de decision conjunto (joint head), con esquema definido en `joint_schema_model.py`.
- Procesamiento de imagenes mediante el vision tower en BF16 exacto.
- Razonamiento sobre entradas combinadas de texto e imagen.
- Soporte de arquitectura MoE con enrutamiento de expertos.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Modo thinking: no disponible en la informacion.

## Casos de uso

- Clasificacion multimodal automatizada: el modelo puede recibir pares de imagen y texto y emitir decisiones estructuradas a traves del joint head, util para moderacion de contenido o verificacion de documentos donde se requiere una salida categorica fiable (el cabezal mantiene 100% de coincidencia top-1 frente al BF16).
- Analisis de documentos con imagen: extraccion de informacion y toma de decisiones sobre capturas, formularios o facturas escaneadas, aprovechando el vision tower en BF16 exacto para no degradar la percepcion visual.
- Ejecucion local en Apple Silicon: despliegue en Mac con chip Apple mediante mlx-vlm, permitiendo inferencia multimodal sin depender de GPUs dedicadas ni de la nube, gracias a los 34,90 GB del artefacto cuantizado.
- Pipelines de decision en produccion: integracion del joint head como clasificador de alta fidelidad en sistemas que necesitan decisiones reproducibles, con una divergencia KL media de 0,000486 en el cabezal de decision.
- Prototipado de aplicaciones VLM: uso como base para experimentar con modelos Qwen4 MoE multimodales en entornos de desarrollo con memoria unificada limitada.
- Evaluacion comparativa de cuantizaciones: el artefacto incluye BENCHMARKS.md y accuracy-by-size.csv, lo que permite reproducir y comparar el impacto de distintas precisiones en tareas de decision y backbone.

## Benchmarks y rendimiento

Resultados medidos en NVIDIA H200 SXM frente al modelo BF16 original (Cloudflare/clef-2 @ 0fe0dd34811c):

| Precision | Tamano | Backbone Mean KL | Backbone Top-1 | Joint-Head Top-1 (114 Qs) | Decision Mean KL | Mean Prob Gap | Multimodal Top-1 (5 Qs) |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (mixto 4/5/8-bit) | 34,90 GB | 0,0837 | 90,18% | 114/114 (100,00%) | 0,000486 | 0,00222 | 5/5 (100,00%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores miden la fidelidad de la cuantizacion respecto al modelo BF16, no el rendimiento absoluto del modelo en tareas de referencia.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 34,90 GB para los pesos en 4 bits mixtos; se requiere memoria adicional para el contexto y las activaciones, por lo que conviene disponer de al menos 40-48 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: el artefacto esta orientado a Apple Silicon (M-series con memoria unificada suficiente) mediante MLX. La evaluacion de fidelidad se realizo en NVIDIA H200 SXM, pero el formato MLX no esta pensado para GPUs NVIDIA.
- Cabe en consumer GPU: no en GPUs consumer convencionales de 24 GB; si en Mac con 48 GB o mas de memoria unificada (por ejemplo, M2/M3 Max o Ultra con configuracion adecuada).
- Opciones de despliegue: mlx-vlm con `load_model("Xylolabs/clef-2-MLX-4bit")`, acompanado de `joint_head.safetensors`, `joint_head_config.json`, `joint_schema_model.py` y los archivos de tokenizer/processor de Qwen4. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clef-2-MLX-4bit | no disponible (MoE Qwen4) | no disponible | Backbone Top-1 90,18%; Joint-Head Top-1 100% frente a BF16 | Apache 2.0 | Hugging Face, formato MLX |
| Cloudflare/clef-2 (BF16) | no disponible | no disponible | Modelo de referencia | Apache 2.0 | Hugging Face, 113,87 GB |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos alternativos de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La evaluacion de fidelidad se realizo sobre un conjunto reducido (114 preguntas para el joint head y 5 para multimodal), por lo que las metricas de 100% top-1 deben interpretarse con cautela.
- El backbone presenta una divergencia KL media de 0,0837 y un top-1 del 90,18% respecto al BF16, lo que implica una degradacion medible en tareas generativas o de clasificacion del backbone.
- No se especifican idiomas soportados, por lo que no se puede garantizar cobertura multilingue.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento en dominios fuera de los evaluados.
- El artefacto esta ligado a MLX y Apple Silicon; no es directamente desplegable en stacks basados en CUDA sin reconversion.
- La licencia Apache 2.0 permite uso comercial, pero requiere mantener la atribucion indicada en NOTICE.
- El recuento de parametros no esta verificado y no debe inferirse el tamano o la VRAM a partir de el.
- El modelo base es Cloudflare/clef-2; cualquier limitacion de ese modelo original (no documentada aqui) se hereda.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-2-MLX-4bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Repositorio de assets/quantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/clef-2-MLX-4bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/clef-2-MLX-4bit/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/clef-2-MLX-4bit/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/clef-2-MLX-4bit/blob/main/NOTICE
