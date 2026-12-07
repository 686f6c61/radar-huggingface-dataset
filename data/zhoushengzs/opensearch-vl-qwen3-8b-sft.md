# zhoushengzs/OpenSearch-VL-qwen3-8b-sft

## Resumen

OpenSearch-VL-qwen3-8b-sft es un ajuste fino supervisado (SFT) del modelo multimodal Qwen3-VL-8B-Instruct, publicado por el usuario zhoushengzs en Hugging Face. El modelo parte de la familia Qwen3-VL, desarrollada por Alibaba Qwen, y está orientado a tareas de imagen-texto-a-texto (image-text-to-text), es decir, razonamiento visual y generación de texto condicionada por imágenes. El entrenamiento se realizó con LLaMA-Factory en modalidad full fine-tuning sobre 8 GPUs, con 2 épocas y un learning rate de 2e-05.

El checkpoint cuenta con 8.767.123.696 parámetros (aproximadamente 8,77 mil millones) y un tamaño de repositorio de 17,5 GB en formato safetensors. La model card es en gran medida auto-generada por el Trainer y no documenta la composición del dataset de entrenamiento, los idiomas soportados ni los casos de uso previstos, por lo que gran parte de la información técnica debe inferirse del modelo base. La licencia declarada es "other", heredada presumiblemente de Qwen3-VL-8B-Instruct, sin que el autor detalle términos adicionales.

La relevancia de esta ficha es doble: por un lado, documenta un fine-tuning concreto de un modelo multimodal de 8B con resultados de validación (loss 0,3167); por otro, advierte de una nota de compatibilidad relevante, ya que los pesos son idénticos byte a byte a los de otro repositorio (yutchina02/OpenSearch-VL-qwen3-8b) y solo se adaptaron los metadatos JSON para cargar en transformers 4.57.1, sglang 0.5.5 y mbridge 0.15.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL); vision-language model |
| Parametros totales | 8.767.123.696 (~8,77B) |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (repo en safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo (full fine-tuning, no LoRA) de Qwen/Qwen3-VL-8B-Instruct, un modelo de la familia Qwen3-VL que combina un codificador visual con un modelo de lenguaje para tareas image-text-to-text. El entrenamiento se llevó a cabo con LLaMA-Factory sobre 8 dispositivos en modo multi-GPU, con un batch total de 64 (batch 1 × 8 GPUs × 8 pasos de acumulación de gradiente), optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler coseno con warmup del 5 % y 2 épocas completas (1.640 pasos). La seed fue 42. El framework registrado es Transformers 5.2.0, PyTorch 2.10.0+cu128, Datasets 4.0.0 y Tokenizers 0.22.2.

Los resultados de validación muestran una loss de 0,3103 en la época 1 y 0,3167 en la época 2, con una loss de entrenamiento que baja de 0,2246 a 0,1075, lo que sugiere cierto sobreajuste al final del entrenamiento. No se documenta la composición del dataset, el número de tokens de entrenamiento, ni si hubo RLHF/DPO adicional. Una innovación destacable, aunque ajena al entrenamiento en sí, es la nota de compatibilidad: los pesos y el tokenizer.json son idénticos byte a byte a los de yutchina02/OpenSearch-VL-qwen3-8b (commit 57dfa1dcac43443dfc50c32d80f47ac9c8c493b8), y solo se adaptaron los layouts de metadatos JSON (config.json, tokenizer_config.json, preprocessor_config.json, video_preprocessor_config.json, processor_config.json) mediante prepare_sft_compat.py para que el checkpoint cargue directamente en transformers==4.57.1, sglang==0.5.5 y mbridge==0.15.1 (entorno RL RECOIL v2) sin conversión manual.

## Capacidades

- Generación de texto condicionada por imágenes (image-text-to-text), heredada de Qwen3-VL-8B-Instruct.
- Razonamiento visual: descripción de imágenes, respuesta a preguntas sobre contenido visual y tareas de comprensión multimodal.
- Procesamiento de vídeo, según la presencia de video_preprocessor_config.json en el repositorio.
- Conversación multi-turno en formato conversational, tal como indica la etiqueta del repositorio.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y con el ecosistema transformers.
- Capacidades de tool calling y function calling: no disponible en la información proporcionada (probablemente heredadas del modelo base, pero no confirmadas).
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos escaneados: el modelo puede recibir una imagen de un documento y generar texto estructurado (extracción de campos, resumen), aprovechando su naturaleza image-text-to-text y su fine-tuning sobre un dataset no documentado que podría estar orientado a este tipo de tareas.
- Búsqueda visual o "OpenSearch" semántica: dado el nombre del modelo (OpenSearch-VL), es plausible su uso en pipelines de búsqueda que combinan consultas textuales con imágenes, generando descripciones o respuestas a partir de resultados visuales.
- Asistencia en atención al cliente con imágenes: el modelo puede gestionar conversaciones multi-turno donde el usuario adjunta capturas o fotos, respondiendo en formato conversational.
- Moderación de contenido visual: clasificación y descripción de imágenes para detectar contenido inapropiado, usando la salida de texto del modelo como señal.
- Anotación automática de datasets visuales: generación de descripciones y etiquetas para imágenes en procesos de curación de datos, aprovechando el fine-tuning sobre un dataset específico (no documentado).
- Integración en entornos de RL o agentes: gracias a la compatibilidad declarada con sglang 0.5.5 y mbridge 0.15.1 (RECOIL v2), el modelo puede desplegarse como política en entornos de reinforcement learning con observaciones visuales.
- Prototipado rápido en transformers: al cargar directamente en transformers 4.57.1 sin conversión manual, es adecuado para experimentos de investigación que requieran un checkpoint multimodal de 8B listo para usar.

## Benchmarks y rendimiento

La model card declara un model-index con la estructura `{"name": "model", "results": []}`, es decir, sin resultados de benchmarks publicados. Los únicos datos de rendimiento disponibles son las losses de entrenamiento y validación:

| Metrica | Epoca 1 (paso 820) | Epoca 2 (paso 1640) |
|---|---|---|
| Training loss | 0,2246 | 0,1075 |
| Validation loss | 0,3103 | 0,3167 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de ~8,77B parámetros en safetensors (fp16/bf16), se necesitan aproximadamente 17,5 GB solo para los pesos, más memoria para el codificador visual, el KV cache y activaciones; en la práctica, se recomienda al menos 24-32 GB de VRAM en fp16.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) para despliegue en fp16/bf16; RTX 4090 (24 GB) puede ser ajustada y requerir cuantización o técnicas de offloading.
- ¿Cabe en consumer GPU? En fp16 es probable que no quepa cómodamente en GPUs de 16 GB; en GPUs de 24 GB (RTX 3090/4090) puede requerir cuantización (no se publican pesos GGUF en el repositorio).
- Opciones de despliegue: transformers (versión 4.57.1 confirmada por el autor), sglang 0.5.5 y mbridge 0.15.1 (entorno RECOIL v2). vLLM, llama.cpp, Ollama y TGI: no disponible en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OpenSearch-VL-qwen3-8b-sft (este) | ~8,77B | no disponible | other | Hugging Face, safetensors | Fine-tuning SFT de Qwen3-VL-8B-Instruct; pesos idénticos a yutchina02/OpenSearch-VL-qwen3-8b |
| Qwen/Qwen3-VL-8B-Instruct | ~8B (no confirmado en esta ficha) | no disponible | no disponible | Hugging Face | Modelo base oficial de Alibaba Qwen; sin fine-tuning específico |
| yutchina02/OpenSearch-VL-qwen3-8b | ~8,77B | no disponible | no disponible | Hugging Face | Checkpoint original con pesos idénticos byte a byte; commit 57dfa1dc |

