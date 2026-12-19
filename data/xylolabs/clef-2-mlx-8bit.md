# Xylolabs/clef-2-MLX-8bit

## Resumen

clef-2-MLX-8bit es una cuantización en 8 bits del modelo multimodal Cloudflare/clef-2, publicada por Xylolabs para su ejecución en Apple Silicon mediante la librería MLX. Se trata de un modelo de tipo Mixture-of-Experts (MoE) con arquitectura Qwen4, orientado a tareas de razonamiento multimodal imagen-texto y clasificación de decisiones (decision head), tal y como indican los tags y el pipeline declarado (image-text-to-text).

La cuantización reduce el peso original en BF16 de 113,87 GB a 61,21 GB, manteniendo en precisión exacta BF16 las capas críticas para la fidelidad de la decisión: el codificador visual, las proyecciones de atención, los embeddings, los enrutadores, las normas y la cabeza de decisión (joint_head). Según la evaluación del autor frente al modelo BF16 original, la versión 8-bit mantiene un 93,14 % de coincidencia Top-1 en el backbone y un 100 % en la cabeza de decisión (114/114) y en la evaluación multimodal (5/5).

Es relevante porque permite desplegar un modelo multimodal de gran tamaño en hardware Apple Silicon con memoria unificada, algo que no es viable con el checkpoint BF16 completo en la mayoría de estaciones de trabajo personales. La licencia Apache 2.0 facilita su uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en Qwen4, con capas de atención lineal (`linear_attn`), expertos enrutados (`routed MoE experts`), `shared_expert`, proyecciones de hiperconexión (hyper-connections) y PLE n-gram shards; incluye torre de visión (`vision_tower`) y cabeza de decisión (`joint_head`) |
| Parametros totales | no disponible (el recuento de parámetros está sin verificar y no se infiere del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine MLX (`group_size=64`) en expertos MoE enrutados, PLE n-gram shards, `linear_attn`, `shared_expert` y `lm_head`; BF16 exacto en `embed_tokens`, las 10 capas `self_attn`, proyecciones de hiperconexión, proyecciones clave/valor de PLE, `vision_tower`, enrutadores, normas y cabeza de decisión (`joint_head`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con atribución en NOTICE) |
| Formato de pesos | safetensors (formato MLX affine, `mlx-vlm`), junto con `joint_head.safetensors`, `joint_head_config.json`, `joint_schema_model.py` y ficheros de tokenizador/procesador Qwen4 |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 emplea una arquitectura Mixture-of-Experts con bloques Qwen4 que combinan capas de atención estándar (`self_attn`, 10 capas) con capas de atención lineal (`linear_attn`), expertos enrutados y un `shared_expert`, además de proyecciones de hiperconexión y PLE n-gram shards. Incorpora una torre de visión (`vision_tower`) para entrada imagen-texto y una cabeza de decisión independiente (`joint_head`) que produce salidas estructuradas según un esquema (`joint_schema_model.py`). Los tags indican que es un "decision-model", lo que sugiere un uso orientado a clasificación o toma de decisiones estructuradas además de generación de texto.

La cuantización de Xylolabs aplica 8-bit affine con `group_size=64` a los módulos de mayor tamaño (expertos MoE, `lm_head`, `linear_attn`, `shared_expert`, PLE n-gram shards), mientras que preserva en BF16 exacto las capas más sensibles a la cuantización: embeddings, las 10 capas de self-attention, proyecciones de hiperconexión, proyecciones clave/valor de PLE, torre de visión, enrutadores, normas y la cabeza de decisión. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Clasificación y toma de decisiones estructuradas mediante la cabeza de decisión (`joint_head`) con esquema definido en `joint_schema_model.py`.
- Procesamiento de imágenes a través de la torre de visión (`vision_tower`).
- Capacidad de razonamiento multi-paso implícita en un modelo MoE de gran escala (no se detalla explícitamente).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (el campo de idiomas no está declarado).
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Clasificación y toma de decisiones estructuradas: la cabeza de decisión (`joint_head`) permite emitir decisiones conformes a un esquema JSON definido en `joint_schema_model.py`, adecuado para pipelines de moderación, enrutado o scoring con salida controlada.
- Análisis de imágenes con razonamiento textual: la torre de visión integrada permite describir, etiquetar o responder preguntas sobre imágenes en local sobre Apple Silicon.
- Asistente multimodal en estación de trabajo Mac: al cargarse con `mlx-vlm` en Apple Silicon, puede usarse como asistente de escritorio que procesa capturas de pantalla, documentos escaneados o diagramas sin enviar datos a la nube.
- Prototipado de agentes multimodales: la combinación de entrada imagen-texto y cabeza de decisión estructurada facilita construir prototipos de agentes que deciden acciones a partir de observaciones visuales.
- Evaluación comparativa de cuantizaciones: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, útiles como referencia para equipos que estudian el impacto de la cuantización 8-bit frente a BF16 en modelos MoE multimodales.
- Investigación en eficiencia de inferencia: al mantener BF16 en capas sensibles y cuantizar el resto, sirve como caso de estudio de cuantización selectiva en arquitecturas MoE con atención lineal.
- Despliegue local con privacidad de datos: al ejecutarse en memoria unificada de Apple Silicon sin dependencia de GPU NVIDIA, encaja en escenarios con requisitos de confidencialidad donde no se permite enviar imágenes o texto a servicios externos.

## Benchmarks y rendimiento

Evaluación publicada por el autor frente al modelo BF16 original (`Cloudflare/clef-2` en el commit `0fe0dd34811c`), medida en una GPU NVIDIA H200 SXM:

| Precisión | Tamaño | Backbone Mean KL | Backbone Top-1 | Joint-Head Top-1 (114 Qs) | Decision Mean KL | Mean Prob Gap | Multimodal Top-1 (5 Qs) |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit (con attn/embed en BF16) | 61,21 GB | 0,0385 | 93,14 % | 114/114 (100,00 %) | 0,000567 | 0,00207 | 5/5 (100,00 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos anteriores miden la fidelidad de la cuantización respecto al modelo BF16, no el rendimiento absoluto de la tarea.

## Requisitos de hardware

- Tamaño del repositorio: 61,2 GB, correspondiente al checkpoint cuantizado en 8 bits con las capas sensibles en BF16.
- VRAM/memoria unificada estimada para inferencia: al menos ~61 GB para cargar los pesos; se recomienda margen adicional para el contexto y la caché KV, por lo que conviene disponer de 64-96 GB de memoria unificada en Apple Silicon (por ejemplo, configuraciones de Mac Studio o MacBook Pro de gama alta).
- GPU recomendadas: el formato es MLX (`mlx-vlm`), pensado para Apple Silicon (M-series). No es un formato nativo de CUDA; el autor midió la evaluación en una NVIDIA H200 SXM, pero el despliegue objetivo es Apple Silicon.
- ¿Cabe en GPU de consumo? No en GPUs de consumo típicas (RTX 4090 con 24 GB) en este formato de 61 GB; sí en Apple Silicon con 64 GB o más de memoria unificada.
- Opciones de despliegue: `mlx-vlm` (`load_model("Xylolabs/clef-2-MLX-8bit")`) en Apple Silicon. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clef-2-MLX-8bit | no disponible | no disponible | MLX 8-bit affine (61,2 GB) | Apache 2.0 | Hugging Face (71 descargas) |
| Cloudflare/clef-2 (BF16) | no disponible | no disponible | BF16 safetensors (113,87 GB) | Apache 2.0 | Hugging Face |
| Otros modelos MoE multimodales comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es frente al modelo base BF16 Cloudflare/clef-2, del que esta ficha es una cuantización. No se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce una divergencia medible: Backbone Mean KL de 0,0385 y Top-1 del 93,14 % frente al BF16, por lo que no es una réplica exacta del modelo original.
- El recuento de parámetros está sin verificar; no deben inferirse tamaño de pesos ni VRAM a partir del campo de parámetros.
- El formato MLX está orientado a Apple Silicon; no es directamente desplegable en GPUs CUDA sin conversión previa.
- No se declaran los idiomas soportados, por lo que el rendimiento multilingüe no está garantizado.
- No hay información sobre sesgos, riesgo de alucinación ni límites de contexto; deben evaluarse empíricamente antes de usar en producción.
- La licencia Apache 2.0 permite uso comercial, pero exige mantener la atribución indicada en el fichero NOTICE.
- El modelo está etiquetado como "decision-model" con cabeza de decisión y esquema propio (`joint_schema_model.py`); su uso fuera de ese esquema puede requerir adaptación.
- La evaluación multimodal publicada se basa en solo 5 preguntas, una muestra muy reducida para extraer conclusiones robustas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-2-MLX-8bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/clef-2-MLX-8bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/clef-2-MLX-8bit/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/clef-2-MLX-8bit/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/clef-2-MLX-8bit/blob/main/NOTICE
