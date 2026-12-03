# notnotsamuel/mistral-multimodal-embed-1B-MLX

## Resumen

Mistral Multimodal Embed 1B MLX es una conversión a MLX del modelo multimodal de embeddings `mistralai/mistral-multimodal-embed-1B` de Mistral AI, publicada por el usuario notnotsamuel. El modelo original, conocido internamente como Clipstral, es un codificador de embeddings que proyecta texto, imágenes y vídeo a un mismo espacio vectorial compartido de 1.024 dimensiones, con vectores normalizados en L2 en formato float32. Esta versión permite ejecutar la inferencia nativa en Apple Silicon a través del framework MLX y el backend Metal.

La relevancia de esta ficha radica en que ofrece presets cuantizados (4, 6 y 8 bits, además de FP16) que reducen el peso desde 2,48 GB en FP16 hasta 821 MB en 4 bits, lo que hace viable el despliegue de un modelo multimodal de recuperación en equipos Mac con memoria unificada. La arquitectura incluye tres torres diferenciadas: texto, visión espacial y visión temporal (para vídeo).

El modelo base resuelve tareas de recuperación imagen-texto y vídeo-texto, extracción de características y búsqueda semántica multimodal. La licencia Apache 2.0 del modelo original se mantiene en esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con torres de texto, visión espacial y visión temporal (Clipstral) |
| Parametros totales | 1B (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine weight-only en grupos de 64: 4-bit, 6-bit, 8-bit y FP16 |
| Idiomas soportados | multilingüe (etiqueta del repo; lista concreta no disponible) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con loader, tokenizer y processor en Python/JSON |
| Dimension de embedding | 1.024 (float32, normalizado L2) |
| Tamano del repo | 5,7 GB |
| Libreria | mlx |
| Hardware objetivo | Apple Silicon (Metal GPU) |

## Arquitectura y entrenamiento

El modelo base Clipstral emplea una arquitectura de tres torres: una torre de texto, una torre de visión espacial para imágenes y una torre de visión temporal para secuencias de fotogramas de vídeo. Las tres producen vectores de 1.024 dimensiones en un espacio compartido y normalizados en L2, lo que permite comparar directamente texto con imagen y texto con vídeo mediante similitud coseno.

La conversión a MLX aplica cuantización afín solo a los pesos en grupos de 64. Las capas densas usan multiplicaciones de matrices cuantizadas nativas de MLX; la tabla de tokens de texto se cuantiza a 8 bits en los tres presets; y las cabezas de proyección, las normas y la convolución de parches se mantienen en FP16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generación de embeddings de texto con 1.024 dimensiones normalizadas en L2.
- Extracción de embeddings de imagen (visión espacial) en el mismo espacio vectorial que el texto.
- Extracción de embeddings de vídeo a partir de secuencias de fotogramas RGB en orden cronológico (visión temporal).
- Recuperación imagen-texto y vídeo-texto mediante similitud coseno.
- Procesamiento multilingüe (etiqueta del repositorio; idiomas concretos no especificados).
- Extracción de características para pipelines de búsqueda semántica y clasificación.
- API Python con métodos `get_text_features`, `get_image_features` y `get_video_features`.
- No se documentan capacidades de tool calling, agentes ni generación de texto libre: es un modelo de embeddings, no generativo.

## Casos de uso

- Búsqueda semántica de imágenes: indexar un catálogo de imágenes con `get_image_features` y consultar con texto mediante similitud coseno, aprovechando el espacio compartido de 1.024 dimensiones.
- Recuperación de vídeo por descripción textual: extraer embeddings temporales de clips con `get_video_features` y emparejarlos con consultas de texto para motores de búsqueda de archivo audiovisual.
- Moderación y clasificación de contenido visual: comparar embeddings de imágenes entrantes contra un conjunto de referencia etiquetado para detectar categorías o duplicados.
- Sistemas de recomendación multimodal: combinar vectores de texto e imagen de productos para calcular afinidad entre ítems y preferencias expresadas en lenguaje natural.
- Deduplicación y clustering de medios: agrupar imágenes o fotogramas de vídeo por proximidad en el espacio de embeddings para limpiar datasets de entrenamiento.
- Prototipado en Mac: ejecutar el preset de 4 bits (821 MB) en un MacBook con memoria unificada para validar pipelines de recuperación multimodal antes de desplegar en infraestructura mayor.
- Búsqueda de código o documentación con capturas: indexar diagramas y capturas de pantalla junto con texto técnico para asistentes de documentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un archivo `VALIDATION.md` con comparaciones frente a la referencia en PyTorch, pero no se proporcionan cifras en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 821 MB (4-bit), 1,07 GB (6-bit), 1,32 GB (8-bit) y 2,48 GB (FP16) solo para los pesos; hay que sumar la memoria de activaciones y del procesador de imágenes.
- GPU recomendadas: cualquier Apple Silicon con soporte Metal y MLX; no está pensado para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Mac con memoria unificada (incluso configuraciones de 8 GB en el preset de 4 bits, con margen limitado).
- Opciones de despliegue: MLX con el loader incluido (`clipstral.load`) y el script `inference.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Despliegue Apple Silicon |
|---|---|---|---|---|---|
| Mistral Multimodal Embed 1B MLX (esta ficha) | 1B | no disponible | texto, imagen, vídeo | apache-2.0 | nativo (MLX) |
| mistralai/mistral-multimodal-embed-1B | 1B | no disponible | texto, imagen, vídeo | apache-2.0 | vía PyTorch (no nativo) |
| CLIP (variantes) | ~0,1-0,4B | 77 tokens (típico) | texto, imagen | variable | parcial |

La comparación con CLIP se ofrece solo como referencia de categoría; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de embeddings: no genera texto ni responde a instrucciones; no debe usarse como chatbot.
- No se documentan sesgos concretos, pero al derivar de un modelo entrenado con datos web es probable que herede sesgos de representación; no hay evaluación publicada.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos en recuperación por similitud coseno en dominios fuera de distribución.
- La lista de idiomas soportados no está detallada; la etiqueta "multilingual" no garantiza cobertura homogénea.
- La longitud de contexto y el tamaño máximo de imagen/vídeo no están especificados; el tamaño de imagen debe ser múltiplo de 28 píxeles en el lado largo (por defecto 448).
- Los fotogramas de un mismo clip deben compartir el tamaño preprocesado.
- Solo funciona en Apple Silicon con MLX; no hay soporte para CUDA ni ROCm en esta conversión.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la model card del modelo base para condiciones adicionales.
- Repositorio con 0 likes y 74 descargas: bajo nivel de validación comunitaria; conviene revisar `VALIDATION.md` antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/notnotsamuel/mistral-multimodal-embed-1B-MLX
- Modelo base: https://huggingface.co/mistralai/mistral-multimodal-embed-1B
- Revisión fijada del modelo base: https://huggingface.co/mistralai/mistral-multimodal-embed-1B/tree/4d0e936674cff0439f1727058fcf98fc15066090
- Validación incluida en el repo: `VALIDATION.md` (en el propio repositorio)
