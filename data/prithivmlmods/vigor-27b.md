# prithivMLmods/VIGOR-27B

## Resumen

VIGOR-27B (Vision Intelligence and Guardrail Oriented Reasoning) es un modelo multimodal denso de 27.781 millones de parámetros desarrollado por prithivMLmods, construido como ajuste fino supervisado sobre Qwen/Qwen3.8-27B. Su propósito es actuar como clasificador guardrail de seguridad visual: recibe una imagen (y opcionalmente texto) y devuelve un análisis estructurado en JSON que determina si el contenido es Safe o NSFW, con especial énfasis en ropa, exposición corporal, poses, encuadre y contexto.

El modelo resuelve un problema concreto en pipelines de moderación de contenido: la necesidad de un clasificador visual que combine descripción detallada de la escena con una decisión binaria auditable y explicable. Frente a clasificadores de imagen tradicionales, VIGOR-27B produce una justificación textual (`classification_reason`) junto a los campos `is_nsfw`, `nsfw` y `safe`, lo que facilita la revisión humana y el registro de decisiones en sistemas de cumplimiento.

Es relevante porque aplica un enfoque conservador ("when in doubt, classify as NSFW") orientado a control parental y protección de menores, y porque aprovecha la arquitectura multimodal de la familia Qwen 3.5/Qwen 3.8 con soporte de decodificación especulativa (MTP). El modelo se publica con licencia Apache 2.0 y está etiquetado como experimental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (familia Qwen 3.5, clase `Qwen3_5ForConditionalGeneration`), visión + lenguaje |
| Parámetros totales | 27.781.427.952 (27,78 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la información proporcionada (la model card menciona GGUF como destino del Standard Prompt, sin detallar variantes) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 55,6 GB) |

## Arquitectura y entrenamiento

VIGOR-27B es un modelo denso de 27,78 mil millones de parámetros basado en Qwen/Qwen3.8-27B, un modelo multimodal de la familia Qwen 3.5 (la model card usa la clase `Qwen3_5ForConditionalGeneration` para carga en Transformers). La arquitectura combina codificación visual con un decodificador de lenguaje, lo que permite razonar sobre la imagen y emitir una salida textual estructurada. El autor lo describe mediante la etiqueta "VIGOR Architecture" (Vision Intelligence and Guardrail Oriented Reasoning), que en la práctica corresponde a un ajuste fino del modelo base orientado a clasificación de seguridad visual.

El entrenamiento se presenta como un fine-tune del modelo base Qwen/Qwen3.8-27B. La información disponible no detalla el volumen de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO; estos datos figuran como no disponibles. Sí se documenta una innovación operativa: soporte de decodificación especulativa mediante MTP (multi-token prediction), y dos modos de plantilla —"Best" con thinking desactivado y "Reasoning" con thinking activado—. El modelo está diseñado para emitir JSON estrictamente válido con las claves `scene_description`, `is_nsfw`, `classification_reason`, `nsfw` y `safe`.

## Capacidades

