# notnotsamuel/mistral-multimodal-embed-1B-GGUF

## Resumen

Mistral Multimodal Embed 1B GGUF es una cuantización en formato GGUF del modelo de embeddings multimodales `mistralai/Mistral-Multimodal-Embed-1B`, publicada por el usuario `notnotsamuel`. El modelo original, desarrollado por Mistral AI, es un encoder contrastivo (arquitectura Clipstral) que proyecta texto, imágenes y vídeo a un mismo espacio vectorial compartido de 1.024 dimensiones, con vectores normalizados en L2. Resuelve el problema de la búsqueda y recuperación cross-modal: permite comparar directamente una consulta textual con imágenes o fotogramas de vídeo mediante similitud coseno.

El paquete GGUF empaqueta las tres torres del modelo (torre de texto, torre de visión espacial y encoder temporal) junto con ambas cabezas de proyección en un único fichero, con cuatro variantes de cuantización que van de 856 MB a 2,48 GB. Con 1.241.620.225 parámetros totales, está pensado para entornos donde no se dispone de GPU de gran capacidad o donde se quiere reducir el peso en disco de un pipeline de embeddings.

Es relevante porque el ecosistema GGUF está dominado por modelos generativos, y los modelos de embeddings multimodales en este formato son escasos. No obstante, el autor advierte de que Clipstral emplea una arquitectura GGUF personalizada (`mistral_contrastive`) que ni llama.cpp ni Ollama soportan de forma nativa, por lo que se requiere el cargador Python incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clipstral (encoder contrastivo multimodal, arquitectura GGUF personalizada `mistral_contrastive`) |
| Parametros totales | 1.241.620.225 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0, F16 |
| Idiomas soportados | multilingue (lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo original en safetensors) |

## Arquitectura y entrenamiento

El modelo es un encoder contrastivo multimodal de tipo Clipstral, compuesto por tres torres: una torre de texto, una torre de visión espacial y un encoder temporal para vídeo. Cada modalidad produce un vector de 1.024 dimensiones normalizado en L2 dentro del mismo espacio compartido, lo que habilita la recuperación imagen-texto y vídeo-texto mediante producto escalar o similitud coseno. El pipeline declarado es `feature-extraction`, no generación de texto.

En cuanto al entrenamiento, la información disponible no detalla el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card remite a la documentación del modelo original de Mistral para capacidades, evaluación y citas. La conversión a GGUF se realizó a partir de la revisión `4d0e936674cff0439f1727058fcf98fc15066090` del repositorio original bajo Apache 2.0. En las variantes K, los tensores de proyección de valores y de down-projection del MLP se almacenan en Q6_K y la tabla de tokens en Q8_0; las cabezas de proyección y la convolución de parches usan F16, y los pesos unidimensionales, F32.

## Capacidades

- Generación de embeddings de texto multilingües de 1.024 dimensiones, normalizados en L2.
- Generación de embeddings de imagen en el mismo espacio vectorial que el texto.
- Generación de embeddings de vídeo a partir de una secuencia de fotogramas en orden cronológico, mediante el encoder temporal.
- Recuperación imagen-texto y vídeo-texto (image-text retrieval, video-text retrieval).
- Extracción de características para pipelines de búsqueda semántica y similitud.
- Procesamiento de imágenes con redimensionado que preserva la relación de aspecto de Mistral, con borde largo por defecto de 448 píxeles y tamaño configurable en múltiplos de 28.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica de imágenes: indexar un catálogo de imágenes como vectores de 1.024 dimensiones y recuperar las más relevantes para una consulta textual, gracias a que texto e imagen comparten espacio vectorial.
- Búsqueda dentro de archivos de vídeo: extraer fotogramas en orden cronológico y generar un embedding por secuencia con el encoder temporal para localizar momentos concretos descritos en lenguaje natural.
- Moderación y deduplicación de contenido visual: comparar embeddings de imágenes entrantes contra una base de referencia para detectar duplicados o contenido similar.
- Sistemas de recomendación visual: calcular similitud entre la imagen consultada por un usuario y un catálogo de productos mediante similitud coseno sobre los vectores normalizados.
- Recuperación multilingüe: usar la torre de texto para consultas en varios idiomas (el ejemplo de la model card incluye inglés y francés) contra un índice de imágenes único.
- Despliegue en entornos con recursos limitados: la variante Q4_K_M ocupa 856 MB, lo que permite ejecutar el modelo en CPU o en GPU de consumo para tareas de indexación por lotes.
- Clasificación zero-shot por similitud: comparar el embedding de una imagen con embeddings de etiquetas textuales para asignar categorías sin entrenamiento adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la documentación del modelo original de Mistral AI para evaluación y métricas, y el repositorio incluye un fichero `VALIDATION.md` con comparaciones de salida, pero no se proporcionan cifras en la información recibida.

