# OpenTensorLab/Qwen3.5-4B-Signature

## Resumen

Qwen3.5-4B-Signature es un modelo de visión-lenguaje especializado en la detección y verificación de firmas en documentos, desarrollado por OpenTensorLab mediante un ajuste fino (fine-tuning) supervisado sobre el modelo base Qwen/Qwen3.5-4B. Está diseñado para resolver un problema concreto del procesamiento documental: localizar firmas en formularios, contratos y comprobantes, atribuirlas a un rol concreto (Director, Secretario, Solicitante, etc.) y devolver las coordenadas delimitadoras en un esquema JSON determinista validado con Pydantic.

El modelo forma parte de una familia de checkpoints que incluye variantes de 9B y 4B, con versiones fusionadas en BF16, adaptadores LoRA y una versión cuantizada W4A16 para el modelo de 9B. Esta ficha cubre específicamente el checkpoint de 4B fusionado en BF16, orientado a escenarios de baja latencia y VRAM limitada. El ajuste se realizó con Unsloth sobre el dataset OpenTensorLab/signature-detection-sft.

La relevancia actual del modelo radica en su enfoque en la salida estructurada y en el rechazo de falsos positivos (hard-negative rejection), dos aspectos críticos para integrar modelos de visión en pipelines de automatización documental donde la alucinación de firmas inexistentes tiene consecuencias legales y operativas. El modelo se distribuye bajo licencia Apache 2.0 y es compatible con despliegues en vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), base Qwen3.5 |
| Parámetros totales | 4.659.865.088 (aproximadamente 4,66 mil millones) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (la configuración de servicio de vLLM sugiere max-model-len de 16384, pero no se confirma como contexto nativo del modelo) |
| Tipos de cuantización | BF16 (checkpoint fusionado); el adaptador asociado permite despliegues LoRA; existe variante W4A16 solo para el modelo de 9B |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-4B, un transformer multimodal de tipo visión-lenguaje que procesa pares imagen-texto. Sobre esta base, OpenTensorLab aplicó un ajuste fino supervisado (SFT) con Unsloth sobre el dataset OpenTensorLab/signature-detection-sft. El adaptador LoRA asociado al checkpoint de 4B emplea r=16 y alpha=32, y el resultado se fusionó en un checkpoint BF16 completo.

El entrenamiento cubre cuatro tareas complementarias de comprensión documental: localización positiva (positive_grounding), rechazo de falsos positivos ante roles plausibles pero ausentes (hard_negative_grounding), descubrimiento abierto de todas las firmas de una página (open_discovery) y VQA documental (pure_vqa). La innovación técnica principal es la producción de salidas JSON estrictamente conformes a un esquema Pydantic, con coordenadas delimitadoras normalizadas al rango [0, 1000] respecto a la imagen en orientación vertical. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Detección y localización de firmas en documentos con coordenadas delimitadoras normalizadas [0, 1000].
- Verificación de presencia de firma para un rol concreto (positive grounding).
- Rechazo de falsos positivos ante roles plausibles pero no firmados (hard-negative rejection), devolviendo is_present false y lista de firmas vacía.
- Descubrimiento abierto: identificación y localización de todas las firmas de una página junto con su etiqueta de rol.
- VQA documental sobre recuento de firmas e inventario de roles firmantes.
- Generación de salidas estructuradas en JSON validadas con Pydantic (campos answer, is_present, count y signatures).
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Compatibilidad con tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: el chat template admite enable_thinking, que se recomienda desactivar para estas tareas.

## Casos de uso

