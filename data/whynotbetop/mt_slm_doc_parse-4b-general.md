# whynotBeTop/mt_slm_doc_parse-4b-general

## Resumen

mt_slm_doc_parse-4b-general es una adaptación LoRA en BF16 del modelo Qwen/Qwen3.5-4B de Alibaba, publicada por el usuario whynotBeTop bajo el identificador SN129 Document Intelligence — Scans. Su propósito es la transcripción de página a Markdown dentro del pipeline de Document Intelligence de Microtensor, un caso de uso de visión-lenguaje orientado a digitalización de documentos escaneados con estructura compleja.

El modelo parte de la arquitectura multimodal de Qwen3.5-4B, conservando el codificador visual, el tokenizador y la disposición de tensores originales, y añade un ajuste fino supervisado sobre el dataset público Microtensor Document Intelligence. El resultado es un checkpoint de tipo image-text-to-text que recibe una imagen de página y devuelve Markdown estructurado.

Es relevante como ejemplo de especialización vertical de un modelo base abierto de 4B parámetros para una tarea documental concreta, con licencia Apache 2.0 y pesos en safetensors. No obstante, la información pública disponible es muy limitada: no se detallan hiperparámetros, composición exacta del dataset ni resultados de evaluación reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen3.5-4B; adaptación LoRA en BF16 |
| Parametros totales | 4B (según el modelo base Qwen/Qwen3.5-4B; recuento no verificado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; safetensors) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, un transformer multimodal con codificador visual y proyección hacia el espacio de tokens del modelo de lenguaje. La adaptación se realizó mediante LoRA en precisión BF16 sobre el checkpoint fijado en el commit 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a, conservando la arquitectura de visión, el tokenizador y el layout de tensores originales. No se especifica el rango de LoRA, la tasa de aprendizaje ni el número de pasos.

El entrenamiento utiliza el dataset público Microtensor Document Intelligence, con anotaciones de origen y atribución por documento registradas en training/data/sources.json. No se indica el número de tokens, la composición exacta del corpus ni si se aplicaron etapas de RLHF o DPO. La tarea objetivo es la transcripción página a Markdown bajo un prompt específico de Document Intelligence, lo que sugiere un ajuste supervisado orientado a preservar estructura (encabezados, tablas, listas) en la salida.

## Capacidades

- Transcripción de imágenes de páginas escaneadas a Markdown estructurado.
- Procesamiento multimodal imagen-texto: entrada de imagen más prompt, salida de texto.
- Reconocimiento de estructura documental (encabezados, párrafos, listas y tablas) según el prompt de Microtensor Document Intelligence.
- Generación de texto condicionada a contexto visual.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión adicional o audio: no disponible.

## Casos de uso

- Digitalización de archivos escaneados: el modelo convierte páginas de PDF o imágenes en Markdown estructurado, adecuado para pipelines de ingesta documental que necesitan preservar jerarquía de secciones.
- Extracción de tablas de informes: al transcribir a Markdown, las tablas quedan en formato reutilizable para post-procesado y carga en bases de datos.
- Construcción de corpus para RAG: la salida Markdown facilita el troceado por secciones antes de indexar en sistemas de recuperación aumentada.
- Procesamiento de documentación técnica y manuales: la transcripción preserva listas y encabezados, útil para generar documentación navegable a partir de escaneos.
- Automatización de back-office: integración en flujos de captura de facturas, albaranes o formularios para convertir imágenes en texto estructurado revisable.
- Preparación de datasets de visión-lenguaje: la salida Markdown sirve como etiqueta de referencia para entrenar o evaluar otros modelos de parsing documental.
- Migración de archivos físicos a bases de conocimiento: conversión por lotes de escaneos a Markdown para wikis internas o repositorios de documentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a mediciones locales en training/runs/ y señala que la evaluación de red se realiza con un conjunto oculto separado, sin cifras públicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 9,3 GB en BF16, lo que orienta a un despliegue en GPU con al menos 12-16 GB de VRAM en precisión completa, aunque el dato no está confirmado.
- GPU recomendadas: no disponible; por tamaño del modelo base, cabría esperar GPUs de gama media-alta (RTX 4090, A10, L4) o superiores (A100, H100) para mayor throughput.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 16 GB o más, sujeto a verificación con los pesos reales.
- Opciones de despliegue: no disponible; al ser un modelo multimodal en safetensors, requeriría frameworks compatibles con Qwen3.5 (por ejemplo, transformers con soporte de visión) y no se documenta soporte para llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_doc_parse-4b-general | 4B (no verificado) | no disponible | imagen-texto | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | imagen-texto | no disponible en la información | Hugging Face |
| Alternativas de parsing documental | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: la model card declara únicamente inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Sesgos: no se documentan análisis de sesgo; al derivar de un modelo base entrenado con corpus web, puede heredar sesgos de representación.
- Alucinación: en tareas de transcripción, el modelo podría generar contenido no presente en la imagen; no se reportan métricas de fidelidad.
- Evaluación: no hay resultados públicos reproducibles; las mediciones locales y la evaluación oculta no permiten validar el rendimiento en producción.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B y del dataset Microtensor.
- Madurez: el repositorio registra 0 descargas y 0 likes, y fue creado recientemente; no hay evidencia de uso en producción ni mantenimiento continuado.
- Contexto: se desconoce la longitud máxima de contexto, lo que limita planificar el procesamiento de páginas densas o documentos de varias páginas.

## Enlaces

- Hugging Face: https://huggingface.co/whynotBeTop/mt_slm_doc_parse-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset Microtensor Document Intelligence: no disponible (referenciado en la model card sin enlace público)
- Paper, blog o demo: no disponible
