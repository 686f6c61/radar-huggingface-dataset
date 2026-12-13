# undead55/mt_slm_doc_parse-4b-general

## Resumen

SN129 Document Intelligence — Balanced es una adaptación mediante LoRA en BF16 del modelo Qwen/Qwen3.5-4B, publicada por el usuario undead55 en Hugging Face. Su propósito es la transcripción de páginas de documentos a Markdown, empleando el prompt de Microtensor Document Intelligence. El modelo conserva la arquitectura de visión original, el tokenizador y la disposición de tensores del modelo base, por lo que hereda las capacidades multimodales de Qwen3.5-4B para procesar imágenes y texto conjuntamente.

Se trata de un ajuste fino orientado a una tarea concreta de inteligencia documental: convertir imágenes de páginas en representaciones Markdown estructuradas. El pipeline declarado es image-text-to-text, lo que confirma que el modelo acepta entradas de imagen y produce texto. El repositorio ocupa 9,3 GB y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en su carácter de modelo de nicho: pocas descargas, sin métricas públicas de rendimiento y con documentación mínima. Es un ejemplo de adaptación especializada sobre un modelo base reciente, útil para quienes necesiten evaluar la viabilidad de pipelines de digitalización documental con modelos de 4B parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5-4B |
| Parámetros totales | 4B (según modelo base; recuento no verificado por el autor) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (pesos exportados en precisión completa); no se documentan otras |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una adaptación LoRA en BF16 sobre Qwen/Qwen3.5-4B, fijado al commit `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`. La adaptación conserva la arquitectura de visión original, el tokenizador y la disposición de tensores del modelo base, lo que implica que mantiene el codificador visual y el mecanismo de fusión imagen-texto de Qwen3.5-4B. No se especifica si la arquitectura interna del modelo base es transformer denso, MoE o híbrida; la información disponible no lo detalla.

El entrenamiento utiliza el dataset público Microtensor Document Intelligence, con anotaciones fuente y atribución por documento registradas en `training/data/sources.json`. No se indica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La evaluación se realizó mediante mediciones locales registradas en `training/runs/`, y el autor menciona una evaluación oculta separada para el asentamiento en red, sin publicar resultados.

## Capacidades

- Transcripción de páginas de documentos a Markdown estructurado.
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text).
- Generación de texto a partir de contenido visual.
- Capacidades heredadas del modelo base Qwen3.5-4B: razonamiento, código y matemáticas (no verificadas en esta adaptación).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio especial: no documentado.

## Casos de uso

- Digitalización de archivos administrativos: el modelo puede convertir imágenes de páginas escaneadas en Markdown estructurado, facilitando la indexación y búsqueda posterior en sistemas de gestión documental.
- Extracción de contenido de facturas y recibos: dado su entrenamiento en transcripción página a Markdown, es adecuado para transformar documentos financieros en texto procesable por pipelines de contabilidad.
- Conversión de documentación técnica a formato Markdown: útil para migrar manuales y guías en PDF o imagen a repositorios de documentación versionados.
- Procesamiento de artículos académicos: permite extraer texto y estructura de páginas de papers para su análisis o resumen automatizado.
- Alimentación de pipelines RAG: la salida en Markdown facilita la fragmentación y el embedding de documentos para sistemas de recuperación aumentada.
- Automatización de la transcripción de formularios y registros: el modelo puede transformar imágenes de formularios en texto estructurado para su validación y almacenamiento.
- Preprocesamiento en flujos de accesibilidad: conversión de documentos visuales a texto legible por lectores de pantalla y herramientas de asistencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona mediciones locales en `training/runs/` y una evaluación oculta separada, pero no se proporcionan cifras en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 9,3 GB en BF16, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos completos.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo base (4B), cabría esperar compatibilidad con GPU de gama alta consumer, pero no se confirma.
- ¿Cabe en GPU consumer?: no confirmado; el tamaño de pesos en BF16 (9,3 GB) sugiere que podría requerir GPUs con 12 GB o más de VRAM, aunque no se documenta.
- Opciones de despliegue: no disponible en la información proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| undead55/mt_slm_doc_parse-4b-general | 4B | no disponible | Apache 2.0 | Hugging Face | Adaptación LoRA para transcripción documental |
| Qwen/Qwen3.5-4B | 4B | no disponible | no disponible | Hugging Face | Modelo base multimodal |
| Alternativas de transcripción documental | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables |

No se dispone de información suficiente para comparar con alternativas de la misma categoría en términos de rendimiento o benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen3.5-4B, podría heredar sesgos del modelo base, pero no se especifica.
- Riesgo de alucinación: no evaluado; en tareas de transcripción, existe riesgo de generar contenido no presente en la imagen.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de inglés; la longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se desconoce si el modelo base impone restricciones adicionales.
- Caveats para producción: sin benchmarks públicos, sin métricas de evaluación visibles y con documentación mínima; se recomienda validación exhaustiva antes de desplegar en entornos reales.
- El recuento de parámetros no está verificado por el autor; el tamaño de pesos no debe inferirse del recuento.

## Enlaces

- [Hugging Face: undead55/mt_slm_doc_parse-4b-general](https://huggingface.co/undead55/mt_slm_doc_parse-4b-general)
- [Modelo base: Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