- Verificación de contratos y poderes notariales: el modelo comprueba si el rol requerido (por ejemplo, Administrador o Apoderado) ha firmado y devuelve la caja delimitadora exacta, lo que permite validar la presencia y posición de la firma antes de archivar el documento.
- Automatización de comprobantes y formularios multi-firmante: con open_discovery, el modelo extrae todas las firmas de una página junto con su rol, adecuado para digitalizar formularios bancarios o administrativos con varios firmantes.
- Control de calidad en pipelines de digitalización: la capacidad de hard-negative rejection evita que el sistema marque como firmados documentos que no lo están, reduciendo falsos positivos en flujos de aprobación automática.
- Extracción estructurada para integración con ERP o CRM: la salida JSON validada con Pydantic permite insertar directamente los resultados en bases de datos o sistemas de gestión documental sin postprocesado manual.
- Auditoría y cumplimiento normativo: el recuento de firmas y el inventario de roles firmantes (pure_vqa) sirven para verificar que un documento cumple los requisitos de firma exigidos por un procedimiento interno.
- Procesamiento en entornos con VRAM limitada: al tratarse de un modelo de 4,66 mil millones de parámetros, puede desplegarse en GPUs de consumo o en instancias modestas para tareas de baja latencia, según la model card.
- Enrutamiento de documentos en flujos de trabajo: la detección de si un rol concreto ha firmado permite decidir el siguiente paso de un proceso (por ejemplo, enviar a revisión legal si falta una firma).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,3 GB solo para los pesos (tamaño del repositorio), más memoria para el procesador de visión y el contexto; en la práctica se recomienda al menos 16 GB de VRAM para BF16.
- GPU recomendadas: A100, H100 o L40S para despliegues de producción; RTX 4090 (24 GB) para BF16 en una sola GPU.
- GPU de consumo: cabe en RTX 4090 y en GPUs con 16 GB o más en BF16; en GPUs con menos VRAM sería necesaria cuantización, no publicada para este checkpoint de 4B.
- Opciones de despliegue: vLLM (soportado explícitamente en la model card, con max-model-len de 16384 y prefix caching), transformers; llama.cpp, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Signature (este modelo) | 4,66 mil millones | no disponible | Detección de firmas y grounding visual documental | Apache 2.0 | Hugging Face |
| Qwen3.5-9B-Signature | no disponible | no disponible | Detección de firmas y grounding visual documental | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | Modelo multimodal generalista | no disponible | Hugging Face |

La model card recomienda el checkpoint de 9B sobre el de 4B por su mayor precisión espacial y capacidad de desambiguación de roles. El modelo de 4B se posiciona como la opción de baja latencia y VRAM restringida dentro de la misma familia.

## Limitaciones y advertencias

- Las coordenadas están normalizadas respecto a la imagen en orientación vertical; es imprescindible aplicar la transposición EXIF y rotar la imagen a 0° antes de la inferencia, según advierte la model card.
- El modelo está especializado exclusivamente en detección y verificación de firmas; su rendimiento en tareas generales de visión o texto no está documentado.
- Riesgo de alucinación en roles no presentes: aunque el entrenamiento incluye hard-negative rejection, no se han publicado métricas que cuantifiquen la tasa de falsos positivos.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se puede garantizar el comportamiento en documentos con texto en idiomas distintos del usado en el entrenamiento.
- Longitud de contexto nativa: no disponible; la configuración de vLLM con max-model-len de 16384 es una recomendación de servicio, no una especificación confirmada del modelo.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-4B.
- El modelo de 4B es menos preciso que el de 9B según la propia model card; para casos con múltiples firmantes complejos o desambiguación de roles difícil, se recomienda el checkpoint de 9B.
- No se han publicado benchmarks, por lo que la evaluación en producción debe realizarse con un conjunto de validación propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenTensorLab/Qwen3.5-4B-Signature
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenTensorLab/signature-detection-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Checkpoint recomendado de 9B: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature
- Variante cuantizada W4A16 de 9B: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature-W4A16
- Adaptador LoRA de 9B: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature-Adapter
- Adaptador LoRA de 4B: https://huggingface.co/OpenTensorLab/Qwen3.5-4B-Signature-Adapter
- Colección de la familia: https://huggingface.co/collections/OpenTensorLab/signature-detection
