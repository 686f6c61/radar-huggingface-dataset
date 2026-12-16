# vllm-sr/d3.1-nano

## Resumen

d3.1-nano es un modelo de decisión multimodal de 2,21B parámetros desarrollado por el equipo de vLLM Semantic Router. A diferencia de los modelos generativos convencionales, no produce texto: recibe un estado (texto o JSON, opcionalmente acompañado de imágenes y vídeos) junto con una batería de preguntas y devuelve, en una sola llamada, una probabilidad para cada opción de respuesta. Soporta tres tipos de decisión: elección entre opciones (choice), sí/no (yes/no) y puntuación en escala (score).

El modelo está construido sobre Qwen/Qwen3.5-2B como base afinada y añade un codificador visual de 0,33B parámetros, lo que le permite procesar múltiples imágenes y vídeos por petición. Su relevancia actual radica en que cubre una capa de enrutamiento y clasificación que normalmente se resuelve con modelos generativos grandes y costosos: al no generar texto, la latencia y el coste por decisión son sensiblemente menores, y la API `system_one` permite formular varias preguntas sobre el mismo input en un único forward pass por pregunta.

Se distribuye con licencia Apache-2.0, en formato safetensors, con código personalizado (`trust_remote_code=True`) y compatibilidad con la librería transformers (versión 5.17.0) y con vLLM Semantic Router.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con capas de atención lineal (base Qwen3.5-2B) más codificador visual de 0,33B |
| Parámetros totales | 2.213.241.664 (2,21B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (avisos de terceros en NOTICE) |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-2B |
| Tipo de pipeline | zero-shot-classification / decision-model |
| Entradas | Texto o JSON, más imágenes (PNG, JPEG, WebP) y vídeos (MP4, WebM, MOV, MKV) |
| Tipos de decisión | Choice, Yes/No (noul), Score |
| Resolución de imagen | Hasta 1,6 megapíxeles por imagen |
| Muestreo de vídeo | 2 fps, máximo 32 fotogramas por vídeo, hasta 0,2 megapíxeles por fotograma |

## Arquitectura y entrenamiento

d3.1-nano parte de Qwen/Qwen3.5-2B, un transformer de 2B parámetros, y le incorpora un codificador visual de 0,33B parámetros para dar soporte multimodal. La model card menciona capas de atención lineal y recomienda instalar `flash-linear-attention` para obtener kernels rápidos en GPU, lo que sugiere una arquitectura híbrida con atención lineal en parte de las capas. El modelo no es un generador de texto: expone la interfaz `system_one`, que recibe un estado y un diccionario de preguntas tipificadas y devuelve probabilidades por opción, ejecutando un forward pass independiente por cada pregunta sobre el mismo input.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card sí documenta que el modelo se evaluó con el kit oficial del Jev Decision Index 0.3 sobre los pesos liberados, con 140.178 peticiones públicas respondidas y ninguna sin soporte. El procesamiento multimodal fija límites concretos: imágenes leídas hasta 1,6 MP y vídeos muestreados a 2 fps con un máximo de 32 fotogramas de hasta 0,2 MP cada uno; todas las preguntas de una petición ven todas las imágenes y vídeos adjuntos.

## Capacidades

- Clasificación zero-shot en tres modalidades de decisión: elección entre opciones (choice), sí/no (noul) y puntuación en escala (score).
- Devuelve probabilidades calibradas por opción en lugar de texto generado.
- Procesamiento de múltiples preguntas sobre el mismo input en una sola llamada, con un forward pass por pregunta.
- Entrada multimodal: texto o JSON, más varias imágenes por petición (PNG, JPEG, WebP) y varios vídeos (MP4, WebM, MOV, MKV).
- Imágenes aceptadas como rutas locales, URLs HTTP(S), objetos PIL o data URLs base64.
- Vídeos aceptados como rutas locales, URLs HTTP(S), data URLs base64 o arrays de fotogramas.
- Enrutamiento y clasificación para sistemas de router semántico (integración con vLLM Semantic Router).
- Compatibilidad de API con d3-nano: misma interfaz `system_one`, mismo pipeline y mismas opciones de runtime; solo cambia el nombre del modelo.
- No dispone de generación de texto, tool calling ni modo de razonamiento explícito (etiquetas think), según la información disponible.

## Casos de uso

- Enrutamiento de peticiones en atención al cliente: el modelo recibe el texto del ticket y un conjunto de preguntas de tipo choice con las categorías del equipo (devoluciones, facturación, técnico) y devuelve la probabilidad de cada categoría, permitiendo derivar el ticket con un umbral de confianza configurable.
- Clasificación de documentos con evidencia visual: en una petición se adjunta una imagen de factura o recibo y se formulan preguntas de tipo noul y choice (¿aparece el producto?, ¿cómo se pagó?), aprovechando que todas las preguntas ven la imagen.
- Moderación y filtrado de contenido: preguntas de tipo yes/no y score sobre texto de usuario para asignar niveles de riesgo o urgencia sin generar texto, lo que reduce el coste frente a un modelo generativo.
- Análisis de vídeo para control de calidad o vigilancia: muestreo a 2 fps con hasta 32 fotogramas permite responder preguntas de elección sobre dirección de movimiento, cambios de color o presencia de objetos en clips cortos.
- Evaluación de relevancia en pipelines de recuperación (RAG): puntuar pares consulta-documento con preguntas de tipo score para reordenar resultados antes de pasarlos a un modelo generador.
- Automatización de triaje en soporte técnico: combinar en una sola llamada preguntas de urgencia (score), presencia de recibo (noul) y equipo responsable (choice) sobre el mismo estado, obteniendo todas las respuestas con sus probabilidades.
- Integración como router semántico en producción: sustituir d3-nano por d3.1-nano cambiando solo el nombre del modelo en vLLM Semantic Router, sin modificar el pipeline ni las opciones de runtime.

## Benchmarks y rendimiento

| Benchmark | d3.1-nano | d3-nano | Notas |
|---|---|---|---|
| Jev Decision Index 0.3 (suite pública) | 62,96 | 42,2 | +20,8; medido con el kit oficial sobre los pesos liberados |
| Jev Decision Index vision board 0.3 (suite pública) | 60,07 | No disponible | Evaluación interna |
| Perception Test (vídeo QA múltiple choice) | 65,2 | No disponible | Evaluación interna |

La model card indica que la puntuación oficial del tablero está pendiente. En la suite pública del Jev Decision Index 0.3, d3.1-nano supera a d3-nano en las cinco áreas evaluadas, con mejoras que van de +14,0 en retrieval a +32,0 en arts. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar de modelos generativos en la información disponible, lo cual es coherente con que el modelo no genere texto.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 4,4 GB de pesos, más overhead de activaciones y del codificador visual; se recomienda al menos 8-10 GB de VRAM para texto y más si se procesan imágenes o vídeos.
- En cuantización de 8 bits el peso rondaría los 2,2 GB; en 4 bits, aproximadamente 1,1 GB, aunque no se documentan variantes cuantizadas oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con múltiples peticiones concurrentes; RTX 4090 o RTX 3090 para desarrollo y cargas moderadas.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en precisión reducida; en 4 bits podría caber en GPUs de 6-8 GB.
- Opciones de despliegue: transformers (versión 5.17.0) con `trust_remote_code=True`, pipeline `decision`, y vLLM Semantic Router. No se documentan soportes para llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card recomienda `flash-linear-attention` para acelerar las capas de atención lineal en GPU, lo que sugiere que el rendimiento depende notablemente de disponer de esos kernels.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d3.1-nano | 2,21B (incluye 0,33B visión) | No disponible | Decisión multimodal (texto, imagen, vídeo) | Apache-2.0 | Hugging Face |
| d3-nano | No disponible | No disponible | Decisión (predecesor, misma API) | No disponible | Hugging Face |
| Qwen3.5-2B (base) | 2B | No disponible | Generativo de texto | No disponible | Hugging Face |

La comparación más directa es con d3-nano, su predecesor en la familia Decision 3.0: d3.1-nano mantiene la misma API `system_one` y el mismo pipeline, pero mejora la suite pública del Jev Decision Index de 42,2 a 62,96 y añade capacidades de visión y vídeo que d3-nano no documenta. Frente a Qwen3.5-2B, del que hereda la arquitectura, d3.1-nano no genera texto sino que devuelve probabilidades por opción, lo que lo hace adecuado para tareas de clasificación y enrutamiento y no para generación abierta. No se dispone de información sobre otros modelos de decisión comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: cualquier caso de uso que requiera una respuesta redactada necesita un modelo generativo adicional.
- No se documentan los idiomas soportados; la model card está en inglés y no hay evidencia de rendimiento multilingüe.
- La longitud de contexto no está publicada, lo que dificulta planificar peticiones con estados largos.
- Los límites multimodales son estrictos: imágenes hasta 1,6 MP, vídeos a 2 fps con máximo 32 fotogramas y 0,2 MP por fotograma; entradas que excedan estos límites se reescalarán o submuestrearán.
- Las puntuaciones de visión (60,07) y de Perception Test (65,2) son evaluaciones internas, no verificadas por un tablero público; la puntuación oficial del Jev Decision Index está pendiente.
- Requiere `trust_remote_code=True` y código personalizado, lo que implica revisar el código del repositorio antes de desplegarlo en producción.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse los avisos de terceros recogidos en el archivo NOTICE.
- No se han publicado datos sobre sesgos, tasas de alucinación ni calibración de probabilidades fuera de las suites citadas.
- El rendimiento en GPU depende de instalar `flash-linear-attention`; sin esos kernels, las capas de atención lineal pueden ser más lentas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vllm-sr/d3.1-nano
- Dataset de resultados del Jev Decision Index: https://huggingface.co/datasets/vllm-sr/d3.1-nano-decision-index
- Repositorio de vLLM Semantic Router: https://github.com/vllm-project/semantic-router
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
