# Xylolabs/GLM-5.4-MLX-4bit

## Resumen

GLM-5.4-MLX-4bit es una cuantización en 4 bits del modelo GLM-5.4-BF16 de Z.ai (zai-org), publicada por Xylolabs para su uso con la librería MLX de Apple a través de mlx-vlm. Se trata de un modelo multimodal de tipo imagen-texto-a-texto que acepta texto e imágenes y está orientado a razonamiento y generación de código, con etiquetas think para el modo de pensamiento y un parámetro `reasoning_effort` para regular su profundidad.

El modelo original es el primer modelo insignia de Z.ai construido sobre la arquitectura Loop Transformer, con 754 mil millones de parámetros totales en los que 28 de sus 78 capas se ejecutan dos veces por token. La versión cuantizada ocupa 422,2 GB en disco y mantiene la licencia GLM-5.4 del modelo base. Es relevante ahora porque permite ejecutar en local, sobre hardware Apple con MLX o mediante mlx-vlm con backend CUDA, un modelo de escala frontera que de otro modo requeriría infraestructura mucho mayor.

La ficha se centra en los datos disponibles en la información proporcionada; aquellos campos que el autor no documenta se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Loop Transformer (transformer con capas repetidas; etiquetado como MoE en los tags) |
| Parámetros totales | 754 mil millones (según la model card del autor) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit (MLX) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | other — licencia GLM-5.4 |
| Formato de pesos | safetensors (MLX) |
| Librería | mlx / mlx-vlm 0.8.6 |
| Tamaño del repositorio | 422,2 GB |
| Modelo base | zai-org/GLM-5.4-BF16 (revisión `a546af7b52`) |
| Pipeline | image-text-to-text |
| Capa MTP | excluida en esta cuantización |

## Arquitectura y entrenamiento

GLM-5.4 se presenta como el primer modelo insignia de Z.ai basado en la arquitectura Loop Transformer, en la que 28 de las 78 capas del modelo se ejecutan dos veces por token. El modelo tiene 754 mil millones de parámetros y es multimodal: procesa texto e imágenes. La cuantización de Xylolabs se ha generado a partir de los pesos BF16 del modelo base y elimina la capa MTP (multi-token prediction) del original. El código de modelo `glm_loop.py` incluido en el repositorio procede de nativ-community/GLM-5.4-4bit y está bajo licencia MIT, mientras que los pesos mantienen la licencia GLM-5.4.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card original menciona el término "Generalized Coding" como marco de desarrollo del modelo y remite al informe técnico (arXiv:2602.15763) para más detalles. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento (etiquetas think) activado por defecto en el nivel de esfuerzo más alto; se puede reducir con `"reasoning_effort": "low"`.
- Generación de código, enmarcada por el autor dentro del concepto "Generalized Coding".
- Capacidades multimodales: entrada de texto e imágenes (pipeline image-text-to-text).
- Soporte multilingüe limitado a inglés y chino según los metadatos de idioma.
- Ejecución mediante servidor compatible con API OpenAI en `http://localhost:8080/v1` a través de mlx-vlm.
- Soporte de agentes: la model card incluye instrucciones pensadas para que un agente de código cargue el modelo automáticamente.

No se documenta en la información disponible soporte explícito de tool calling o function calling, ni capacidades de audio.

## Casos de uso

- Asistente de código en local: el modelo puede generar y revisar código en un entorno MLX sobre Apple Silicon o con backend CUDA, aprovechando su orientación a "Generalized Coding" y su modo de razonamiento para tareas de programación complejas.
- Análisis de imágenes con texto: al aceptar entradas imagen-texto, sirve para describir imágenes, responder preguntas sobre capturas o documentos escaneados y generar texto a partir de contenido visual.
- Razonamiento de varios pasos con control de esfuerzo: el parámetro `reasoning_effort` permite ajustar la profundidad del pensamiento, útil para pipelines donde se quiere equilibrar latencia y precisión (por ejemplo, `low` para consultas simples y el nivel por defecto para problemas complejos).
- Conversaciones multi-turno en inglés y chino: adecuado para aplicaciones de atención al cliente o asistentes bilingües en esos dos idiomas, siempre que el contexto requerido no supere el límite (no documentado) del modelo.
- Evaluación e investigación de arquitecturas Loop Transformer: el código `glm_loop.py` y la cuantización permiten estudiar el comportamiento de capas repetidas en un modelo de 754B en hardware más modesto que el necesario para BF16.
- Despliegue de agentes locales: la model card incluye un prompt listo para que un agente de código arranque el servidor mlx-vlm, lo que facilita integrar el modelo en flujos de trabajo automatizados de desarrollo.
- Prototipado de servicios compatibles con OpenAI: el servidor expone `/v1`, por lo que se puede conectar a clientes existentes sin cambiar la interfaz.

