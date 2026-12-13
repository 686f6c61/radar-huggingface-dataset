# rishabh0631/qwen3.5-4b-submission-2

## Resumen

Qwen3.5-4B — Submission 2 (FP8 Dynamic) es una versión afinada y cuantizada del modelo base Qwen/Qwen3.5-4B, publicada por el usuario rishabh0631 en Hugging Face. Se trata de un checkpoint de 4.539.265.536 parámetros totales (aproximadamente 4,54 mil millones) orientado a extracción estructurada de información, con especial énfasis en salida JSON y structured outputs. El modelo parte de la familia Qwen3.5, que combina atención clásica con capas GDN (Gated DeltaNet, un mecanismo de estado recurrente tipo Mamba), y conserva el codificador visual del modelo base, por lo que mantiene capacidades de image-text-to-text.

La contribución principal de esta publicación no es un nuevo preentrenamiento, sino un pipeline de cuantización y configuración de despliegue: el checkpoint se distribuye en formato compressed-tensors FP8_DYNAMIC (W8A8, pesos por canal y activaciones dinámicas por token), con un tamaño de repo de 5,5 GB y pesos de 5,16 GB, frente a los 8,46 GB que ocuparía en BF16. El autor documenta además una receta de serving para vLLM sobre GPUs Blackwell (SM120) y Hopper (SM90), con decodificación especulativa por n-gram y modo no-thinking horneado en la plantilla de chat.

Es relevante ahora porque ejemplifica una tendencia práctica: checkpoints pequeños (4B) cuantizados a FP8 para tareas de extracción de baja latencia y alto throughput, con instrucciones concretas de despliegue. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque conviene señalar que el repositorio no incluye información sobre el dataset de ajuste fino ni resultados de evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas de atención y GDN (Gated DeltaNet, estado recurrente tipo Mamba); incluye codificador visual |
| Parametros totales | 4.539.265.536 (aproximadamente 4,54 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 65.536 tokens en el modelo base según la receta de serving; el autor recomienda limitar a 32.768 en producción |
| Tipos de cuantizacion | FP8_DYNAMIC (W8A8, pesos per-channel y activaciones dinámicas por token) mediante compressed-tensors; lm_head, codificador visual e in_proj_a/in_proj_b de GDN en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors FP8) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-4B base: un transformer híbrido que intercala bloques de atención con capas GDN (Gated DeltaNet), un mecanismo de estado recurrente lineal que reduce el coste de memoria de la caché KV en contextos largos. Conserva además el codificador visual del modelo base, lo que explica la etiqueta image-text-to-text y la presencia de pesos multimodales en el checkpoint. Sobre esta base, el autor aplica un ajuste fino orientado a extracción estructurada y posteriormente cuantiza a FP8_DYNAMIC con compressed-tensors, manteniendo en BF16 el lm_head, el codificador visual y dos proyecciones internas de las capas GDN (in_proj_a e in_proj_b) para preservar precisión en esos componentes sensibles.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste fino ni si se emplearon técnicas de RLHF o DPO. La model card sí documenta decisiones de configuración relevantes: el modo no-thinking (etiquetas think vacías) queda fijado por defecto en chat_template.jinja y tokenizer_config.json, y generation_config.json incluye dos tokens EOS (248046 y 248044). La innovación técnica destacable es la combinación de cuantización FP8 nativa para Blackwell y Hopper con decodificación especulativa por n-gram (prompt-lookup), que el autor reporta como un 1,3–1,8× de aceleración adicional en decode a batch=1 sin pérdida de calidad a temperatura 0.

## Capacidades

- Generación de texto y conversación multi-turno en modo no-thinking por defecto.
- Extracción estructurada de información: salida JSON validada, structured outputs y json-extraction, con integración declarada para xgrammar en vLLM.
- Procesamiento de imagen y texto (image-text-to-text) gracias al codificador visual conservado del modelo base.
- Entrada de documentos, transcripciones OCR y ASR para pipelines de extracción.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: desactivado por defecto; la plantilla de chat inyecta etiquetas think vacías.

## Casos de uso

