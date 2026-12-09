# rohanarun/gemma4-e4b-sam3-seg-smpo

## Resumen

Gemma 4 E4B SAM3 Seg SMPO es un ajuste fino de `google/gemma-4-E4B-it` orientado a segmentación de instancias de vocabulario abierto. El modelo recibe una imagen y una etiqueta textual (por ejemplo, "cat") y devuelve una lista JSON de instancias, cada una con etiqueta, caja delimitadora y polígono con coordenadas enteras normalizadas al rango [0, 1000]. Lo desarrolla el usuario `rohanarun` como participación en la competición WhiteCircle Halo (pista `ft-gemma`), usando el pipeline Halo de post-entrenamiento de modelos visión-lenguaje.

El modelo parte de la arquitectura Gemma 4 E4B con 7.941.100.874 parámetros totales y se distribuye en formato safetensors dentro de un repositorio de 15,9 GB. La innovación principal no está en la arquitectura base, sino en el procedimiento de post-entrenamiento en dos etapas: un SFT con LoRA seguido de una optimización de preferencias SMPO con recompensas verificables basadas en IoU de máscaras y asignación húngara. Esto permite que un modelo generativo de texto produzca polígonos de segmentación directamente como tokens, sin cabeza de segmentación dedicada.

Su relevancia actual radica en que demuestra que un VLM conversacional puede adquirir capacidades de segmentación de instancias mediante ajuste fino y optimización de preferencias, con mejoras medibles frente al modelo base en métricas de solapamiento (mIoU de 0,0563 a 0,3023) y en la tasa de salidas con formato válido (de 0,22 a 0,92). El modelo está pensado para investigación y experimentación, no como producto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Gemma 4 E4B |
| Parametros totales | 7.941.100.874 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento usó `max_length=4096`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Gemma (licencia de Google para la familia Gemma) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del checkpoint base `google/gemma-4-E4B-it`, un transformer multimodal que procesa imágenes y texto y genera texto. Sobre esa base se aplicó un pipeline Halo en dos etapas. La primera etapa fue un SFT con LoRA (`r=32`, `alpha=64` sobre `q_proj`, `k_proj`, `v_proj` y `o_proj`), 3 épocas (1.335 pasos), tasa de aprendizaje 2e-4 con schedule coseno, `max_length=4096` y atención en modo eager, sobre el dataset `rohanarun/gemma4-sam3-seg-sft` (4.173 filas). Los datos de segmentación se generaron mediante destilación de polígonos con SAM 3 sobre OpenImages V7.

La segunda etapa aplicó SMPO (una variante de optimización de preferencias) sobre 80 prompts del modelo SFT: se muestrearon K=8 rollouts por prompt y se puntuaron con una recompensa compuesta verificable `0.20 * R_format + 0.60 * R_iou + 0.20 * R_count`. Se conservaron 48 pares de preferencia filtrados por margen (`rohanarun/gemma4-sam3-seg-smpo`), se fusionó el LoRA de la etapa 1 y se entrenó 1 época (6 pasos, `beta=1.0`, `chosen_sft_ratio=0.75`, `lr=5e-6`, `train_loss=1.238`, `eval_loss=1.045`) en una NVIDIA H200 de 141 GB. Finalmente se fusionó el adaptador de la etapa 2 en los pesos completos.

La innovación técnica destacable es la representación de polígonos como tokens nativos en JSON con coordenadas enteras en [0, 1000], junto con el uso de recompensas verificables basadas en IoU de máscaras y asignación húngara para la optimización de preferencias. El modelo también aprende a devolver `[]` cuando el concepto solicitado no está presente, lo que se refleja en una tasa de falsos positivos de 0,0000 sobre los ejemplos negativos duros de validación.

## Capacidades

- Segmentación de instancias de vocabulario abierto: dado un concepto textual, devuelve todas las instancias presentes en la imagen.
- Generación de polígonos en formato JSON con coordenadas normalizadas a [0, 1000], aptos para rasterización directa.
- Detección de cajas delimitadoras (`box_2d`) junto con cada polígono.
- Rechazo explícito de conceptos ausentes devolviendo una lista vacía `[]`.
- Conversación multimodal multi-turno (hereda la interfaz image-text-to-text de Gemma 4 E4B-it).
- Conteo de instancias: la métrica `count_exact_acc` indica que acierta el número exacto de instancias en el 56 % de los casos de validación.
- No se documentan en la información disponible capacidades de tool calling, agentes, audio o modo de razonamiento explícito.

## Casos de uso

- Anotación semiautomática de datasets: el modelo genera polígonos en JSON que pueden rasterizarse y revisarse por humanos, reduciendo el coste de etiquetado de instancias en imágenes nuevas con conceptos definidos en lenguaje natural.
- Búsqueda visual por concepto: dada una consulta textual como "semáforo" o "perro", el modelo devuelve las regiones correspondientes, lo que permite indexar imágenes por objetos presentes sin un detector especializado por clase.
- Edición de imágenes asistida: los polígonos devueltos pueden usarse como máscaras para recorte, borrado o sustitución de objetos en herramientas de edición, ya que las coordenadas están normalizadas y son directamente convertibles a píxeles.
- Control de calidad en pipelines de visión: integrado como verificador de presencia y localización de objetos, por ejemplo para comprobar que un producto aparece en la imagen de un catálogo o que un elemento de seguridad está visible.
- Investigación en segmentación generativa: sirve como referencia reproducible para estudiar cómo el ajuste fino y la optimización de preferencias afectan a la calidad de máscaras en un VLM, con métricas y datasets publicados.
- Prototipado de robótica y percepción: para tareas donde se necesita localizar un objeto descrito en lenguaje natural y obtener su contorno aproximado, el modelo ofrece una vía de bajo coste de integración frente a pipelines con detector más segmentador separados.
- Análisis de imágenes médicas o industriales de dominio acotado: tras un ajuste fino adicional sobre el mismo esquema de polígonos, el modelo podría adaptarse a conceptos específicos del dominio, aunque los resultados actuales no garantizan precisión clínica.