## Benchmarks y rendimiento

La model card de la cuantización publica métricas de fidelidad respecto al modelo BF16 (divergencia KL, menor es mejor) y coincidencia top-1:

| Cuantización | Tamaño | KL replies A | KL replies B | KL WikiText-2 | KL held-out | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 422,2 GB | 0,0222 | 0,0214 | 0,0460 | 0,0387 | 96,3 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: los pesos ocupan 422,2 GB; el contexto se suma por encima.
- GPU recomendadas: el autor ha probado el modelo en mlx-vlm 0.8.6 con MLX CUDA 0.33.0 sobre una NVIDIA H200, con los pesos en memoria principal porque no caben en la tarjeta.
- Apple Silicon: no se ha probado en Mac según el autor; en un Mac de 512 GB mlx-vlm puede avisar de que el modelo está cerca del tamaño recomendado. MLX sugiere elevar el límite de macOS, por ejemplo con `sudo sysctl iogpu.wired_limit_mb=460000` (no probado por el autor).
- Consumer GPU: no cabe en ninguna GPU de consumo actual por el tamaño de los pesos.
- Opciones de despliegue: mlx-vlm 0.8.6 con `--trust-remote-code` (necesario para ejecutar `glm_loop.py`); el modelo base GLM-5.4 soporta además SGLang, vLLM, TokenSpeed y Transformers, aunque esta cuantización concreta está pensada para MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs GLM-5.4-MLX-4bit | 754B (4-bit, 422,2 GB) | no disponible | GLM-5.4 (other) | safetensors MLX | Hugging Face |
| zai-org/GLM-5.4-BF16 | 754B (BF16) | no disponible | GLM-5.4 (other) | safetensors | Hugging Face |
| nativ-community/GLM-5.4-4bit | 754B (4-bit) | no disponible | GLM-5.4 (other) | no disponible | Hugging Face |
| Otros modelos de ~750B | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible no incluye resultados comparativos de rendimiento frente a modelos de la misma categoría; la única referencia cuantitativa es la divergencia KL frente al modelo BF16 de origen.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino están declarados; el resto de idiomas, incluido el castellano, no están soportados oficialmente.
- La capa MTP del modelo original se ha eliminado en esta cuantización, lo que puede afectar al rendimiento en decodificación frente al BF16.
- La cuantización introduce una divergencia medible frente al BF16 (KL entre 0,0214 y 0,0460 según el conjunto), que puede acumularse en generaciones largas.
- Licencia GLM-5.4 (categoría "other"): es necesario revisar el archivo LICENSE antes de cualquier uso comercial; no se detallan aquí las restricciones concretas.
- El código `glm_loop.py` requiere `--trust-remote-code` en mlx-vlm, lo que implica ejecutar código del repositorio; conviene auditar dicho archivo.
- No se ha probado en Mac por el autor; el único entorno verificado es MLX CUDA 0.33.0 con NVIDIA H200 y pesos en memoria principal.
- Riesgo de alucinación inherente a modelos de este tipo: no se han publicado evaluaciones de fiabilidad en la información disponible.
- Sesgos conocidos: no disponibles.
- Longitud de contexto no documentada: no se puede planificar el uso en escenarios de contexto largo sin consultar la documentación del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-5.4-MLX-4bit
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Repositorio de código `glm_loop.py`: https://huggingface.co/nativ-community/GLM-5.4-4bit
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Documentación MLX para modelos grandes: https://github.com/ml-explore/mlx-lm#large-models
- Blog de GLM-5.4: https://z.ai/blog/glm-5.4
- Informe técnico (arXiv): https://arxiv.org/abs/2602.15763
- API de Z.ai: https://docs.z.ai/guides/llm/GLM-5.4
- SGLang (cookbook): https://cookbook.sglang.io/autoregressive/GLM/GLM-5.4
- vLLM (recetas): https://recipes.vllm.ai/zai-org/GLM-5.4
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#glm-5-4
- Documentación de Transformers para GLM-5.4: https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_loop.md
- Discord de la comunidad GLM: https://discord.gg/QR7SARHRxK