- Extracción de campos desde documentos: el modelo convierte contratos, facturas o formularios en JSON con esquema fijo, apoyándose en structured outputs y en la receta de vLLM con xgrammar para garantizar validez sintáctica.
- Procesamiento de transcripciones OCR y ASR: con --language-model-only se omite el codificador visual y se libera aproximadamente 1 GB de VRAM para caché KV, lo que permite procesar transcripciones largas de 16k–32k tokens con mayor throughput.
- Enriquecimiento de datos a gran escala: la cuantización FP8 reduce el ancho de banda de memoria de pesos de 8,46 GB a 5,16 GB, lo que abarata el coste por token en pipelines batch de extracción.
- Servicio de baja latencia para APIs de extracción: la decodificación especulativa por n-gram acelera el decode 1,3–1,8× a batch=1, adecuada para endpoints interactivos donde el usuario espera respuesta inmediata.
- Digitalización de documentos con imágenes: al conservar el codificador visual, puede recibir capturas o escaneos y devolver la información estructurada sin un pipeline OCR separado.
- Despliegue en GPUs de gama profesional: con 5,16 GB de pesos en FP8, cabe en GPUs con 16–24 GB de VRAM, lo que permite servir el modelo en estaciones de trabajo sin clúster dedicado.
- Preprocesado para sistemas RAG: extracción de metadatos y entidades de fragmentos de texto antes de indexarlos, con salida JSON consumible por el orquestador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente reporta métricas de rendimiento de serving declaradas por el autor: 1,7–2,2× de aceleración en decode por la cuantización FP8 y 1,3–1,8× adicional por decodificación especulativa n-gram a batch=1 con temperatura 0. No se aportan cifras de latencia absoluta ni de throughput en tokens por segundo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,16 GB de pesos en FP8; en BF16 serían 8,46 GB. Con caché KV en FP8 y contexto de 32.768 tokens, se recomienda un mínimo de 16 GB de VRAM para dejar margen a la caché y a los grafos CUDA.
- GPUs recomendadas: Blackwell (SM120, p. ej. RTX PRO 6000) y Hopper (SM90, p. ej. H100) para FP8 nativo en vLLM. En GPUs sin soporte FP8 nativo, la cuantización puede requerir emulación y perder parte de la ventaja.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4080, RTX 4090, RTX 5080/5090), siempre que el backend soporte compressed-tensors FP8.
- Opciones de despliegue: vLLM es el backend documentado por el autor, con la receta concreta de serving. Otros backends (llama.cpp, Ollama, TGI) no están documentados en la información disponible.
- Latencia y throughput: no se publican cifras absolutas; solo los factores relativos de aceleración mencionados en la sección anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rishabh0631/qwen3.5-4b-submission-2 | 4,54B | 32k recomendado (65k en base) | FP8_DYNAMIC | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | BF16 | No disponible en esta ficha | Hugging Face |
| Alternativas de 4B para extracción estructurada | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- No se han publicado evaluaciones de calidad: el autor afirma extracción sin pérdida ("lossless extraction quality") pero no aporta benchmarks que lo respalden.
- El ajuste fino está orientado a extracción estructurada; su rendimiento en tareas generales de conversación o razonamiento puede degradarse respecto al modelo base.
- El modo no-thinking está fijado por defecto; forzar el modo thinking requiere modificar la plantilla de chat y no está documentado.
- Idiomas soportados no declarados: no hay garantía de calidad fuera del inglés sin evaluación previa.
- Riesgo de alucinación inherente a modelos de 4B, especialmente en extracción de campos ausentes en el documento; se recomienda validación de esquema y temperatura 0.
- La cuantización FP8 depende del soporte del backend y del hardware; en GPUs sin FP8 nativo el rendimiento puede degradarse.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026: no hay evidencia de uso en producción ni de mantenimiento continuado.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3.5-4B antes de un despliegue comercial.
- El checkpoint conserva el codificador visual, lo que añade consumo de VRAM si no se usa --language-model-only.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishabh0631/qwen3.5-4b-submission-2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de compressed-tensors: no disponible en la información proporcionada
- Documentación de vLLM: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