## Requisitos de hardware

- El modo por defecto del cargador Python es CPU en float32, con aproximadamente 5 GB para los parámetros antes de los búferes de inferencia.
- Tamaño en disco por variante: Q4_K_M 856 MB, Q5_K_M 965 MB, Q8_0 1,32 GB, F16 2,48 GB.
- Cabe en GPU de consumo: las variantes Q4_K_M y Q5_K_M son adecuadas para tarjetas con 8 GB o menos de VRAM; Q8_0 y F16 requieren más margen pero siguen siendo manejables en GPUs de 12-16 GB.
- El cargador permite seleccionar dispositivo y dtype de los parámetros reconstruidos con `--device` y `--dtype`.
- Opciones de despliegue: cargador Python incluido en el repositorio (reconstruye pesos en PyTorch). llama.cpp y Ollama no soportan la arquitectura sin añadir soporte explícito.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| Mistral Multimodal Embed 1B | 1,24 B | no disponible | texto, imagen, vídeo | Apache 2.0 | sí (custom) |
| CLIP (variantes base) | ~150 M | 77 tokens de texto | texto, imagen | MIT (varía) | parcial en el ecosistema |
| SigLIP (variantes base) | ~200-400 M | no disponible | texto, imagen | Apache 2.0 (varía) | limitado |
| Modelos de embeddings de texto (p. ej. familia E5) | 0,1-7 B | variable | solo texto | MIT/Apache 2.0 | sí |

La comparativa con alternativas concretas de la misma categoría (embeddings multimodales de ~1 B de parámetros con soporte de vídeo) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es compatible de forma nativa con llama.cpp ni con Ollama; requiere el cargador Python del repositorio, lo que limita su integración en despliegues estándar de GGUF.
- El modo CPU float32 consume unos 5 GB de memoria, superior al tamaño del fichero cuantizado, porque el cargador reconstruye parámetros en coma flotante.
- La lista concreta de idiomas soportados no está disponible; solo se confirma el carácter multilingüe.
- No se han publicado métricas de benchmarks en la información disponible, por lo que el rendimiento real frente a alternativas no puede validarse con datos.
- Riesgo de sesgo y de alucinación semántica inherente a los modelos contrastivos: recuperaciones plausibles pero incorrectas en dominios fuera de distribución.
- El tamaño de imagen debe ser múltiplo de 28; un valor mal configurado puede degradar la calidad del embedding.
- Para vídeo, los fotogramas deben tener las mismas dimensiones y estar en orden cronológico.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo original de Mistral AI y citar adecuadamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/notnotsamuel/mistral-multimodal-embed-1B-GGUF
- Modelo original: https://huggingface.co/mistralai/mistral-multimodal-embed-1B
- Revisión del código fuente usada en la conversión: https://huggingface.co/mistralai/mistral-multimodal-embed-1B/tree/4d0e936674cff0439f1727058fcf98fc15066090
- Resultados de validación del repositorio: VALIDATION.md (incluido en el repositorio GGUF)