## Benchmarks y rendimiento

Evaluación determinista (`seed=42`, decodificación greedy con `temperature=0.0`, rejilla de rasterización de 256×256) sobre los primeros 50 ejemplos del conjunto de validación `rohanarun/gemma4-sam3-seg-val` (37 positivos y 13 negativos duros):

| Metrica | Base (`google/gemma-4-E4B-it`) | Stage-1 SFT (`checkpoint-1335`) | Stage-2 SMPO (este modelo) | Delta SMPO vs Base |
|---|---:|---:|---:|---:|
| `mIoU` (union-mask) | 0,0563 | 0,2911 | **0,3023** | +0,2460 (5,37×) |
| `cIoU` (cumulative) | 0,0844 | 0,3324 | **0,3741** | +0,2897 (4,43×) |
| `hungarian_mIoU` (instance) | 0,0427 | 0,2656 | **0,2721** | +0,2294 (6,38×) |
| `neg_fpr` (menor es mejor) | 0,2308 | 0,0000 | **0,0000** | -0,2308 |
| `neg_tnr` | 0,7692 | 1,0000 | **1,0000** | +0,2308 |
| `format_valid_rate` | 0,2200 | **0,9400** | 0,9200 | +0,7000 |
| `count_exact_acc` | 0,2400 | 0,5400 | **0,5600** | +0,3200 |
| `mean_reward` | 0,2489 | **0,6058** | 0,6057 | +0,3568 |

La etapa SMPO mejora sobre el SFT en `mIoU` (+0,0112), `cIoU` (+0,0417), `hungarian_mIoU` (+0,0066) y `count_exact_acc` (+0,0200), manteniendo la tasa de falsos positivos en 0,0000 sobre negativos duros. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 16 GB solo para pesos, más memoria para activaciones y caché KV; con `device_map="auto"` puede repartirse entre varias GPU.
- GPU recomendadas: NVIDIA H100 (80 GB) y H200 (141 GB) son las usadas en el entrenamiento; para inferencia, una A100 de 40 GB o 80 GB es suficiente en bf16.
- GPU de consumo: una RTX 4090 de 24 GB podría alojar los pesos en bf16 con cuantización o reparto, aunque no se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ) en la información disponible.
- Opciones de despliegue: la model card solo documenta uso con `transformers` (`AutoModelForImageTextToText` y `AutoProcessor`, con `attn_implementation="eager"`). No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La generación se limita a `max_new_tokens=1024` en el ejemplo de uso, lo que da una cota superior del coste por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B SAM3 Seg SMPO (este modelo) | 7,94 B | no disponible | Segmentación de vocabulario abierto vía VLM generativo | Gemma | Hugging Face |
| `google/gemma-4-E4B-it` (base) | 7,94 B | no disponible | VLM conversacional general | Gemma | Hugging Face |
| SAM 3 (`facebook/sam3`) | no disponible | no disponible | Segmentación dedicada con prompts | no disponible en la información | Hugging Face |

Frente al modelo base, este ajuste mejora la segmentación de forma sustancial (mIoU de 0,0563 a 0,3023) a costa de especializarse y perder generalidad conversacional. Frente a SAM 3, la ventaja es la integración en un único modelo generativo con salida JSON y diálogo multimodal, mientras que SAM 3 está diseñado específicamente para segmentación y probablemente ofrece mayor precisión en esa tarea; no se dispone de una comparación numérica directa en la información proporcionada.

## Limitaciones y advertencias

- Precisión de segmentación moderada: un `mIoU` de 0,3023 y un `hungarian_mIoU` de 0,2721 indican solapamientos bajos en términos absolutos; los polígonos son aproximados y no aptos para aplicaciones que exijan máscaras precisas.
- Tasa de formato válido del 92 %: aproximadamente 1 de cada 12 salidas no cumple el esquema JSON esperado, por lo que es necesario validar y reintentar en producción.
- Evaluación limitada: los resultados provienen de solo 50 ejemplos de validación (37 positivos y 13 negativos), lo que reduce la fiabilidad estadística de las métricas.
- Riesgo de alucinación: como modelo generativo, puede inventar instancias o etiquetas no presentes; la tasa de falsos positivos de 0,0000 se midió solo sobre 13 negativos duros.
- Idiomas soportados no documentados; el prompt de sistema de ejemplo está en inglés y no se garantiza el comportamiento en castellano.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia de Google para la familia Gemma, que incluye restricciones de uso aceptable; conviene revisarla antes de cualquier despliegue.
- Procedencia experimental: es un modelo de competición con 0 descargas y 0 likes en el momento de la consulta, sin mantenimiento documentado.
- Dependencia de `attn_implementation="eager"`: la model card especifica este modo, lo que puede limitar optimizaciones de atención en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohanarun/gemma4-e4b-sam3-seg-smpo
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- LoRA de la etapa 1 (SFT): https://huggingface.co/rohanarun/gemma4-e4b-sam3-seg-sft
- Dataset SFT: https://huggingface.co/datasets/rohanarun/gemma4-sam3-seg-sft
- Dataset SMPO: https://huggingface.co/datasets/rohanarun/gemma4-sam3-seg-smpo
- Dataset de validación: https://huggingface.co/datasets/rohanarun/gemma4-sam3-seg-val
- Repositorio Halo: https://github.com/whitecircle/halo
- SAM 3 (unsloth): https://huggingface.co/unsloth/sam3.1