No se dispone de datos de rendimiento comparativo (benchmarks) para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card es auto-generada y no documenta el dataset de entrenamiento, los idiomas soportados ni los usos previstos; la evaluación de idoneidad es limitada.
- Riesgo de sobreajuste: la loss de entrenamiento baja de 0,2246 a 0,1075 mientras la de validación sube ligeramente de 0,3103 a 0,3167 entre épocas.
- Riesgo de alucinación inherente a los modelos de lenguaje y visión-lenguaje; no se han publicado evaluaciones de fidelidad.
- Licencia "other": no se especifican términos de uso comercial; es necesario consultar la licencia del modelo base Qwen3-VL-8B-Instruct antes de un uso en producción.
- Los pesos son idénticos byte a byte a los de yutchina02/OpenSearch-VL-qwen3-8b; este repositorio solo adapta metadatos JSON, por lo que no debe considerarse un modelo distinto en cuanto a comportamiento.
- Sin datos publicados sobre sesgos, limitaciones de contexto o rendimiento multilingüe.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Compatibilidad confirmada solo con transformers 4.57.1, sglang 0.5.5 y mbridge 0.15.1; otras versiones pueden requerir conversión manual.

## Enlaces

- Hugging Face: https://huggingface.co/zhoushengzs/OpenSearch-VL-qwen3-8b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio con pesos idénticos: https://huggingface.co/yutchina02/OpenSearch-VL-qwen3-8b
- LLaMA-Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- sglang: https://github.com/sgl-project/sglang
- mbridge: no disponible
- Paper, blog o demo adicionales: no disponible en la información proporcionada