- Clasificación binaria Safe / NSFW de imágenes con política conservadora (ante ambigüedad, clasifica como NSFW).
- Descripción visual detallada de la escena: sujeto, ropa, cobertura, exposición y pose.
- Análisis de código de vestimenta (dress-code): detección de ropa reveladora, lencería, trajes de baño sugerentes o tejidos transparentes.
- Análisis de poses, posicionamiento, encuadre y presentación potencialmente sugestiva.
- Análisis de contexto y escenario para fundamentar la decisión de seguridad.
- Detección de contenido explícito y sensible, incluyendo ilustraciones 2D/3D de tipo anime, ecchi, hentai y arte manga sexualizado.
- Salida estructurada en JSON con campos booleanos e enteros complementarios (`is_nsfw`, `nsfw`, `safe`) y justificación textual.
- Soporte de decodificación especulativa (MTP) para acelerar la generación.
- Dos modos de razonamiento: thinking desactivado (plantilla "Best") y thinking activado (plantilla "Reasoning"); la model card menciona etiquetas think para este último.
- Capacidad de conversación multimodal (pipeline image-text-to-text), aunque su uso previsto es la clasificación.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Moderación de contenido en plataformas sociales: el modelo recibe cada imagen subida y devuelve un JSON con `is_nsfw`, `nsfw` y `safe`, permitiendo bloquear o encolar automáticamente contenido sospechoso antes de la revisión humana.
- Control parental y protección de menores: integrado en pasarelas de red o apps infantiles, aplica el umbral estricto de la política (cualquier desnudez total o parcial se marca como NSFW) y registra la razón de la decisión para auditoría.
- Filtrado previo en datasets de entrenamiento: se usa para etiquetar y descartar imágenes NSFW de corpus multimodales, aprovechando la salida JSON estructurada y la descripción de escena para trazabilidad.
- Moderación de contenido generado por usuarios en apps de citas o redes de fotografía: analiza poses, encuadre y vestimenta para detectar imágenes sugestivas que incumplen las normas de la comunidad.
- Revisión de catálogos de moda y e-commerce: el análisis de dress-code y cobertura permite verificar que las imágenes de producto cumplen las políticas de exposición de la plataforma antes de publicarse.
- Enrutado en pipelines de confianza y seguridad (trust & safety): el campo `classification_reason` alimenta colas de revisión priorizada, de modo que los moderadores humanos atienden primero los casos ambiguos marcados como NSFW por política conservadora.
- Auditoría y cumplimiento: el JSON determinista y las claves complementarias (`nsfw`/`safe`) facilitan el registro de decisiones para informes de cumplimiento y la reproducibilidad de las clasificaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55,6 GB solo para los pesos (27,78 B de parámetros), más memoria para el procesador visual, caché KV y activaciones; en la práctica se recomienda un mínimo de 64 GB de VRAM.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (por ejemplo, 2× A100 40 GB o 2× RTX 4090 24 GB con reparto de capas).
- GPU de consumo: no cabe en una única RTX 4090 de 24 GB en bf16; requeriría cuantización (no documentada en la información disponible) o reparto entre varias GPU.
- Opciones de despliegue: Transformers con `device_map="auto"` y `accelerate` (documentado en la model card), con recomendación de Flash Attention 2; la model card cita text-generation-inference entre sus etiquetas y menciona GGUF para el Standard Prompt, aunque no se detallan artefactos concretos de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles. La decodificación especulativa MTP debería reducir la latencia de generación, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VIGOR-27B | 27,78 B (denso) | No disponible | Clasificación visual Safe/NSFW con JSON | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | ~27 B | No disponible | Multimodal generalista | No disponible en la información | Hugging Face |
| Clasificadores NSFW de imagen especializados | No disponible | No aplica | Clasificación binaria de imagen | Variable | No disponible en la información |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada; el único comparable documentado es el modelo base Qwen/Qwen3.8-27B, del que VIGOR-27B hereda arquitectura y escala.

## Limitaciones y advertencias

- Modelo etiquetado como experimental; no se documenta una validación con benchmarks públicos ni métricas de precisión/recall en moderación.
- Política conservadora por diseño: clasifica como NSFW ante ambigüedad, lo que puede generar falsos positivos en imágenes legítimas (playa, arte, ropa deportiva).
- Riesgo de alucinación en la descripción de escena (`scene_description`) y en la justificación (`classification_reason`), ya que son texto generado y no etiquetas verificadas.
- Solo soporta inglés; el prompt estándar y las instrucciones están en inglés, y no se documenta rendimiento en otros idiomas.
- Longitud de contexto no disponible, lo que dificulta planificar escenarios con múltiples imágenes o prompts largos.
- La model card advierte que los resultados son responsabilidad exclusiva del usuario y que el modelo debe usarse solo para investigación y clasificación de seguridad de contenido.
- Licencia Apache 2.0 permite uso comercial, pero el aviso del autor restringe el uso previsto a investigación y clasificación de seguridad; conviene revisar la compatibilidad con el caso de uso antes de producción.
- La etiqueta "uncensored" en los metadatos puede implicar menor alineación general del modelo base en conversación; no debe usarse como asistente generalista sin evaluación adicional.
- No se documentan tipos de cuantización disponibles ni artefactos GGUF concretos, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prithivMLmods/VIGOR-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Imagen de portada de la model card: https://cdn-uploads.huggingface.co/production/uploads/65bb837dbfb878f46c77de4c/gTk7pXxlqtUJ5qHlwQom5.png
