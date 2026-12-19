# Xylolabs/clef-2-NVFP4

## Resumen

clef-2-NVFP4 es una cuantización de precisión mixta en formato NVFP4 (W4A16 con escalas microscópicas E4M3 y tablas de n-gramas en FP8) del modelo Cloudflare/clef-2, publicada por Xylolabs. El modelo base es un transformer MoE multimodal de tipo image-text-to-text etiquetado como `qwen4_moe`, con una cabeza de decisión específica (`joint_head.safetensors`) que lo orienta a tareas de decisión estructurada además de la generación de texto y visión.

La relevancia de esta ficha radica en la reducción de tamaño: pasa de 113,87 GB en BF16 a 47,09 GB manteniendo la cabeza de decisión en BF16 exacto. Las 30.720 proyecciones de expertos MoE enrutados se cuantizan a 4 bits E2M1 con microescalas E4M3 (`group_size=16`), y los 128 shards de embeddings PLE de n-gramas usan FP8 E4M3. El resto de componentes (encoder de visión, embeddings, `lm_head`, atención, expertos compartidos, routers y normas) permanece en BF16 del modelo original.

La evaluación publicada en una NVIDIA H200 SXM reporta una concordancia Top-1 del 90,12 % en el backbone y del 100 % en la cabeza conjunta sobre 114 preguntas, con una KL media de 0,0820 en el backbone. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tag `qwen4_moe`), con cabeza de decisión `joint_head` y embeddings PLE de n-gramas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE con 30.720 proyecciones de expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (E2M1 con microescalas E4M3, `group_size=16`) para expertos MoE; FP8 E4M3 para embeddings PLE; BF16 para el resto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato ModelOpt NVFP4) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 es un transformer MoE multimodal con entrada de imagen y texto, etiquetado en el repositorio como `qwen4_moe` y orientado a tareas de decisión (`decision-model`). Incluye un encoder de visión, una cabeza de decisión específica (`joint_head.safetensors` y `joint_schema_model.py`) y 128 shards de embeddings PLE de n-gramas. Esta variante NVFP4 no reentrena el modelo: aplica cuantización post-entrenamiento con ModelOpt, dejando en BF16 exacto la cabeza de decisión, el encoder de visión, los embeddings, `lm_head`, las capas de atención, los expertos compartidos, los routers y las normas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La innovación técnica destacable de esta ficha es la cuantización selectiva: solo se cuantizan las proyecciones de expertos enrutados (4 bits) y los embeddings PLE (FP8), preservando en BF16 las partes sensibles a la precisión, lo que permite reducir el peso del repositorio de 113,87 GB a 47,09 GB con una degradación medida de KL media 0,0820 en el backbone.

## Capacidades

- Generación de texto multimodal (image-text-to-text): procesa imágenes y texto de entrada.
- Cabeza de decisión estructurada (`joint_head`): salida orientada a tareas de decisión, evaluada con 114 preguntas y 100 % de concordancia Top-1 frente al modelo BF16.
- Razonamiento y generación de texto en el backbone, con 90,12 % de concordancia Top-1 frente al BF16.
- Capacidad multimodal evaluada en 5 preguntas con 100 % de concordancia Top-1.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Clasificación y decisión estructurada en producción: la cabeza `joint_head` permite usar el modelo como clasificador o decisor con esquema definido en `joint_schema_model.py`, manteniendo la cabeza en BF16 exacto para no degradar la salida de decisión.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, puede extraer información de capturas, formularios o páginas escaneadas y combinarla con texto para generar respuestas o decisiones.
- Despliegue en infraestructura con GPU Hopper o superior: el formato NVFP4 W4A16 está pensado para runtimes ModelOpt como vLLM, TensorRT-LLM o SGLang, lo que permite servir el modelo con menor huella de memoria que la versión BF16 de 113,87 GB.
- Evaluación de impacto de cuantización: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, útiles para comparar la degradación de KL y Top-1 entre distintos tamaños de cuantización antes de elegir una variante.
- Integración en pipelines de transformers: al incluir tokenizer y processor de Qwen4 y cargarse con la librería `transformers`, puede integrarse en flujos PyTorch con de-cuantización a `ClefModel`.
- Prototipado de asistentes multimodales con requisitos de memoria reducidos: la reducción de 113,87 GB a 47,09 GB facilita probar el modelo en entornos con menos VRAM que la versión BF16, siempre que el runtime soporte NVFP4.

## Benchmarks y rendimiento

Evaluación medida en una NVIDIA H200 SXM frente al modelo BF16 original (`Cloudflare/clef-2` @ `0fe0dd34811c`):

| Precisión | Tamaño | Backbone Mean KL | Backbone Top-1 | Joint-Head Top-1 (114 Qs) | Decision Mean KL | Mean Prob Gap | Multimodal Top-1 (5 Qs) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `W4A16_NVFP4` + FP8 PLE | 47,09 GB | 0,0820 | 90,12 % | 114/114 (100,00 %) | 0,000829 | 0,00313 | 5/5 (100,00 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 47,09 GB en disco; en carga NVFP4 se requiere al menos esa huella más overhead de activaciones y KV cache, no disponible con precisión.
- GPU recomendadas: la evaluación se realizó en NVIDIA H200 SXM; el formato NVFP4 (W4A16 con escalas E4M3) está orientado a GPUs Hopper o superiores.
- Cabe en GPU consumer: no disponible; el tamaño de 47,09 GB supera la VRAM de GPUs consumer habituales (RTX 4090 con 24 GB), por lo que no cabe en una sola unidad consumer.
- Opciones de despliegue: vLLM, TensorRT-LLM y SGLang (runtimes ModelOpt NVFP4); también carga en PyTorch con `transformers` y de-cuantización a `ClefModel`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clef-2-NVFP4 | no disponible | no disponible | Backbone Top-1 90,12 %; Joint-Head 100 % (114 Qs) | Apache 2.0 | Hugging Face, 134 descargas |
| Cloudflare/clef-2 (BF16) | no disponible | no disponible | Referencia BF16 (113,87 GB) | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: KL media de 0,0820 y Top-1 de 90,12 % en el backbone frente al BF16, por lo que no es equivalente exacto al modelo original en generación de texto.
- La evaluación es limitada: solo 114 preguntas para la cabeza conjunta y 5 preguntas multimodales, insuficiente para garantizar comportamiento en dominios amplios.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; el modelo base es un transformer MoE multimodal sin datos publicados de tasas de alucinación.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Cloudflare/clef-2.
- Requiere runtimes compatibles con NVFP4 (vLLM, TensorRT-LLM, SGLang) o de-cuantización manual en PyTorch; no es un checkpoint estándar de transformers sin soporte ModelOpt.
- El recuento de parámetros no está verificado y no debe inferirse tamaño ni VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/clef-2-NVFP4
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/clef-2-NVFP4/blob/main/BENCHMARKS.md
- Datos CSV de precisión: https://huggingface.co/Xylolabs/clef-2-NVFP4/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/clef-2-NVFP4/blob/main/LICENSE
